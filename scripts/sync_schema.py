#!/usr/bin/env python3
"""Compara e sincroniza o schema completo do Oracle WinThor com os arquivos PC*.md.

Lê o CSV exportado por `scripts/extract_schema_oracle.sql`:
    TABELA, COLUNA, TIPO_TAMANHO, DESCRICAO, RESTRICAO, FK_TABELA

Funcionalidades:
  - Detecta tabelas novas (`PC*.md` que não existem no repositório).
  - Detecta colunas novas em tabelas existentes (incluindo colunas da Reforma
    Tributária: IBS, CBS, IS, etc.).
  - Detecta alterações de tipo/tamanho ou restrição (PK/FK).
  - Preserva descrições já existentes (só preenche `Sem descrição`) e preserva
    integralmente seções manuais (ex.: `TIPOMERC`, `Regras de Negócio SQL`).
  - Por padrão (`--dry-run`) apenas gera o relatório de diferenças. Use `--apply`
    para gravar as atualizações nos arquivos `PC*.md`.

Uso:
    python3 scripts/sync_schema.py scripts/winthor_schema_atual.csv --dry-run
    python3 scripts/sync_schema.py scripts/winthor_schema_atual.csv --apply
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

HEADER_LINE = "| Coluna | Tipo | Descrição | Restrição | FK |"
SEP_LINE = "| --- | --- | --- | --- | --- |"
PIPE_SPLIT_RE = re.compile(r"(?<!\\)\|")
TAX_REFORM_RE = re.compile(
    r"(IBS|CBS|IS_|IMPOSTO\s*SELETIVO|REFORMA|SPLIT|CASHBACK|CST_?IBS|CST_?CBS|CCLASSTRIB)",
    re.IGNORECASE,
)


def detect_encoding_and_delimiter(csv_path: Path) -> tuple[str, str]:
    raw = csv_path.read_bytes()
    for enc in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
        try:
            text = raw.decode(enc)
            encoding = enc
            break
        except UnicodeDecodeError:
            continue
    else:
        encoding = "latin-1"
        text = raw.decode(encoding, errors="replace")

    first_line = text.splitlines()[0] if text.splitlines() else ""
    delimiter = ";" if first_line.count(";") > first_line.count(",") else ","
    return encoding, delimiter


def clean_cell(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip().replace("|", r"\|")


def split_md_row(line: str) -> list[str] | None:
    stripped = line.strip()
    if not (stripped.startswith("|") and stripped.endswith("|")):
        return None
    parts = [p.strip() for p in PIPE_SPLIT_RE.split(stripped[1:-1])]
    return parts if len(parts) == 5 else None


def parse_existing_table(path: Path) -> tuple[list[list[str]], list[str]]:
    """Retorna (linhas_da_tabela, linhas_apos_tabela)."""
    lines = path.read_text(encoding="utf-8").splitlines()
    rows: list[list[str]] = []
    tail: list[str] = []
    state = "before"
    for line in lines:
        if state == "before":
            if line == HEADER_LINE:
                state = "in_header"
            continue
        if state == "in_header":
            if line == SEP_LINE:
                state = "in_rows"
            continue
        if state == "in_rows":
            if line.startswith("|"):
                parts = split_md_row(line)
                if parts:
                    rows.append(parts)
                continue
            state = "after"
            tail.append(line)
            continue
        tail.append(line)
    return rows, tail


def load_oracle_schema(csv_path: Path) -> dict[str, list[dict[str, str]]]:
    encoding, delimiter = detect_encoding_and_delimiter(csv_path)
    schema: dict[str, list[dict[str, str]]] = defaultdict(list)

    with csv_path.open("r", encoding=encoding, newline="") as fh:
        reader = csv.DictReader(fh, delimiter=delimiter)
        if not reader.fieldnames:
            raise ValueError("CSV vazio ou sem cabeçalho.")
        nf = {f.strip().upper(): f for f in reader.fieldnames}
        for req in ("TABELA", "COLUNA", "TIPO_TAMANHO"):
            if req not in nf:
                raise ValueError(f"Coluna obrigatória ausente no CSV: {req}")

        for row in reader:
            tab = (row.get(nf["TABELA"]) or "").strip().upper()
            col = (row.get(nf["COLUNA"]) or "").strip().upper()
            typ = clean_cell(row.get(nf["TIPO_TAMANHO"]) or "")
            if not tab or not col or not typ:
                continue
            desc = clean_cell(row.get(nf.get("DESCRICAO", ""), "") or "") or "Sem descrição"
            restr = clean_cell(row.get(nf.get("RESTRICAO", ""), "") or "") or "OPERACIONAL"
            fk = (row.get(nf.get("FK_TABELA", ""), "") or "").strip().upper()
            if fk in ("", "—", "-", "NULL", "NONE", "NAN"):
                fk = ""
            schema[tab].append(
                {
                    "col": col,
                    "typ": typ,
                    "desc": desc,
                    "restr": restr,
                    "fk": fk,
                }
            )
    return schema


def format_fk(fk: str, all_tables: set[str]) -> str:
    if not fk:
        return "—"
    return f"[{fk}]({fk}.md)" if fk in all_tables else fk


def render_table_file(table: str, rows: list[list[str]], tail: list[str]) -> str:
    out = [
        f"# 📊 Tabela: {table}",
        "",
        "### Estrutura de Colunas e Restrições",
        "",
        HEADER_LINE,
        SEP_LINE,
    ]
    for col, typ, desc, restr, fk in rows:
        out.append(f"| {col} | {typ} | {desc} | {restr} | {fk} |")
    if tail:
        out.extend(tail)
    else:
        out.extend(["", "---", "*Documentação gerada automaticamente.*"])
    return "\n".join(out).rstrip("\n") + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="CSV exportado por extract_schema_oracle.sql")
    parser.add_argument("--root", default=None, help="raiz do repositório")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="apenas relata diferenças (padrão)")
    mode.add_argument("--apply", action="store_true", help="aplica mudanças nos arquivos PC*.md")
    parser.add_argument("--report", default=None, help="salva relatório Markdown das diferenças")
    args = parser.parse_args()

    csv_path = Path(args.csv_file)
    if not csv_path.is_file():
        print(f"CSV não encontrado: {csv_path}", file=sys.stderr)
        return 1

    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    oracle = load_oracle_schema(csv_path)
    existing_files = {p.stem.upper(): p for p in root.glob("PC*.md")}
    all_tables = set(existing_files.keys()) | set(oracle.keys())

    new_tables: list[tuple[str, int]] = []
    new_columns: list[tuple[str, str, str, str]] = []
    type_changes: list[tuple[str, str, str, str]] = []
    tax_hits: list[tuple[str, str, str]] = []
    files_to_write: list[tuple[Path, str]] = []

    for table in sorted(oracle.keys()):
        o_cols = oracle[table]
        if table not in existing_files:
            new_tables.append((table, len(o_cols)))
            rows = [
                [c["col"], c["typ"], c["desc"], c["restr"], format_fk(c["fk"], all_tables)]
                for c in o_cols
            ]
            for c in o_cols:
                if TAX_REFORM_RE.search(c["col"]) or TAX_REFORM_RE.search(c["desc"]) or TAX_REFORM_RE.search(table):
                    tax_hits.append((table, c["col"], c["desc"]))
            files_to_write.append((root / f"{table}.md", render_table_file(table, rows, [])))
            continue

        path = existing_files[table]
        cur_rows, tail = parse_existing_table(path)
        cur_map = {r[0].upper(): r for r in cur_rows}
        updated_rows: list[list[str]] = []
        changed = False

        # Mantém ordem existente e atualiza tipos/descrições/FKs
        seen_cols = set()
        oracle_map = {c["col"]: c for c in o_cols}
        for r in cur_rows:
            col_u = r[0].upper()
            seen_cols.add(col_u)
            if col_u in oracle_map:
                oc = oracle_map[col_u]
                typ = r[1]
                if oc["typ"] != typ:
                    type_changes.append((table, col_u, typ, oc["typ"]))
                    typ = oc["typ"]
                    changed = True
                desc = r[2]
                if desc == "Sem descrição" and oc["desc"] != "Sem descrição":
                    desc = oc["desc"]
                    changed = True
                restr = r[3]
                if restr == "OPERACIONAL" and oc["restr"] != "OPERACIONAL":
                    restr = oc["restr"]
                    changed = True
                fk = r[4]
                if fk == "—" and oc["fk"]:
                    fk = format_fk(oc["fk"], all_tables)
                    changed = True
                updated_rows.append([r[0], typ, desc, restr, fk])
            else:
                updated_rows.append(r)

        # Anexa colunas novas no final da tabela
        for oc in o_cols:
            if oc["col"] not in seen_cols:
                new_columns.append((table, oc["col"], oc["typ"], oc["desc"]))
                if TAX_REFORM_RE.search(oc["col"]) or TAX_REFORM_RE.search(oc["desc"]):
                    tax_hits.append((table, oc["col"], oc["desc"]))
                updated_rows.append(
                    [oc["col"], oc["typ"], oc["desc"], oc["restr"], format_fk(oc["fk"], all_tables)]
                )
                changed = True

        if changed:
            files_to_write.append((path, render_table_file(table, updated_rows, tail)))

    print(f"Tabelas no Oracle CSV: {len(oracle)}")
    print(f"Tabelas novas (não existem no repo): {len(new_tables)}")
    print(f"Colunas novas em tabelas existentes: {len(new_columns)}")
    print(f"Alterações de tipo/tamanho: {len(type_changes)}")
    print(f"Novas tabelas/colunas ligadas à Reforma Tributária (IBS/CBS/IS): {len(tax_hits)}")

    if new_tables:
        print("\nExemplos de tabelas novas (até 20):")
        for t, cnt in new_tables[:20]:
            print(f"  + {t} ({cnt} colunas)")

    if new_columns:
        print("\nExemplos de colunas novas (até 20):")
        for t, c, typ, d in new_columns[:20]:
            print(f"  + {t}.{c} ({typ}) — {d}")

    if args.report:
        rep_lines = [
            "# Relatório de Diferenças do Schema WinThor",
            "",
            f"- **Tabelas no Oracle CSV:** {len(oracle)}",
            f"- **Tabelas novas:** {len(new_tables)}",
            f"- **Colunas novas em tabelas existentes:** {len(new_columns)}",
            f"- **Alterações de tipo/tamanho:** {len(type_changes)}",
            f"- **Itens ligados à Reforma Tributária (IBS/CBS/IS):** {len(tax_hits)}",
            "",
        ]
        if new_tables:
            rep_lines.append("## Tabelas Novas\n")
            for t, cnt in new_tables:
                rep_lines.append(f"- `{t}` ({cnt} colunas)")
            rep_lines.append("")
        if tax_hits:
            rep_lines.append("## Destaques — Reforma Tributária (IBS / CBS / IS)\n")
            for t, c, d in tax_hits[:200]:
                rep_lines.append(f"- `{t}.{c}` — {d}")
            rep_lines.append("")
        if new_columns:
            rep_lines.append("## Colunas Novas em Tabelas Existentes (primeiras 300)\n")
            for t, c, typ, d in new_columns[:300]:
                rep_lines.append(f"- `{t}.{c}` (`{typ}`) — {d}")
            rep_lines.append("")
        Path(args.report).write_text("\n".join(rep_lines), encoding="utf-8")
        print(f"\nRelatório salvo em: {args.report}")

    if args.apply:
        for path, content in files_to_write:
            with path.open("w", encoding="utf-8", newline="\n") as fh:
                fh.write(content)
        print(f"\nAplicado: {len(files_to_write)} arquivo(s) criados/atualizados.")
        print("Próximo passo: rode `python3 scripts/build_dictionary.py` e `--check`.")
    else:
        print("\nDry-run: nenhum arquivo foi modificado. Use `--apply` para aplicar.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
