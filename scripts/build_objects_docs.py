#!/usr/bin/env python3
"""Gera documentação em Markdown para Views, Functions/Packages e Triggers Oracle.

Lê os CSVs opcionais exportados por `scripts/extract_objects_oracle.sql`:
  - `scripts/winthor_views.csv`    -> gera `views/<VIEW>.md` e `views/_INDICE_VIEWS.md`
  - `scripts/winthor_plsql.csv`    -> gera `plsql/<OBJ>.md` e `plsql/_INDICE_PLSQL.md`
  - `scripts/winthor_triggers.csv` -> gera `triggers/_INDICE_TRIGGERS.md`

Não altera `llms-full.txt` para mantê-lo enxuto e focado nas tabelas `PC*`.

Uso:
    python3 scripts/build_objects_docs.py
"""

from __future__ import annotations

import argparse
import csv
import re
from collections import defaultdict
from pathlib import Path


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        text = raw.decode("latin-1", errors="replace")

    first = text.splitlines()[0] if text.splitlines() else ""
    delim = ";" if first.count(";") > first.count(",") else ","
    reader = csv.DictReader(text.splitlines(), delimiter=delim)
    if not reader.fieldnames:
        return []
    rows = []
    for r in reader:
        rows.append({(k or "").strip().upper(): (v or "").strip() for k, v in r.items()})
    return rows


def write_lf(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)


def format_table_refs(refs_str: str, existing_tables: set[str], prefix: str = "../") -> str:
    if not refs_str:
        return "—"
    tokens = sorted({t.strip().upper() for t in refs_str.split(",") if t.strip()})
    if not tokens:
        return "—"
    formatted = [
        f"[{t}]({prefix}{t}.md)" if t in existing_tables else f"`{t}`"
        for t in tokens
    ]
    return ", ".join(formatted)


def build_views(csv_path: Path, root: Path, existing_tables: set[str]) -> int:
    rows = read_csv_rows(csv_path)
    if not rows:
        return 0

    views: dict[str, dict] = defaultdict(lambda: {"cols": [], "deps": set()})
    for r in rows:
        vname = r.get("VIEW_NAME", "").upper()
        col = r.get("COLUNA", "").upper()
        typ = r.get("TIPO_TAMANHO", "")
        deps = r.get("TABELAS_BASE", "")
        if not vname:
            continue
        if col:
            views[vname]["cols"].append((col, typ))
        if deps:
            for d in deps.split(","):
                if d.strip():
                    views[vname]["deps"].add(d.strip().upper())

    views_dir = root / "views"
    index_lines = [
        "# 👁️ Índice de Views do WinThor",
        "",
        f"Total de views documentadas: **{len(views)}**",
        "",
        "| View | Colunas | Tabelas Base (`PC*`) |",
        "| --- | --- | --- |",
    ]

    for vname in sorted(views.keys()):
        info = views[vname]
        deps_str = ", ".join(sorted(info["deps"]))
        deps_md = format_table_refs(deps_str, existing_tables, prefix="../")
        deps_md_idx = format_table_refs(deps_str, existing_tables, prefix="../")

        doc = [
            f"# 👁️ View: {vname}",
            "",
            f"**Tabelas base referenciadas:** {deps_md}",
            "",
            "### Colunas Expostas",
            "",
            "| Coluna | Tipo |",
            "| --- | --- |",
        ]
        for col, typ in info["cols"]:
            doc.append(f"| {col} | {typ} |")
        doc.extend(["", "---", "*Documentação gerada automaticamente.*"])
        write_lf(views_dir / f"{vname}.md", "\n".join(doc) + "\n")

        index_lines.append(f"| [{vname}]({vname}.md) | {len(info['cols'])} | {deps_md_idx} |")

    index_lines.append("")
    write_lf(views_dir / "_INDICE_VIEWS.md", "\n".join(index_lines))
    return len(views)


def build_plsql(csv_path: Path, root: Path, existing_tables: set[str]) -> int:
    rows = read_csv_rows(csv_path)
    if not rows:
        return 0

    objs: dict[tuple[str, str], dict] = defaultdict(
        lambda: {"procs": defaultdict(list), "deps": set()}
    )
    for r in rows:
        otype = r.get("OBJECT_TYPE", "").upper()
        oname = r.get("OBJECT_NAME", "").upper()
        pname = r.get("PROCEDURE_NAME", "").upper() or oname
        arg = r.get("ARGUMENT_NAME", "").upper()
        in_out = r.get("IN_OUT", "").upper()
        dtype = r.get("DATA_TYPE", "").upper()
        pos = r.get("POSITION", "")
        deps = r.get("TABELAS_REF", "")
        if not oname or not otype:
            continue
        entry = objs[(otype, oname)]
        if dtype:
            label = "(RETORNO)" if pos == "0" and not arg else (arg or f"ARG_{pos}")
            entry["procs"][pname].append((int(pos) if pos.isdigit() else 999, label, in_out, dtype))
        else:
            _ = entry["procs"][pname]
        if deps:
            for d in deps.split(","):
                if d.strip():
                    entry["deps"].add(d.strip().upper())

    plsql_dir = root / "plsql"
    index_lines = [
        "# ⚙️ Índice de Functions, Procedures e Packages (PL/SQL)",
        "",
        f"Total de objetos documentados: **{len(objs)}**",
        "",
        "| Tipo | Objeto | Subprogramas | Tabelas `PC*` Referenciadas |",
        "| --- | --- | --- | --- |",
    ]

    for (otype, oname) in sorted(objs.keys()):
        info = objs[(otype, oname)]
        deps_str = ", ".join(sorted(info["deps"]))
        deps_md = format_table_refs(deps_str, existing_tables, prefix="../")

        doc = [
            f"# ⚙️ {otype}: {oname}",
            "",
            f"**Tabelas `PC*` referenciadas:** {deps_md}",
            "",
            "### Assinaturas e Parâmetros",
            "",
        ]
        for pname in sorted(info["procs"].keys()):
            args = sorted(set(info["procs"][pname]), key=lambda x: x[0])
            doc.append(f"#### `{pname}`")
            doc.append("")
            if args:
                doc.append("| Pos | Parâmetro | Direção | Tipo |")
                doc.append("| --- | --- | --- | --- |")
                for pos, label, io, dt in args:
                    doc.append(f"| {pos} | {label} | {io or '—'} | {dt} |")
            else:
                doc.append("*Sem parâmetros.*")
            doc.append("")

        doc.extend(["---", "*Documentação gerada automaticamente.*"])
        write_lf(plsql_dir / f"{oname}.md", "\n".join(doc) + "\n")

        index_lines.append(
            f"| {otype} | [{oname}]({oname}.md) | {len(info['procs'])} | {deps_md} |"
        )

    index_lines.append("")
    write_lf(plsql_dir / "_INDICE_PLSQL.md", "\n".join(index_lines))
    return len(objs)


def build_triggers(csv_path: Path, root: Path, existing_tables: set[str]) -> int:
    rows = read_csv_rows(csv_path)
    if not rows:
        return 0

    triggers = []
    for r in rows:
        tname = r.get("TRIGGER_NAME", "").upper()
        tab = r.get("TABLE_NAME", "").upper()
        ttype = r.get("TRIGGER_TYPE", "")
        event = r.get("TRIGGERING_EVENT", "")
        status = r.get("STATUS", "")
        deps = r.get("TABELAS_REF", "")
        if tname and tab:
            triggers.append((tab, tname, ttype, event, status, deps))

    triggers.sort()
    lines = [
        "# ⚡ Índice de Triggers em Tabelas WinThor (`PC*`)",
        "",
        f"Total de triggers documentadas: **{len(triggers)}**",
        "",
        "| Tabela | Trigger | Tipo | Evento | Status | Tabelas Referenciadas |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for tab, tname, ttype, event, status, deps in triggers:
        tab_md = f"[{tab}](../{tab}.md)" if tab in existing_tables else f"`{tab}`"
        deps_md = format_table_refs(deps, existing_tables, prefix="../")
        lines.append(f"| {tab_md} | `{tname}` | {ttype} | {event} | {status} | {deps_md} |")

    lines.append("")
    write_lf(root / "triggers" / "_INDICE_TRIGGERS.md", "\n".join(lines))
    return len(triggers)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=None, help="raiz do repositório")
    args = parser.parse_args()

    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    existing_tables = {p.stem.upper() for p in root.glob("PC*.md")}
    scripts_dir = root / "scripts"

    views_csv = scripts_dir / "winthor_views.csv"
    plsql_csv = scripts_dir / "winthor_plsql.csv"
    triggers_csv = scripts_dir / "winthor_triggers.csv"

    ran_any = False
    if views_csv.is_file():
        n = build_views(views_csv, root, existing_tables)
        print(f"Views documentadas: {n} (em views/)")
        ran_any = True
    if plsql_csv.is_file():
        n = build_plsql(plsql_csv, root, existing_tables)
        print(f"Objetos PL/SQL documentados: {n} (em plsql/)")
        ran_any = True
    if triggers_csv.is_file():
        n = build_triggers(triggers_csv, root, existing_tables)
        print(f"Triggers documentadas: {n} (em triggers/)")
        ran_any = True

    if not ran_any:
        print(
            "Nenhum CSV encontrado em scripts/ "
            "(esperado: winthor_views.csv, winthor_plsql.csv, winthor_triggers.csv)."
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
