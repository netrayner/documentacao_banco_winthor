#!/usr/bin/env python3
"""Importa descrições e FKs exportadas do Oracle WinThor para os arquivos PC*.md.

Lê um arquivo CSV (UTF-8 ou Latin-1, delimitador `,` ou `;`) gerado pela query
`scripts/extract_winthor_oracle.sql` com colunas:
    TABELA, COLUNA, DESCRICAO, FK_TABELA

Comportamento padrão:
  - Só preenche descrições que atualmente estão como `Sem descrição`
    (use `--overwrite-descriptions` para substituir descrições existentes).
  - Só preenche FK quando a coluna FK atual está como `—`
    (use `--overwrite-fks` para substituir FKs existentes).
  - Escapa `|` nas descrições e remove quebras de linha internas.
  - Vincula a FK como `[TABELA](TABELA.md)` quando o arquivo existir no repo.
  - Atualiza `OPERACIONAL` -> `CHAVE ESTRANGEIRA (FK)` quando uma nova FK é
    adicionada (mantém `CHAVE PRIMÁRIA (PK)` intacta).

Uso:
    python3 scripts/import_descriptions.py scripts/winthor_enriquecimento.csv --dry-run
    python3 scripts/import_descriptions.py scripts/winthor_enriquecimento.csv
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

HEADER_LINE = "| Coluna | Tipo | Descrição | Restrição | FK |"
SEP_LINE = "| --- | --- | --- | --- | --- |"
PIPE_SPLIT_RE = re.compile(r"(?<!\\)\|")


def detect_encoding_and_delimiter(csv_path: Path) -> tuple[str, str]:
    raw = csv_path.read_bytes()
    for enc in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
        try:
            sample = raw[:8192].decode(enc)
            encoding = enc
            break
        except UnicodeDecodeError:
            continue
    else:
        encoding = "latin-1"
        sample = raw[:8192].decode(encoding, errors="replace")

    first_line = sample.splitlines()[0] if sample.splitlines() else ""
    delimiter = ";" if first_line.count(";") > first_line.count(",") else ","
    return encoding, delimiter


def clean_description(text: str) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    # O export CSV do Oracle (charset do cliente) corrompe o travessão " — "
    # do separador titulo/ajuda para " ¿ " e aspas para pares "¿...¿".
    # Normaliza de volta para o texto original.
    text = text.replace(" ¿ ", " — ")
    text = re.sub(r"¿([^¿|]{1,120})¿", r'"\1"', text)
    return text.replace("|", r"\|")


def load_csv_mapping(csv_path: Path) -> dict[tuple[str, str], tuple[str, str]]:
    encoding, delimiter = detect_encoding_and_delimiter(csv_path)
    mapping: dict[tuple[str, str], tuple[str, str]] = {}

    with csv_path.open("r", encoding=encoding, newline="") as fh:
        reader = csv.DictReader(fh, delimiter=delimiter)
        if not reader.fieldnames:
            raise ValueError("CSV vazio ou sem cabeçalho.")
        norm_fields = {f.strip().upper(): f for f in reader.fieldnames}
        required = {"TABELA", "COLUNA"}
        if not required.issubset(norm_fields):
            raise ValueError(
                f"Cabeçalho esperado com TABELA, COLUNA, DESCRICAO, FK_TABELA. "
                f"Encontrado: {reader.fieldnames}"
            )

        col_tab = norm_fields["TABELA"]
        col_col = norm_fields["COLUNA"]
        col_desc = norm_fields.get("DESCRICAO")
        col_fk = norm_fields.get("FK_TABELA")

        for row in reader:
            tab = (row.get(col_tab) or "").strip().upper()
            col = (row.get(col_col) or "").strip().upper()
            if not tab or not col:
                continue
            desc = clean_description(row.get(col_desc) or "") if col_desc else ""
            fk = (row.get(col_fk) or "").strip().upper() if col_fk else ""
            if fk in ("", "—", "-", "NULL", "NONE", "NAN"):
                fk = ""
            mapping[(tab, col)] = (desc, fk)

    return mapping


def split_md_row(line: str) -> list[str] | None:
    stripped = line.strip()
    if not (stripped.startswith("|") and stripped.endswith("|")):
        return None
    parts = [p.strip() for p in PIPE_SPLIT_RE.split(stripped[1:-1])]
    return parts if len(parts) == 5 else None


def update_table_file(
    path: Path,
    mapping: dict[tuple[str, str], tuple[str, str]],
    existing_tables: set[str],
    overwrite_desc: bool,
    overwrite_fk: bool,
) -> tuple[str, int, int]:
    table_name = path.stem.upper()
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    out_lines: list[str] = []

    in_main = False
    desc_updated = 0
    fk_updated = 0

    for line in lines:
        if line == HEADER_LINE:
            in_main = True
            out_lines.append(line)
            continue

        if in_main:
            if line == SEP_LINE:
                out_lines.append(line)
                continue
            if not line.startswith("|"):
                in_main = False
                out_lines.append(line)
                continue

            parts = split_md_row(line)
            if parts is None:
                out_lines.append(line)
                continue

            col, typ, desc, restr, fk = parts
            key = (table_name, col.upper())
            if key in mapping:
                new_desc, new_fk = mapping[key]

                if new_desc and (desc == "Sem descrição" or overwrite_desc):
                    if new_desc != desc:
                        desc = new_desc
                        desc_updated += 1

                if new_fk and (fk == "—" or overwrite_fk):
                    formatted_fk = (
                        f"[{new_fk}]({new_fk}.md)" if new_fk in existing_tables else new_fk
                    )
                    if formatted_fk != fk:
                        fk = formatted_fk
                        fk_updated += 1
                        if restr == "OPERACIONAL":
                            restr = "CHAVE ESTRANGEIRA (FK)"

            out_lines.append(f"| {col} | {typ} | {desc} | {restr} | {fk} |")
            continue

        out_lines.append(line)

    new_text = "\n".join(out_lines) + "\n"
    return new_text, desc_updated, fk_updated


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="caminho do CSV exportado do Oracle")
    parser.add_argument("--root", default=None, help="raiz do repositório")
    parser.add_argument("--dry-run", action="store_true", help="não grava alterações")
    parser.add_argument(
        "--overwrite-descriptions",
        action="store_true",
        help="sobrescreve também descrições já preenchidas",
    )
    parser.add_argument(
        "--overwrite-fks",
        action="store_true",
        help="sobrescreve também FKs já preenchidas",
    )
    args = parser.parse_args()

    csv_path = Path(args.csv_file)
    if not csv_path.is_file():
        print(f"Arquivo CSV não encontrado: {csv_path}", file=sys.stderr)
        return 1

    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    mapping = load_csv_mapping(csv_path)
    print(f"Registros carregados do CSV: {len(mapping)}")

    table_files = sorted(root.glob("PC*.md"))
    existing_tables = {p.stem.upper() for p in table_files}

    files_changed = 0
    total_desc = 0
    total_fk = 0

    for path in table_files:
        original = path.read_text(encoding="utf-8")
        new_text, d_cnt, f_cnt = update_table_file(
            path,
            mapping,
            existing_tables,
            overwrite_desc=args.overwrite_descriptions,
            overwrite_fk=args.overwrite_fks,
        )
        total_desc += d_cnt
        total_fk += f_cnt
        if new_text != original:
            files_changed += 1
            if not args.dry_run:
                with path.open("w", encoding="utf-8", newline="\n") as fh:
                    fh.write(new_text)

    print(f"Arquivos alterados: {files_changed}")
    print(f"Descrições preenchidas: {total_desc}")
    print(f"FKs preenchidas: {total_fk}")
    if args.dry_run:
        print("Dry-run: nada foi escrito.")
    elif files_changed > 0:
        print("Próximo passo: rode `python3 scripts/build_dictionary.py` para atualizar llms-full.txt.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
