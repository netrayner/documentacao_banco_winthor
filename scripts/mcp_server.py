#!/usr/bin/env python3
"""Servidor MCP (stdio JSON-RPC 2.0) para consulta cirúrgica ao Dicionário WinThor.

Zero dependências externas (usa apenas biblioteca padrão Python + sqlite3 FTS5).
Se `winthor_index.db` ainda não existir, gera o índice automaticamente na partida.

Tools expostas:
  - `get_table(table_name, column_filter?)`: retorna estrutura Markdown + regras SQL.
  - `search_columns(query, limit?)`: busca FTS5 por coluna ou descrição (ex.: "VLCBS", "IBS", "margem").
  - `search_tables(query, limit?)`: busca FTS5 por nome de tabela, descrição Oracle ou regras SQL.
  - `get_related(table_name)`: lista FKs de saída, tabelas que apontam para ela, views, PL/SQL e triggers.
  - `search_objects(query, object_type?, limit?)`: busca Views, Functions, Packages e Triggers.

Uso (stdio MCP):
    python3 scripts/mcp_server.py
"""

from __future__ import annotations

import json
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "winthor_index.db"

if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_search_index import build_index, compute_schema_signature  # noqa: E402


def ensure_db() -> sqlite3.Connection:
    current_sig = compute_schema_signature(ROOT)
    needs_rebuild = not DB_PATH.is_file()
    if not needs_rebuild:
        try:
            conn = sqlite3.connect(str(DB_PATH))
            row = conn.execute(
                "SELECT value FROM meta WHERE key = 'schema_signature'"
            ).fetchone()
            if not row or row[0] != current_sig:
                needs_rebuild = True
            conn.close()
        except sqlite3.Error:
            needs_rebuild = True

    if needs_rebuild:
        build_index(ROOT, DB_PATH)

    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn


def sanitize_fts_query(q: str) -> str:
    tokens = re.findall(r"[A-Za-z0-9_]+", q.strip())
    if not tokens:
        return ""
    return " ".join(f"{t}*" for t in tokens)


def tool_get_table(args: dict) -> str:
    name = (args.get("table_name") or "").strip().upper()
    col_filter = (args.get("column_filter") or "").strip().upper()
    if not name:
        return "Erro: informe `table_name`."
    path = ROOT / f"{name}.md"
    if not path.is_file():
        conn = ensure_db()
        try:
            row = conn.execute(
                "SELECT file_path FROM tables WHERE table_name = ?",
                (name,),
            ).fetchone()
        finally:
            conn.close()
        if row and row[0]:
            path = ROOT / row[0]
    if not path.is_file():
        matches = list(ROOT.glob(f"tables/*/{name}.md"))
        if matches:
            path = matches[0]
    if not path.is_file():
        return f"Tabela `{name}` não encontrada."
    text = path.read_text(encoding="utf-8")
    if not col_filter:
        return text

    out = []
    for line in text.splitlines():
        if line.startswith("|") and not line.startswith(("| Coluna |", "| --- |")):
            if col_filter in line.upper():
                out.append(line)
        else:
            out.append(line)
    return "\n".join(out)


def tool_get_table_profile(args: dict) -> str:
    name = (args.get("table_name") or "").strip().upper()
    if not name:
        return "Erro: informe `table_name`."
    conn = ensure_db()
    try:
        trow = conn.execute(
            "SELECT table_name, oracle_desc, col_count, file_path FROM tables WHERE table_name = ?",
            (name,),
        ).fetchone()
        if not trow:
            return f"Tabela `{name}` não encontrada."
        tname, oracle_desc, col_count, file_path = trow
        stats = conn.execute(
            "SELECT summary FROM objects WHERE object_type = 'STATS' AND related_tables = ? LIMIT 1",
            (name,),
        ).fetchone()
        indexes = conn.execute(
            "SELECT object_name, summary FROM objects WHERE object_type = 'INDEX' AND related_tables = ? ORDER BY object_name LIMIT 25",
            (name,),
        ).fetchall()
        checks = conn.execute(
            "SELECT object_name, summary FROM objects WHERE object_type = 'CHECK' AND related_tables = ? ORDER BY object_name LIMIT 20",
            (name,),
        ).fetchall()
        seqs = conn.execute(
            "SELECT object_name FROM objects WHERE object_type = 'SEQUENCE' AND object_name LIKE ? ORDER BY object_name LIMIT 10",
            (f"%{name}%",),
        ).fetchall()
    finally:
        conn.close()

    lines = [
        f"# Perfil da Tabela `{tname}`",
        f"- **Arquivo:** `{file_path}`",
        f"- **Colunas:** {col_count}",
    ]
    if oracle_desc:
        lines.append(f"- **Descrição Oracle:** {oracle_desc}")
    if stats:
        lines.append(f"- **Porte (`STATS`):** {stats[0]}")
    if indexes:
        lines.append(f"\n## Índices ({len(indexes)})")
        for iname, isum in indexes:
            lines.append(f"- `{iname}`: {isum}")
    if checks:
        lines.append(f"\n## Check Constraints ({len(checks)})")
        for cname, csum in checks:
            lines.append(f"- `{cname}`: {csum}")
    if seqs:
        lines.append(f"\n## Sequences ({len(seqs)})")
        lines.append(", ".join(f"`{s[0]}`" for s in seqs))
    return "\n".join(lines)


def tool_search_columns(args: dict) -> str:
    raw_q = (args.get("query") or "").strip()
    limit = min(max(int(args.get("limit") or 25), 1), 100)
    fts_q = sanitize_fts_query(raw_q)
    if not fts_q:
        return "Erro: informe `query`."

    conn = ensure_db()
    try:
        rows = conn.execute(
            """
            SELECT c.table_name, c.column_name, c.data_type, c.description, c.constraint_type, c.fk_target
            FROM columns_fts f
            JOIN columns c ON c.rowid = f.rowid
            WHERE columns_fts MATCH ?
            LIMIT ?
            """,
            (fts_q, limit),
        ).fetchall()
    finally:
        conn.close()

    if not rows:
        return f"Nenhuma coluna encontrada para `{raw_q}`."

    lines = [
        f"Resultados para `{raw_q}` ({len(rows)}):",
        "",
        "| Tabela | Coluna | Tipo | Descrição | Restrição | FK |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        lines.append(
            f"| {r['table_name']} | {r['column_name']} | {r['data_type']} | "
            f"{r['description']} | {r['constraint_type']} | {r['fk_target'] or '—'} |"
        )
    return "\n".join(lines)


def tool_search_tables(args: dict) -> str:
    raw_q = (args.get("query") or "").strip()
    limit = min(max(int(args.get("limit") or 20), 1), 50)
    fts_q = sanitize_fts_query(raw_q)
    if not fts_q:
        return "Erro: informe `query`."

    conn = ensure_db()
    try:
        rows = conn.execute(
            """
            SELECT t.table_name, t.col_count, t.oracle_desc
            FROM tables_fts f
            JOIN tables t ON t.rowid = f.rowid
            WHERE tables_fts MATCH ?
            LIMIT ?
            """,
            (fts_q, limit),
        ).fetchall()
    finally:
        conn.close()

    if not rows:
        return f"Nenhuma tabela encontrada para `{raw_q}`."

    lines = [f"Tabelas encontradas para `{raw_q}` ({len(rows)}):", ""]
    for r in rows:
        desc = f" — {r['oracle_desc']}" if r["oracle_desc"] else ""
        lines.append(f"- **{r['table_name']}** ({r['col_count']} colunas){desc}")
    return "\n".join(lines)


def tool_get_related(args: dict) -> str:
    name = (args.get("table_name") or "").strip().upper()
    if not name:
        return "Erro: informe `table_name`."

    conn = ensure_db()
    try:
        out_fks = conn.execute(
            "SELECT column_name, fk_target FROM columns WHERE table_name = ? AND fk_target <> '' ORDER BY column_name",
            (name,),
        ).fetchall()
        in_fks = conn.execute(
            "SELECT DISTINCT table_name, column_name FROM columns WHERE fk_target = ? ORDER BY table_name LIMIT 40",
            (name,),
        ).fetchall()
        objs = conn.execute(
            "SELECT object_type, object_name, file_path FROM objects WHERE related_tables LIKE ? ORDER BY object_type, object_name LIMIT 50",
            (f"%{name}%",),
        ).fetchall()
    finally:
        conn.close()

    lines = [f"# Relacionamentos de `{name}`", ""]
    lines.append("## FKs de Saída")
    if out_fks:
        for r in out_fks:
            lines.append(f"- `{name}.{r['column_name']}` -> `{r['fk_target']}`")
    else:
        lines.append("- Nenhuma FK explícita registrada.")

    lines.extend(["", "## Tabelas que referenciam esta tabela (FK de Entrada)"])
    if in_fks:
        for r in in_fks:
            lines.append(f"- `{r['table_name']}.{r['column_name']}` -> `{name}`")
    else:
        lines.append("- Nenhuma.")

    lines.extend(["", "## Views, PL/SQL e Triggers relacionados"])
    if objs:
        for r in objs:
            lines.append(f"- **{r['object_type']}** `{r['object_name']}` (`{r['file_path']}`)")
    else:
        lines.append("- Nenhum.")
    return "\n".join(lines)


def tool_search_objects(args: dict) -> str:
    raw_q = (args.get("query") or "").strip()
    obj_type = (args.get("object_type") or "").strip().upper()
    limit = min(max(int(args.get("limit") or 20), 1), 50)
    fts_q = sanitize_fts_query(raw_q)
    if not fts_q:
        return "Erro: informe `query`."

    conn = ensure_db()
    try:
        sql = """
            SELECT o.object_type, o.object_name, o.related_tables, o.file_path
            FROM objects_fts f
            JOIN objects o ON o.rowid = f.rowid
            WHERE objects_fts MATCH ?
        """
        params: list = [fts_q]
        if obj_type:
            sql += " AND o.object_type = ?"
            params.append(obj_type)
        sql += " LIMIT ?"
        params.append(limit)
        rows = conn.execute(sql, params).fetchall()
    finally:
        conn.close()

    if not rows:
        return f"Nenhum objeto encontrado para `{raw_q}`."

    lines = [f"Objetos encontrados para `{raw_q}` ({len(rows)}):", ""]
    for r in rows:
        lines.append(
            f"- **{r['object_type']}** `{r['object_name']}` (`{r['file_path']}`) — PC*: {r['related_tables'] or '—'}"
        )
    return "\n".join(lines)


TOOLS = [
    {
        "name": "get_table",
        "description": "Retorna a estrutura completa (colunas, tipos, PK/FK e regras SQL) de uma tabela WinThor (ex.: PCPEDC, PCNFSAID).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "table_name": {"type": "string", "description": "Nome da tabela (ex.: PCPEDC)"},
                "column_filter": {"type": "string", "description": "Filtro opcional de substring no nome/descrição da coluna"},
            },
            "required": ["table_name"],
        },
    },
    {
        "name": "search_columns",
        "description": "Busca instantânea (FTS5) por colunas ou descrições em todo o dicionário WinThor (55.736 colunas).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Termo de busca (ex.: CCLASSTRIB, VLCBS, margem)"},
                "limit": {"type": "integer", "description": "Máximo de resultados (padrão 25)"},
            },
            "required": ["query"],
        },
    },
    {
        "name": "search_tables",
        "description": "Busca tabelas WinThor por nome, descrição Oracle ou regras SQL.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Termo de busca"},
                "limit": {"type": "integer", "description": "Máximo de resultados (padrão 20)"},
            },
            "required": ["query"],
        },
    },
    {
        "name": "get_related",
        "description": "Lista FKs de entrada/saída, Views, objetos PL/SQL e Triggers ligados a uma tabela WinThor.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "table_name": {"type": "string", "description": "Nome da tabela (ex.: PCPRODUT)"},
            },
            "required": ["table_name"],
        },
    },
    {
        "name": "search_objects",
        "description": "Busca Views, Functions, Procedures, Packages, Triggers, Sequences, Indexes, Types, Jobs, MViews, Synonyms, Checks, Stats, Rotinas e Parâmetros do WinThor.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Termo ou nome de tabela"},
                "object_type": {"type": "string", "description": "Filtro opcional: VIEW, FUNCTION, PROCEDURE, PACKAGE, TRIGGER, SEQUENCE, INDEX, TYPE, JOB, MVIEW, SYNONYM, CHECK, STATS, ROTINA, PARAMETRO, PARAMETRO_WMS"},
                "limit": {"type": "integer", "description": "Máximo de resultados (padrão 20)"},
            },
            "required": ["query"],
        },
    },
    {
        "name": "get_table_profile",
        "description": "Retorna em 1 chamada o perfil resumido de uma tabela WinThor: arquivo, colunas, porte (NUM_ROWS), índices, check constraints e sequences.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "table_name": {"type": "string", "description": "Nome da tabela (ex.: PCMOV, PCPEDC)"},
            },
            "required": ["table_name"],
        },
    },
]

TOOL_DISPATCH = {
    "get_table": tool_get_table,
    "get_table_profile": tool_get_table_profile,
    "search_columns": tool_search_columns,
    "search_tables": tool_search_tables,
    "get_related": tool_get_related,
    "search_objects": tool_search_objects,
}


def handle_request(req: dict) -> dict | None:
    method = req.get("method")
    req_id = req.get("id")
    params = req.get("params") or {}

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "winthor-docs-mcp", "version": "1.0.0"},
            },
        }
    if method == "notifications/initialized":
        return None
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") or {}
        fn = TOOL_DISPATCH.get(name)
        if not fn:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32601, "message": f"Tool desconhecida: {name}"},
            }
        try:
            text = fn(args)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": text}]},
            }
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": f"Erro: {exc}"}], "isError": True},
            }

    if req_id is None:
        return None
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Método não suportado: {method}"},
    }


def main() -> int:
    ensure_db().close()
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        resp = handle_request(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
