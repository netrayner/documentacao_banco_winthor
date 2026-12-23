#!/usr/bin/env python3
"""Gera o índice local SQLite FTS5 (`winthor_index.db`) para buscas instantâneas.

Indexa:
  - `tables` + `tables_fts`: todas as tabelas `PC*.md` (descrição Oracle, regras SQL, contagem)
  - `columns` + `columns_fts`: todas as colunas (tabela, coluna, tipo, descrição, restrição, FK)
  - `objects` + `objects_fts`: Views (`views/`), PL/SQL (`plsql/`) e Triggers (`triggers/`)

O arquivo `winthor_index.db` fica no `.gitignore` (gerado localmente em ~2s).

Uso:
    python3 scripts/build_search_index.py
    python3 scripts/build_search_index.py --db /caminho/winthor_index.db
"""

from __future__ import annotations

import argparse
import re
import sqlite3
from pathlib import Path

HEADER_LINE = "| Coluna | Tipo | Descrição | Restrição | FK |"
SEP_LINE = "| --- | --- | --- | --- | --- |"
PIPE_SPLIT_RE = re.compile(r"(?<!\\)\|")
COMMENT_PREFIX = "> **Descrição (Oracle):** "
FK_LINK_RE = re.compile(r"\[([A-Z0-9_]+)\]\([^)]+\)")


def split_md_row(line: str) -> list[str] | None:
    stripped = line.strip()
    if not (stripped.startswith("|") and stripped.endswith("|")):
        return None
    parts = [p.strip() for p in PIPE_SPLIT_RE.split(stripped[1:-1])]
    return parts if len(parts) == 5 else None


def parse_table_md(path: Path) -> tuple[str, str, list[tuple[str, str, str, str, str, str]]]:
    """Retorna (oracle_desc, notes, [(col, typ, desc, restr, fk_raw, fk_target)])."""
    lines = path.read_text(encoding="utf-8").splitlines()
    oracle_desc = ""
    cols: list[tuple[str, str, str, str, str, str]] = []
    notes_lines: list[str] = []

    state = "before"
    for line in lines:
        if line.startswith(COMMENT_PREFIX):
            oracle_desc = line[len(COMMENT_PREFIX):].strip()
            continue
        if state == "before":
            if line == HEADER_LINE:
                state = "header"
            continue
        if state == "header":
            if line == SEP_LINE:
                state = "rows"
            continue
        if state == "rows":
            if line.startswith("|"):
                parts = split_md_row(line)
                if parts:
                    col, typ, desc, restr, fk = parts
                    m = FK_LINK_RE.search(fk)
                    fk_target = m.group(1) if m else ("" if fk == "—" else fk)
                    cols.append((col, typ, desc.replace(r"\|", "|"), restr, fk, fk_target))
                continue
            state = "after"
            notes_lines.append(line)
            continue
        if "*Documentação gerada automaticamente" not in line and line.strip() != "---":
            notes_lines.append(line)

    notes = "\n".join(notes_lines).strip()
    return oracle_desc, notes, cols


def compute_schema_signature(root: Path) -> str:
    """Assinatura leve baseada em mtime/tamanho dos índices para auto-refresh."""
    watched = [
        root / "schema_metadata.json",
        root / "_INDICE_GERAL.md",
        root / "views" / "_INDICE_VIEWS.md",
        root / "plsql" / "_INDICE_PLSQL.md",
        root / "triggers" / "_INDICE_TRIGGERS.md",
        root / "sequences" / "_INDICE_SEQUENCES.md",
        root / "indexes" / "_INDICE_INDEXES.md",
        root / "types" / "_INDICE_TYPES.md",
        root / "jobs" / "_INDICE_JOBS.md",
        root / "mviews" / "_INDICE_MVIEWS.md",
        root / "synonyms" / "_INDICE_SYNONYMS.md",
        root / "metadata" / "_INDICE_CHECK_CONSTRAINTS.md",
        root / "metadata" / "_INDICE_TABLE_STATS.md",
        root / "metadata" / "_INDICE_ROTINAS.md",
        root / "metadata" / "_INDICE_PARAMETROS.md",
        root / "metadata" / "_INDICE_PARAMETROS_WMS.md",
    ]
    parts = []
    for p in watched:
        if p.is_file():
            st = p.stat()
            parts.append(f"{p.name}:{st.st_mtime_ns}:{st.st_size}")
    return "|".join(parts)


def build_index(root: Path, db_path: Path) -> tuple[int, int, int]:
    tmp_path = db_path.with_suffix(".db.tmp")
    if tmp_path.exists():
        tmp_path.unlink()

    conn = sqlite3.connect(str(tmp_path))
    cur = conn.cursor()

    cur.executescript(
        """
        PRAGMA journal_mode = OFF;
        PRAGMA synchronous = OFF;

        CREATE TABLE meta (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );

        CREATE TABLE tables (
            table_name TEXT PRIMARY KEY,
            oracle_desc TEXT NOT NULL,
            notes TEXT NOT NULL,
            col_count INTEGER NOT NULL,
            file_path TEXT NOT NULL
        );

        CREATE VIRTUAL TABLE tables_fts USING fts5(
            table_name,
            oracle_desc,
            notes,
            tokenize = 'unicode61 remove_diacritics 2'
        );

        CREATE TABLE columns (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            table_name TEXT NOT NULL,
            column_name TEXT NOT NULL,
            data_type TEXT NOT NULL,
            description TEXT NOT NULL,
            constraint_type TEXT NOT NULL,
            fk_target TEXT NOT NULL
        );

        CREATE INDEX idx_columns_table ON columns(table_name);
        CREATE INDEX idx_columns_fk ON columns(fk_target);

        CREATE VIRTUAL TABLE columns_fts USING fts5(
            table_name,
            column_name,
            description,
            tokenize = 'unicode61 remove_diacritics 2'
        );

        CREATE TABLE objects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            object_type TEXT NOT NULL,
            object_name TEXT NOT NULL,
            related_tables TEXT NOT NULL,
            summary TEXT NOT NULL,
            file_path TEXT NOT NULL
        );

        CREATE VIRTUAL TABLE objects_fts USING fts5(
            object_type,
            object_name,
            related_tables,
            summary,
            tokenize = 'unicode61 remove_diacritics 2'
        );
        """
    )

    table_count = 0
    col_count = 0
    for path in sorted(root.glob("tables/*/*.md")):
        tname = path.stem.upper()
        oracle_desc, notes, cols = parse_table_md(path)
        rel_path = path.relative_to(root).as_posix()
        cur.execute(
            "INSERT INTO tables VALUES (?, ?, ?, ?, ?)",
            (tname, oracle_desc, notes, len(cols), rel_path),
        )
        cur.execute(
            "INSERT INTO tables_fts VALUES (?, ?, ?)",
            (tname, oracle_desc, notes),
        )
        for col, typ, desc, restr, _fk_raw, fk_target in cols:
            cur.execute(
                "INSERT INTO columns (table_name, column_name, data_type, description, constraint_type, fk_target) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (tname, col, typ, desc, restr, fk_target),
            )
            cur.execute(
                "INSERT INTO columns_fts VALUES (?, ?, ?)",
                (tname, col, desc),
            )
            col_count += 1
        table_count += 1

    obj_count = 0
    for folder, default_type in (("views", "VIEW"), ("plsql", "PLSQL")):
        d = root / folder
        if not d.is_dir():
            continue
        for p in sorted(d.glob("*.md")):
            if p.name.startswith("_"):
                continue
            txt = p.read_text(encoding="utf-8")
            first = txt.splitlines()[0] if txt.splitlines() else ""
            otype = default_type
            if folder == "plsql" and ":" in first:
                otype = first.split(":", 1)[0].replace("#", "").replace("⚙️", "").strip()
            refs = ", ".join(sorted(set(re.findall(r"\[([A-Z0-9_]+)\]\(\.\./[^)]+\)", txt))))
            cur.execute(
                "INSERT INTO objects (object_type, object_name, related_tables, summary, file_path) "
                "VALUES (?, ?, ?, ?, ?)",
                (otype, p.stem.upper(), refs, txt[:4000], f"{folder}/{p.name}"),
            )
            cur.execute(
                "INSERT INTO objects_fts VALUES (?, ?, ?, ?)",
                (otype, p.stem.upper(), refs, txt[:4000]),
            )
            obj_count += 1

    trg_idx = root / "triggers" / "_INDICE_TRIGGERS.md"
    if trg_idx.is_file():
        for line in trg_idx.read_text(encoding="utf-8").splitlines():
            if not line.startswith("|") or line.startswith(("| Tabela |", "| --- |")):
                continue
            parts = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(parts) == 6:
                tab_m = re.search(r"\[([A-Z0-9_]+)\]", parts[0])
                tab = tab_m.group(1) if tab_m else parts[0].strip("`")
                tname = parts[1].strip("`")
                summary = f"{parts[2]} | {parts[3]} | {parts[4]}"
                refs = ", ".join(sorted({tab, *re.findall(r"\[([A-Z0-9_]+)\]", parts[5])}))
                cur.execute(
                    "INSERT INTO objects (object_type, object_name, related_tables, summary, file_path) "
                    "VALUES (?, ?, ?, ?, ?)",
                    ("TRIGGER", tname, refs, summary, "triggers/_INDICE_TRIGGERS.md"),
                )
                cur.execute(
                    "INSERT INTO objects_fts VALUES (?, ?, ?, ?)",
                    ("TRIGGER", tname, refs, summary),
                )
                obj_count += 1

    # Indexa objetos extras (sequences, indexes, types, jobs, mviews, synonyms)
    extra_specs = [
        ("SEQUENCE", "sequences/_INDICE_SEQUENCES.md", 0, None),
        ("INDEX", "indexes/_INDICE_INDEXES.md", 1, 0),
        ("TYPE", "types/_INDICE_TYPES.md", 0, None),
        ("JOB", "jobs/_INDICE_JOBS.md", 0, None),
        ("MVIEW", "mviews/_INDICE_MVIEWS.md", 0, None),
        ("SYNONYM", "synonyms/_INDICE_SYNONYMS.md", 0, 2),
        ("CHECK", "metadata/_INDICE_CHECK_CONSTRAINTS.md", 1, 0),
        ("STATS", "metadata/_INDICE_TABLE_STATS.md", 0, 0),
        ("ROTINA", "metadata/_INDICE_ROTINAS.md", 0, None),
        ("PARAMETRO", "metadata/_INDICE_PARAMETROS.md", 1, None),
        ("PARAMETRO_WMS", "metadata/_INDICE_PARAMETROS_WMS.md", 0, None),
    ]
    for obj_type, rel_file, name_col, ref_col in extra_specs:
        idx_path = root / rel_file
        if not idx_path.is_file():
            continue
        for line in idx_path.read_text(encoding="utf-8").splitlines():
            if not line.startswith("|") or line.startswith(("| ---", "| Sequence |", "| Tabela |", "| Type |", "| Job |", "| MView |", "| Synonym |", "| Código |", "| ID |", "| Parâmetro |")):
                continue
            parts = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(parts) <= name_col:
                continue
            oname = re.sub(r"[`]", "", parts[name_col]).strip()
            if not oname:
                continue
            refs = ""
            if ref_col is not None and ref_col < len(parts):
                m = re.search(r"\[([A-Z0-9_]+)\]", parts[ref_col])
                refs = m.group(1) if m else re.sub(r"[`]", "", parts[ref_col]).strip()
            summary = " | ".join(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", p) for p in parts)
            cur.execute(
                "INSERT INTO objects (object_type, object_name, related_tables, summary, file_path) "
                "VALUES (?, ?, ?, ?, ?)",
                (obj_type, oname, refs, summary, rel_file),
            )
            cur.execute(
                "INSERT INTO objects_fts VALUES (?, ?, ?, ?)",
                (obj_type, oname, refs, summary),
            )
            obj_count += 1

    cur.execute(
        "INSERT OR REPLACE INTO meta (key, value) VALUES ('schema_signature', ?)",
        (compute_schema_signature(root),),
    )

    conn.commit()
    conn.close()
    tmp_path.replace(db_path)
    return table_count, col_count, obj_count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=None, help="raiz do repositório")
    parser.add_argument("--db", default=None, help="caminho do SQLite de saída")
    args = parser.parse_args()

    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    db_path = Path(args.db) if args.db else root / "winthor_index.db"

    t, c, o = build_index(root, db_path)
    mb = db_path.stat().st_size / (1024 * 1024)
    print(f"Índice FTS5 gerado em {db_path.name} ({mb:.2f} MB): {t} tabelas, {c} colunas, {o} objetos.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
