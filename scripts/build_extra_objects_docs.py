#!/usr/bin/env python3
"""Gera documentação Markdown para objetos extras do Oracle WinThor.

Lê os CSVs em `scripts/extracts/`:
  - winthor_sequences.csv -> sequences/_INDICE_SEQUENCES.md
  - winthor_indexes.csv   -> indexes/_INDICE_INDEXES.md
  - winthor_types.csv     -> types/_INDICE_TYPES.md
  - winthor_jobs.csv      -> jobs/_INDICE_JOBS.md
  - winthor_mviews.csv    -> mviews/_INDICE_MVIEWS.md
  - winthor_synonyms.csv  -> synonyms/_INDICE_SYNONYMS.md
"""

from __future__ import annotations

import csv
from pathlib import Path


def esc(val: str | None) -> str:
    if not val:
        return "—"
    return " ".join(val.replace("|", r"\|").splitlines()).strip() or "—"


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_lf(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    extracts = root / "scripts" / "extracts"

    # Mapa de tabelas para links clicáveis
    table_links = {
        p.stem.upper(): p.relative_to(root).as_posix()
        for p in root.glob("tables/*/*.md")
    }

    # 1. Sequences
    seqs = read_csv(extracts / "winthor_sequences.csv")
    if seqs:
        lines = [
            "# 🔢 Sequences do Oracle WinThor",
            "",
            f"- **Total de sequences mapeadas:** **{len(seqs)}**",
            "",
            "| Sequence | Min | Max | Incremento | Cycle | Order | Cache | Último Número |",
            "| --- | ---: | ---: | ---: | :---: | :---: | ---: | ---: |",
        ]
        for r in seqs:
            lines.append(
                f"| `{esc(r.get('SEQUENCE_NAME'))}` | {esc(r.get('MIN_VALUE'))} | {esc(r.get('MAX_VALUE'))} "
                f"| {esc(r.get('INCREMENT_BY'))} | {esc(r.get('CYCLE_FLAG'))} | {esc(r.get('ORDER_FLAG'))} "
                f"| {esc(r.get('CACHE_SIZE'))} | {esc(r.get('LAST_NUMBER'))} |"
            )
        write_lf(root / "sequences" / "_INDICE_SEQUENCES.md", "\n".join(lines) + "\n")
        print(f"sequences/_INDICE_SEQUENCES.md: {len(seqs)} sequences")

    # 2. Indexes
    idxs = read_csv(extracts / "winthor_indexes.csv")
    if idxs:
        lines = [
            "# ⚡ Índices de Tabelas (`PC*`) do Oracle WinThor",
            "",
            f"- **Total de índices mapeados:** **{len(idxs)}**",
            "",
            "| Tabela | Índice | Tipo | Unicidade | Colunas |",
            "| --- | --- | --- | --- | --- |",
        ]
        for r in idxs:
            tname = (r.get("TABLE_NAME") or "").upper()
            tcell = f"[{tname}](../{table_links[tname]})" if tname in table_links else f"`{tname}`"
            lines.append(
                f"| {tcell} | `{esc(r.get('INDEX_NAME'))}` | {esc(r.get('INDEX_TYPE'))} "
                f"| {esc(r.get('UNIQUENESS'))} | {esc(r.get('COLUMNS'))} |"
            )
        write_lf(root / "indexes" / "_INDICE_INDEXES.md", "\n".join(lines) + "\n")
        print(f"indexes/_INDICE_INDEXES.md: {len(idxs)} índices")

    # 3. Types
    types = read_csv(extracts / "winthor_types.csv")
    if types:
        lines = [
            "# 🧩 Object Types do Oracle WinThor",
            "",
            f"- **Total de types mapeados:** **{len(types)}**",
            "",
            "| Type | Typecode | Atributos | Métodos | Incompleto | Final |",
            "| --- | --- | ---: | ---: | :---: | :---: |",
        ]
        for r in types:
            lines.append(
                f"| `{esc(r.get('TYPE_NAME'))}` | {esc(r.get('TYPECODE'))} | {esc(r.get('ATTRIBUTES'))} "
                f"| {esc(r.get('METHODS'))} | {esc(r.get('INCOMPLETE'))} | {esc(r.get('FINAL'))} |"
            )
        write_lf(root / "types" / "_INDICE_TYPES.md", "\n".join(lines) + "\n")
        print(f"types/_INDICE_TYPES.md: {len(types)} types")

    # 4. Jobs
    jobs = read_csv(extracts / "winthor_jobs.csv")
    if jobs:
        lines = [
            "# ⏱️ Scheduler Jobs do Oracle WinThor",
            "",
            f"- **Total de jobs mapeados:** **{len(jobs)}**",
            "",
            "| Job | Tipo | Ativo | Estado | Intervalo | Comentários |",
            "| --- | --- | :---: | --- | --- | --- |",
        ]
        for r in jobs:
            lines.append(
                f"| `{esc(r.get('JOB_NAME'))}` | {esc(r.get('JOB_TYPE'))} | {esc(r.get('ENABLED'))} "
                f"| {esc(r.get('STATE'))} | {esc(r.get('REPEAT_INTERVAL'))} | {esc(r.get('COMMENTS'))} |"
            )
        write_lf(root / "jobs" / "_INDICE_JOBS.md", "\n".join(lines) + "\n")
        print(f"jobs/_INDICE_JOBS.md: {len(jobs)} jobs")

    # 5. Materialized Views
    mviews = read_csv(extracts / "winthor_mviews.csv")
    if mviews:
        lines = [
            "# 🗂️ Materialized Views do Oracle WinThor",
            "",
            f"- **Total de materialized views mapeadas:** **{len(mviews)}**",
            "",
            "| MView | Refresh Mode | Refresh Method | Build | Fast Refresh | Staleness | Query |",
            "| --- | --- | --- | --- | :---: | --- | --- |",
        ]
        for r in mviews:
            q = esc(r.get("QUERY"))
            if len(q) > 200:
                q = q[:197] + "..."
            lines.append(
                f"| `{esc(r.get('MVIEW_NAME'))}` | {esc(r.get('REFRESH_MODE'))} | {esc(r.get('REFRESH_METHOD'))} "
                f"| {esc(r.get('BUILD_MODE'))} | {esc(r.get('FAST_REFRESHABLE'))} | {esc(r.get('STALENESS'))} | `{q}` |"
            )
        write_lf(root / "mviews" / "_INDICE_MVIEWS.md", "\n".join(lines) + "\n")
        print(f"mviews/_INDICE_MVIEWS.md: {len(mviews)} mviews")

    # 6. Synonyms
    syns = read_csv(extracts / "winthor_synonyms.csv")
    if syns:
        lines = [
            "# 🔗 Synonyms Locais do Oracle WinThor",
            "",
            f"- **Total de synonyms mapeados (sem `DB_LINK`):** **{len(syns)}**",
            "",
            "| Synonym | Owner Alvo | Objeto Alvo |",
            "| --- | --- | --- |",
        ]
        for r in syns:
            lines.append(
                f"| `{esc(r.get('SYNONYM_NAME'))}` | {esc(r.get('TABLE_OWNER'))} | `{esc(r.get('TABLE_NAME'))}` |"
            )
        write_lf(root / "synonyms" / "_INDICE_SYNONYMS.md", "\n".join(lines) + "\n")
        print(f"synonyms/_INDICE_SYNONYMS.md: {len(syns)} synonyms")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
