#!/usr/bin/env python3
"""Normaliza e converte os arquivos de tabela do dicionário WinThor.

O que faz em cada arquivo PC*.md:
  1. Remove BOM inicial, se houver.
  2. Converte quebras de linha CRLF / CRCRLF -> LF.
  3. Troca marcadores literais "NaN" (resíduo de exportações em pandas) por
     "Sem descrição" (descrição ausente) ou "—" (sem tabela relacionada / FK).
  4. Converte tabelas de largura fixa (pandas to_string) em tabelas Markdown
     reais: `| Coluna | Tipo | Descrição | Restrição | FK |`, escapando `|`
     nas descrições e vinculando FKs existentes como `[TABELA](TABELA.md)`.
  5. Preserva seções manuais adicionadas após a tabela (ex.: `PCPRODUT.md`).
  6. É idempotente: rodar novamente em arquivos já convertidos não altera nada.

Uso:
    python3 scripts/normalize_dictionary.py --dry-run   # só relata
    python3 scripts/normalize_dictionary.py             # aplica

Por padrão roda na raiz do repositório (pai de scripts/). Não toca em
README.md, llms.txt, ai.txt nem _INDICE_GERAL.md. Para regenerar `llms-full.txt`
e `_INDICE_GERAL.md` após atualizar tabelas, execute `scripts/build_dictionary.py`.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

DATA_LINE = re.compile(r"^\s*PC[A-Z0-9_]+[ \t]+")
NAN_TOKEN = re.compile(r"\bNaN\b")

ORACLE_TYPE_RE = (
    r"(?:"
    r"TIMESTAMP(?:\(\d+\))?\s+WITH\s+(?:LOCAL\s+)?TIME\s+ZONE"
    r"|INTERVAL\s+DAY(?:\(\d+\))?\s+TO\s+SECOND(?:\(\d+\))?"
    r"|INTERVAL\s+YEAR(?:\(\d+\))?\s+TO\s+MONTH"
    r"|LONG\s+RAW"
    r"|DOUBLE\s+PRECISION"
    r"|BINARY_DOUBLE|BINARY_FLOAT"
    r"|[A-Z0-9_]+(?:\([^)]*\))?"
    r")"
)

FIXED_ROW_RE = re.compile(
    r"^\s*(PC[A-Z0-9_]+)\s+([^\s]+)\s+(" + ORACLE_TYPE_RE + r")\s+(.*?)\s+"
    r"(CHAVE PRIMÁRIA \(PK\)|CHAVE ESTRANGEIRA \(FK\)|OPERACIONAL)"
    r"\s+(\S+)\s*$"
)


def _escape_md_cell(value: str) -> str:
    """Escapa caracteres que quebram células Markdown."""
    return value.strip().replace("|", r"\|")


def _format_fk(fk: str, existing_tables: set[str]) -> str:
    fk = fk.strip()
    if fk in ("", "—", "-", "NaN"):
        return "—"
    if fk in existing_tables:
        return f"[{fk}]({fk}.md)"
    return _escape_md_cell(fk)


def _replace_nan_in_line(line: str) -> tuple[str, int]:
    count = 0

    def _replace(m: re.Match) -> str:
        nonlocal count
        count += 1
        rest = line[m.end():]
        return "—" if rest.strip() == "" else "Sem descrição"

    return NAN_TOKEN.sub(_replace, line), count


def normalize_text(
    text: str,
    existing_tables: set[str] | None = None,
    convert_markdown: bool = True,
) -> tuple[str, int, int]:
    """Retorna (texto normalizado, nº de NaN trocados, nº de linhas convertidas)."""
    if existing_tables is None:
        existing_tables = set()

    if text.startswith("\ufeff"):
        text = text[1:]

    # Normaliza \r\r\n, \r\n e \r para \n
    text = text.replace("\r\r\n", "\n").replace("\r\n", "\n").replace("\r", "\n")

    lines = text.split("\n")
    out_lines: list[str] = []
    nan_count = 0
    converted_rows = 0
    in_fixed_table = False

    for line in lines:
        # Detecta cabeçalho legado de largura fixa (pandas)
        if (
            convert_markdown
            and not line.lstrip().startswith("|")
            and "Coluna" in line
            and "Tipo/Tamanho" in line
            and "Restrição" in line
        ):
            in_fixed_table = True
            out_lines.append("| Coluna | Tipo | Descrição | Restrição | FK |")
            out_lines.append("| --- | --- | --- | --- | --- |")
            continue

        if in_fixed_table:
            if not line.strip() or line.strip() == "---":
                in_fixed_table = False
                out_lines.append(line)
                continue

            cleaned_line = line
            if "NaN" in cleaned_line and DATA_LINE.match(cleaned_line):
                cleaned_line, n = _replace_nan_in_line(cleaned_line)
                nan_count += n

            m = FIXED_ROW_RE.match(cleaned_line)
            if not m:
                raise ValueError(f"Linha não reconhecida na tabela: {cleaned_line!r}")

            _tabela, col, tipo, desc, restricao, fk = m.groups()
            md_row = (
                f"| {_escape_md_cell(col)} "
                f"| {_escape_md_cell(tipo)} "
                f"| {_escape_md_cell(desc)} "
                f"| {_escape_md_cell(restricao)} "
                f"| {_format_fk(fk, existing_tables)} |"
            )
            out_lines.append(md_row)
            converted_rows += 1
            continue

        # Caso o arquivo já esteja em Markdown mas ainda contenha NaN em células
        if line.lstrip().startswith("|") and "NaN" in line:
            parts = [p.strip() for p in line.strip().strip("|").split("|")]
            if len(parts) == 5:
                changed = False
                if parts[2] == "NaN":
                    parts[2] = "Sem descrição"
                    nan_count += 1
                    changed = True
                if parts[4] == "NaN":
                    parts[4] = "—"
                    nan_count += 1
                    changed = True
                if changed:
                    out_lines.append("| " + " | ".join(parts) + " |")
                    continue

        if DATA_LINE.match(line) and "NaN" in line:
            cleaned_line, n = _replace_nan_in_line(line)
            nan_count += n
            out_lines.append(cleaned_line)
            continue

        out_lines.append(line)

    result = "\n".join(out_lines)
    if not result.endswith("\n"):
        result += "\n"
    return result, nan_count, converted_rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="apenas relata o que mudaria, sem escrever",
    )
    parser.add_argument(
        "--no-markdown",
        action="store_true",
        help="apenas normaliza NaN e quebras de linha, sem converter para Markdown",
    )
    parser.add_argument(
        "--root",
        default=None,
        help="raiz do repositório (padrão: pai de scripts/)",
    )
    args = parser.parse_args()

    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    targets = sorted(root.glob("PC*.md"))
    existing_tables = {p.stem for p in targets}

    changed_files = 0
    total_nan = 0
    total_rows = 0
    errors = 0

    for path in targets:
        original = path.read_bytes()
        try:
            text = original.decode("utf-8")
        except UnicodeDecodeError:
            print(f"IGNORADO (não é UTF-8): {path.name}", file=sys.stderr)
            errors += 1
            continue

        try:
            new_text, n_nan, n_rows = normalize_text(
                text,
                existing_tables=existing_tables,
                convert_markdown=not args.no_markdown,
            )
        except ValueError as exc:
            print(f"ERRO em {path.name}: {exc}", file=sys.stderr)
            errors += 1
            continue

        total_nan += n_nan
        total_rows += n_rows

        if new_text != text:
            changed_files += 1
            if not args.dry_run:
                with path.open("w", encoding="utf-8", newline="\n") as fh:
                    fh.write(new_text)

    print(f"Arquivos analisados: {len(targets)}")
    print(f"Arquivos alterados: {changed_files}")
    print(f"Linhas convertidas para Markdown: {total_rows}")
    print(f"Marcadores NaN trocados: {total_nan}")
    print(f"Erros: {errors}")
    if args.dry_run:
        print("Dry-run: nada foi escrito.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
