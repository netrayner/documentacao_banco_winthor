#!/usr/bin/env python3
"""Importa comentários de tabelas/views e cabeçalhos PL/SQL extraídos do Oracle.

Lê os CSVs opcionais gerados por `scripts/extract_comments_oracle.sql`:
  - `scripts/winthor_tab_comments.csv`    -> adiciona descrição em `PC*.md` e `views/*.md`
  - `scripts/winthor_source_comments.csv` -> adiciona comentários de cabeçalho em `plsql/*.md`

É idempotente (usa marcadores ou detecta bloco já inserido) e não altera o layout
das tabelas Markdown. Após importar em `PC*.md`, execute `build_dictionary.py`.

Uso:
    python3 scripts/import_comments.py --dry-run
    python3 scripts/import_comments.py
"""

from __future__ import annotations

import argparse
import csv
import re
from collections import defaultdict
from pathlib import Path

COMMENT_PREFIX = "> **Descrição (Oracle):** "
PLSQL_HEADER = "### Comentários do Código (Oracle)"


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
    return [
        {(k or "").strip().upper(): (v or "").strip() for k, v in r.items()}
        for r in reader
    ]


def write_lf(path: Path, content: str) -> None:
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)


def upsert_tab_comment(path: Path, comment: str) -> bool:
    clean = re.sub(r"\s+", " ", comment).strip()
    # Mesmo artefato de charset do export Oracle: " — " vira " ¿ " e aspas
    # viram pares "¿...¿". Normaliza de volta (ver import_descriptions.py).
    clean = clean.replace(" ¿ ", " — ")
    clean = re.sub(r"¿([^¿|]{1,120})¿", r'"\1"', clean)
    if not clean:
        return False
    lines = path.read_text(encoding="utf-8").splitlines()
    new_line = f"{COMMENT_PREFIX}{clean}"

    # Atualiza se já existir
    for i, l in enumerate(lines[:10]):
        if l.startswith(COMMENT_PREFIX):
            if l == new_line:
                return False
            lines[i] = new_line
            write_lf(path, "\n".join(lines) + "\n")
            return True

    # Insere logo após o título (# 📊 Tabela: ... ou # 👁️ View: ...)
    if lines and lines[0].startswith("# "):
        updated = [lines[0], "", new_line] + lines[1:]
        write_lf(path, "\n".join(updated) + "\n")
        return True
    return False


def import_tab_comments(csv_path: Path, root: Path, dry_run: bool) -> int:
    rows = read_csv_rows(csv_path)
    changed = 0
    for r in rows:
        obj = r.get("OBJETO", "").upper()
        tipo = r.get("TIPO", "").upper()
        comment = r.get("COMENTARIO", "")
        if not obj or not comment:
            continue
        target = (root / "views" / f"{obj}.md") if tipo == "VIEW" else (root / f"{obj}.md")
        if not target.is_file():
            continue
        if dry_run:
            txt = target.read_text(encoding="utf-8")
            clean_c = re.sub(r"\s+", " ", comment).strip()
            if f"{COMMENT_PREFIX}{clean_c}" not in txt:
                changed += 1
        else:
            if upsert_tab_comment(target, comment):
                changed += 1
    return changed


def clean_comment_line(line: str) -> str:
    s = line.strip()
    s = re.sub(r"^(--+|/\*+|\*+/|\*+)\s*", "", s)
    s = re.sub(r"\s*\*+/$", "", s).strip()
    return s


def import_source_comments(csv_path: Path, root: Path, dry_run: bool) -> int:
    rows = read_csv_rows(csv_path)
    grouped: dict[str, list[str]] = defaultdict(list)
    for r in rows:
        obj = r.get("OBJETO", "").upper()
        tipo = r.get("TIPO", "").upper()
        txt = clean_comment_line(r.get("TEXTO", ""))
        if not obj or not txt or tipo == "TRIGGER":
            continue
        if len(txt) < 3:
            continue
        grouped[obj].append(txt)

    changed = 0
    plsql_dir = root / "plsql"
    for obj, comment_lines in grouped.items():
        target = plsql_dir / f"{obj}.md"
        if not target.is_file():
            continue
        # Deduplica mantendo ordem
        deduped = list(dict.fromkeys(comment_lines))[:25]
        block = "\n".join(
            [PLSQL_HEADER, "", "```text", *deduped, "```", ""]
        )
        content = target.read_text(encoding="utf-8")
        if PLSQL_HEADER in content:
            new_content = re.sub(
                rf"{re.escape(PLSQL_HEADER)}\n\n```text\n.*?\n```\n\n?",
                block + "\n",
                content,
                flags=re.DOTALL,
            )
        else:
            marker = "### Assinaturas e Parâmetros"
            if marker not in content:
                continue
            new_content = content.replace(marker, block + "\n" + marker, 1)

        if new_content != content:
            changed += 1
            if not dry_run:
                write_lf(target, new_content)
    return changed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=None, help="raiz do repositório")
    parser.add_argument("--dry-run", action="store_true", help="apenas relata alterações")
    args = parser.parse_args()

    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    scripts_dir = root / "scripts"
    tab_csv = scripts_dir / "winthor_tab_comments.csv"
    src_csv = scripts_dir / "winthor_source_comments.csv"

    ran = False
    if tab_csv.is_file():
        n = import_tab_comments(tab_csv, root, args.dry_run)
        print(f"Comentários de tabelas/views {'a atualizar' if args.dry_run else 'atualizados'}: {n}")
        ran = True
    if src_csv.is_file():
        n = import_source_comments(src_csv, root, args.dry_run)
        print(f"Comentários PL/SQL {'a atualizar' if args.dry_run else 'atualizados'}: {n}")
        ran = True

    if not ran:
        print(
            "Nenhum CSV encontrado em scripts/ "
            "(esperado: winthor_tab_comments.csv e/ou winthor_source_comments.csv)."
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
