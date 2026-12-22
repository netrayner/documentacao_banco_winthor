#!/usr/bin/env python3
"""Gera documentação Markdown para objetos extras e metadados do Oracle WinThor.

Lê os CSVs em `scripts/extracts/`:
  - winthor_sequences.csv         -> sequences/_INDICE_SEQUENCES.md
  - winthor_indexes.csv           -> indexes/_INDICE_INDEXES.md
  - winthor_types.csv             -> types/_INDICE_TYPES.md
  - winthor_jobs.csv              -> jobs/_INDICE_JOBS.md
  - winthor_mviews.csv            -> mviews/_INDICE_MVIEWS.md
  - winthor_synonyms.csv          -> synonyms/_INDICE_SYNONYMS.md
  - winthor_check_constraints.csv -> metadata/_INDICE_CHECK_CONSTRAINTS.md
  - winthor_table_stats.csv       -> metadata/_INDICE_TABLE_STATS.md
  - winthor_rotinas.csv           -> metadata/_INDICE_ROTINAS.md
  - winthor_param_descricoes.csv  -> metadata/_INDICE_PARAMETROS.md
  - winthor_param_wms.csv         -> metadata/_INDICE_PARAMETROS_WMS.md
"""

from __future__ import annotations

import csv
import re
from pathlib import Path


def esc(val: str | None) -> str:
    if not val:
        return "—"
    return " ".join(val.replace("|", r"\|").splitlines()).strip() or "—"


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        return []
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        text = raw.decode("latin-1", errors="replace")
    return list(csv.DictReader(text.splitlines()))


def write_lf(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    extracts = root / "scripts" / "extracts"

    table_links = {
        p.stem.upper(): p.relative_to(root).as_posix()
        for p in root.glob("tables/*/*.md")
    }

    def tlink(name: str) -> str:
        t = (name or "").upper()
        return f"[{t}](../{table_links[t]})" if t in table_links else f"`{t}`"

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
            lines.append(
                f"| {tlink(r.get('TABLE_NAME', ''))} | `{esc(r.get('INDEX_NAME'))}` | {esc(r.get('INDEX_TYPE'))} "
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

    # 7. Check Constraints (apenas regras de domínio / não-trivial além de IS NOT NULL)
    checks = read_csv(extracts / "winthor_check_constraints.csv")
    if checks:
        domain_checks = [
            r for r in checks
            if not re.match(r'^"?[A-Z0-9_$#]+"?\s+IS\s+NOT\s+NULL$', (r.get("SEARCH_CONDITION") or "").strip(), re.I)
        ]
        lines = [
            "# ✅ Check Constraints (Regras de Domínio) do WinThor",
            "",
            f"- **Total de check constraints de domínio:** **{len(domain_checks)}** (de {len(checks)} constraints `C` totais, filtrando `IS NOT NULL` simples)",
            "",
            "| Tabela | Constraint | Coluna | Condição |",
            "| --- | --- | --- | --- |",
        ]
        for r in domain_checks:
            lines.append(
                f"| {tlink(r.get('TABLE_NAME', ''))} | `{esc(r.get('CONSTRAINT_NAME'))}` | `{esc(r.get('COLUMN_NAME'))}` | `{esc(r.get('SEARCH_CONDITION'))}` |"
            )
        write_lf(root / "metadata" / "_INDICE_CHECK_CONSTRAINTS.md", "\n".join(lines) + "\n")
        print(f"metadata/_INDICE_CHECK_CONSTRAINTS.md: {len(domain_checks)} checks (de {len(checks)})")

    # 8. Table Stats
    stats = read_csv(extracts / "winthor_table_stats.csv")
    if stats:
        lines = [
            "# 📈 Estatísticas de Porte das Tabelas (`PC*`)",
            "",
            f"- **Total de tabelas:** **{len(stats)}**",
            "- *Uso:* ajuda a evitar *full table scans* e escolher filtros seletivos em tabelas grandes.",
            "",
            "| Tabela | Linhas (`NUM_ROWS`) | Blocos | Tam. Médio Linha | Última Análise |",
            "| --- | ---: | ---: | ---: | --- |",
        ]
        for r in stats:
            lines.append(
                f"| {tlink(r.get('TABLE_NAME', ''))} | {esc(r.get('NUM_ROWS'))} | {esc(r.get('BLOCKS'))} "
                f"| {esc(r.get('AVG_ROW_LEN'))} | {esc(r.get('LAST_ANALYZED'))} |"
            )
        write_lf(root / "metadata" / "_INDICE_TABLE_STATS.md", "\n".join(lines) + "\n")
        print(f"metadata/_INDICE_TABLE_STATS.md: {len(stats)} tabelas")

    # 9. Rotinas
    rotinas = read_csv(extracts / "winthor_rotinas.csv")
    if rotinas:
        lines = [
            "# 🧭 Rotinas do ERP WinThor (`PCROTINA`)",
            "",
            f"- **Total de rotinas mapeadas:** **{len(rotinas)}**",
            "",
            "| Código | Rotina | Módulo | Submódulo | Status | Web | Descrição |",
            "| ---: | --- | --- | --- | :---: | :---: | --- |",
        ]
        for r in rotinas:
            mod = f"{r.get('CODMODULO', '')} - {r.get('MODULO', '')}".strip(" -") or "—"
            sub = f"{r.get('CODSUBMODULO', '')} - {r.get('SUBMODULO', '')}".strip(" -") or "—"
            lines.append(
                f"| {esc(r.get('CODIGO'))} | {esc(r.get('NOMEROTINA'))} | {esc(mod)} | {esc(sub)} "
                f"| {esc(r.get('STATUS'))} | {esc(r.get('ROTINAWEB'))} | {esc(r.get('DESCRICAO'))} |"
            )
        write_lf(root / "metadata" / "_INDICE_ROTINAS.md", "\n".join(lines) + "\n")
        print(f"metadata/_INDICE_ROTINAS.md: {len(rotinas)} rotinas")

    # 10. Parâmetros de Filial (sem valores)
    params = read_csv(extracts / "winthor_param_descricoes.csv")
    if params:
        lines = [
            "# ⚙️ Parâmetros de Filial (`PCMETAPARAMFILIAL` — sem valores)",
            "",
            f"- **Total de parâmetros documentados:** **{len(params)}**",
            "- *Segurança:* contém apenas metadados/descrições; nenhum valor configurado é exportado.",
            "",
            "| ID | Parâmetro | Título | Por Filial | Tipo | Ajuda |",
            "| ---: | --- | --- | :---: | :---: | --- |",
        ]
        for r in params:
            ajuda = esc(r.get("TEXTOAJUDA"))
            if len(ajuda) > 220:
                ajuda = ajuda[:217] + "..."
            lines.append(
                f"| {esc(r.get('ID'))} | `{esc(r.get('PARAMETRO'))}` | {esc(r.get('TITULO'))} "
                f"| {esc(r.get('PORFILIAL'))} | {esc(r.get('TIPODADOS'))} | {ajuda} |"
            )
        write_lf(root / "metadata" / "_INDICE_PARAMETROS.md", "\n".join(lines) + "\n")
        print(f"metadata/_INDICE_PARAMETROS.md: {len(params)} parâmetros")

    # 11. Parâmetros WMS (sem valores)
    wms = read_csv(extracts / "winthor_param_wms.csv")
    if wms:
        lines = [
            "# 📦 Parâmetros WMS (`PCPARAMETROWMS` — sem valores)",
            "",
            f"- **Total de parâmetros WMS documentados:** **{len(wms)}**",
            "- *Segurança:* contém apenas metadados/descrições; nenhum valor configurado é exportado.",
            "",
            "| Parâmetro | Título | Processo | Tipo | Descrição |",
            "| --- | --- | --- | --- | --- |",
        ]
        for r in wms:
            desc = esc(r.get("DESCRICAO"))
            if len(desc) > 260:
                desc = desc[:257] + "..."
            lines.append(
                f"| `{esc(r.get('PARAMETRO'))}` | {esc(r.get('TITULO'))} | {esc(r.get('PROCESSO'))} "
                f"| {esc(r.get('TIPO'))} | {desc} |"
            )
        write_lf(root / "metadata" / "_INDICE_PARAMETROS_WMS.md", "\n".join(lines) + "\n")
        print(f"metadata/_INDICE_PARAMETROS_WMS.md: {len(wms)} parâmetros WMS")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
