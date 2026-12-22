#!/usr/bin/env python3
"""Regenera os artefatos consolidados, contextos modulares e metadados do dicionário WinThor.

O que faz:
  1. Lê `schema_metadata.json` na raiz do repositório (e atualiza versão do
     WinThor, data de extração ou rotina quando informados por CLI).
  2. Varre todos os arquivos `PC*.md` e calcula a contagem exata de tabelas
     e colunas documentadas.
  3. Regenera `llms-full.txt` como arquivo consolidado canônico.
  4. Regenera os contextos fatiados (Nível 1) para caberem em qualquer janela
     de contexto de IA:
       - `llms-core.txt`
       - `llms-vendas.txt`
       - `llms-compras.txt`
       - `llms-estoque-wms.txt`
       - `llms-financeiro.txt`
       - `llms-fiscal-reforma.txt`
  5. Regenera `_INDICE_GERAL.md` em LF com metadados e links para todas as
     tabelas.
  6. Atualiza `schema_metadata.json` com os números reais do build.

Uso:
    python3 scripts/build_dictionary.py
    python3 scripts/build_dictionary.py --check
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

TABLE_ROW_RE = re.compile(r"^\|[^|]+\|[^|]+\|")
SEPARATOR_ROW_RE = re.compile(r"^\|\s*:?-{3,}:?\s*\|")
HEADER_ROW_RE = re.compile(r"^\|\s*Coluna\s*\|\s*Tipo\s*\|")
LEGACY_FIXED_HDR_RE = re.compile(r"Coluna\s+Tipo/Tamanho\s+Descrição da Coluna")
NAN_RE = re.compile(r"\bNaN\b")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

TAX_REFORM_RE = re.compile(r"(IBSCBS|CREDITO\s*PRESUMIDO|CCLASSTRIB|VLCBS|ALIQCBS|ALIQIBSUF|FORMULA_BASE_CBSIBS)", re.IGNORECASE)

MODULE_SLICES: dict[str, tuple[str, list[str]]] = {
    "llms-core.txt": (
        "Core (25 Tabelas Essenciais do WinThor)",
        [
            "PCPEDC", "PCPEDI", "PCNFSAID", "PCMOV", "PCMOVCOMPLE",
            "PCCLIENT", "PCPRODUT", "PCTABPR", "PCEST", "PCFILIAL",
            "PCUSUARI", "PCSUPERV", "PCFORNEC", "PCNFENT", "PCESTCOM",
            "PCPEDIDO", "PCITEM", "PCPREST", "PCLANC", "PCCONTA",
            "PCGRUPO", "PCCOB", "PCPLPAG", "PCCARREG", "PCEMPR",
        ],
    ),
    "llms-vendas.txt": (
        "Módulo: Vendas, Faturamento, Clientes & Carregamento",
        [
            "PCPEDC", "PCPEDI", "PCNFSAID", "PCMOV", "PCMOVCOMPLE",
            "PCCARREG", "PCCLIENT", "PCCOB", "PCUSUARI", "PCSUPERV",
            "PCGERENTE", "PCPLPAG", "PCREGIAO", "PCPRACA", "PCMOTCANCPED",
            "PCORCAVENDAC", "PCORCAVENDAI", "PCDESCONTO", "PCTABPR",
        ],
    ),
    "llms-compras.txt": (
        "Módulo: Compras, Entradas & Fornecedores",
        [
            "PCPEDIDO", "PCITEM", "PCNFENT", "PCNFENTXML", "PCESTCOM",
            "PCFORNEC", "PCBONUSC", "PCBONUSI", "PCCOTACOMPRA",
            "PCPEDCOMPRAOPERLOGCAB", "PCPEDCOMPRAOPERLOGITE", "PCMOV",
        ],
    ),
    "llms-estoque-wms.txt": (
        "Módulo: Estoque & WMS",
        [
            "PCEST", "PCHISTEST", "PCESTEND", "PCENDERECO", "PCMOVEND",
            "PCMOVENDPEND", "PCABSTECEWMS", "PCCONFERENCIAWMS",
            "PCINVENT", "PCINVENTITENS", "PCWMS", "PCWMSERRO", "PCEMPR",
        ],
    ),
    "llms-financeiro.txt": (
        "Módulo: Financeiro, Contábil & DRE (Rotinas 124/125)",
        [
            "PCPREST", "PCLANC", "PCBANCO", "PCCONTA", "PCGRUPO",
            "PCAUXLAN", "PCCONTABIL", "PCVERBA", "PCMOVCR", "PCCLIENT", "PCFORNEC",
        ],
    ),
    "llms-fiscal-reforma.txt": (
        "Módulo: Fiscal, Tributação & Reforma Tributária (IBS / CBS / IS)",
        [
            "PCTRIBUT", "PCTRIBFIGURA", "PCCSTTRIBUTACAOIBSCBS",
            "PCAPURACAOFISCALENTRADA", "PCAPURACAOFISCALSAIDA",
            "PCCODIGOCREDITOPRESUMIDO", "PCCONTROLETRIBUT",
            "PCCONTROLELIVROFISCAL", "PCAPURACAOICMS", "PCNFBASE",
            "PCNFBASEPREFAT", "PCEMBALAGEM", "PCNFSAID", "PCNFENT",
            "PCMOV", "PCITEM", "PCPRODUT", "PCTABPR",
        ],
    ),
}


def count_table_columns(text: str) -> int:
    """Conta colunas na tabela principal de estrutura de um arquivo PC*.md."""
    in_main_table = False
    count = 0
    for line in text.splitlines():
        if HEADER_ROW_RE.match(line):
            in_main_table = True
            continue
        if in_main_table:
            if SEPARATOR_ROW_RE.match(line):
                continue
            if TABLE_ROW_RE.match(line):
                count += 1
            else:
                break
    return count


def load_metadata(path: Path) -> dict:
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    return {
        "winthor_version": "Não registrada (registrar na próxima extração do Oracle)",
        "extracted_at": "Não registrada",
        "extraction_routine": "Não registrada",
        "last_build_at": dt.date.today().isoformat(),
        "tables_count": 0,
        "columns_count": 0,
        "llms_full_lines": 0,
        "llms_full_bytes": 0,
        "notes": "",
    }


def write_lf(path: Path, content: str) -> None:
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)


def build_llms_full(tables: list[tuple[Path, str]], meta: dict) -> str:
    header = "\n".join(
        [
            "# Dicionário de Dados TOTVS WinThor (Oracle) — Contexto Completo",
            "",
            f"- **Versão do WinThor:** {meta['winthor_version']}",
            f"- **Data da extração do schema:** {meta['extracted_at']}",
            f"- **Origem/Rotina de extração:** {meta['extraction_routine']}",
            f"- **Última geração consolidada:** {meta['last_build_at']}",
            f"- **Tabelas documentadas:** {meta['tables_count']}",
            f"- **Colunas documentadas:** {meta['columns_count']}",
            "",
            "---",
            "",
        ]
    )
    chunks = [header]
    for _path, text in tables:
        chunks.append(text.rstrip("\n"))
        chunks.append("\n\n")
    return "".join(chunks).rstrip("\n") + "\n"


def build_slice_file(
    title: str,
    table_names: list[str],
    table_map: dict[str, str],
    meta: dict,
) -> str:
    selected = [name for name in table_names if name in table_map]
    header = "\n".join(
        [
            f"# Dicionário TOTVS WinThor — {title}",
            "",
            f"- **Versão do WinThor:** {meta['winthor_version']} (`{meta['extracted_at']}`)",
            f"- **Tabelas incluídas neste recorte:** {len(selected)} ({', '.join(selected)})",
            "",
            "---",
            "",
        ]
    )
    chunks = [header]
    for name in selected:
        chunks.append(table_map[name].rstrip("\n"))
        chunks.append("\n\n")
    return "".join(chunks).rstrip("\n") + "\n"


def build_indice_geral(tables: list[tuple[Path, str]], meta: dict) -> str:
    lines = [
        "# 📑 Dicionário de Dados do Banco de Dados WinThor",
        "",
        f"- **Tabelas operacionais mapeadas:** **{meta['tables_count']}**",
        f"- **Colunas documentadas:** **{meta['columns_count']}**",
        f"- **Versão do WinThor:** {meta['winthor_version']}",
        f"- **Data da extração do schema:** {meta['extracted_at']}",
        f"- **Última geração:** {meta['last_build_at']}",
        "",
        "## 🗂️ Lista de Tabelas (Clique para acessar a estrutura)",
        "",
    ]
    for path, _text in tables:
        rel = path.relative_to(path.parents[2]).as_posix()
        lines.append(f"- [{path.stem}]({rel})")
    lines.append("")
    return "\n".join(lines)


def run_checks(root: Path) -> int:
    """Executa verificações de integridade no repositório."""
    errors: list[str] = []
    table_files = sorted(root.glob("tables/*/*.md"))

    nan_files = 0
    legacy_files = 0
    cr_files = 0
    total_cols = 0

    for p in table_files:
        raw = p.read_bytes()
        if b"\r" in raw:
            cr_files += 1
        text = raw.decode("utf-8")
        if LEGACY_FIXED_HDR_RE.search(text):
            legacy_files += 1
        if NAN_RE.search(text):
            nan_files += 1
        cols = count_table_columns(text)
        if cols == 0:
            errors.append(f"{p.name}: nenhuma coluna encontrada na tabela Markdown")
        total_cols += cols

    if cr_files:
        errors.append(f"{cr_files} arquivo(s) PC*.md ainda contêm CR (\\r)")
    if legacy_files:
        errors.append(f"{legacy_files} arquivo(s) PC*.md ainda em largura fixa")
    if nan_files:
        errors.append(f"{nan_files} arquivo(s) PC*.md ainda contêm 'NaN'")

    if (root / "DICIONARIO_WINTHOR_COMPLETO.md").exists():
        errors.append("Arquivo duplicado DICIONARIO_WINTHOR_COMPLETO.md ainda existe")

    llms_full = root / "llms-full.txt"
    if not llms_full.is_file():
        errors.append("llms-full.txt não encontrado")
    else:
        raw_full = llms_full.read_bytes()
        if b"\r" in raw_full:
            errors.append("llms-full.txt contém CR (\\r)")
        txt_full = raw_full.decode("utf-8")
        if NAN_RE.search(txt_full):
            errors.append("llms-full.txt contém marcador 'NaN'")
        if LEGACY_FIXED_HDR_RE.search(txt_full):
            errors.append("llms-full.txt ainda contém cabeçalho em largura fixa")

    for slice_name in MODULE_SLICES:
        if not (root / slice_name).is_file():
            errors.append(f"Contexto modular {slice_name} não encontrado")

    for doc_name in ["README.md", "llms.txt", "_INDICE_GERAL.md", "ai.txt", "CONTRIBUTING.md"]:
        doc = root / doc_name
        if not doc.is_file():
            continue
        txt = doc.read_text(encoding="utf-8")
        for link in MD_LINK_RE.findall(txt):
            if link.startswith(("http://", "https://", "#")):
                continue
            target = link.split("#", 1)[0]
            if target and not (root / target).exists():
                errors.append(f"{doc_name}: link quebrado -> {link}")

    for folder in ("views", "plsql", "triggers"):
        d = root / folder
        if not d.is_dir():
            continue
        for doc in sorted(d.glob("*.md")):
            txt = doc.read_text(encoding="utf-8")
            for link in MD_LINK_RE.findall(txt):
                if link.startswith(("http://", "https://", "#")):
                    continue
                target_path = (doc.parent / link.split("#", 1)[0]).resolve()
                if not target_path.exists():
                    errors.append(f"{folder}/{doc.name}: link quebrado -> {link}")

    meta_path = root / "schema_metadata.json"
    if not meta_path.is_file():
        errors.append("schema_metadata.json não encontrado")
    else:
        meta = load_metadata(meta_path)
        if meta.get("tables_count") != len(table_files):
            errors.append(
                f"schema_metadata.json tables_count={meta.get('tables_count')} "
                f"difere do real ({len(table_files)})"
            )
        if meta.get("columns_count") != total_cols:
            errors.append(
                f"schema_metadata.json columns_count={meta.get('columns_count')} "
                f"difere do real ({total_cols})"
            )

    print(f"Tabelas verificadas: {len(table_files)}")
    print(f"Colunas verificadas: {total_cols}")
    if errors:
        print(f"Falhas encontradas ({len(errors)}):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("Integridade OK: 0 erros.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=None, help="raiz do repositório (padrão: pai de scripts/)")
    parser.add_argument("--winthor-version", default=None, help="versão do ERP WinThor extraída")
    parser.add_argument("--extracted-at", default=None, help="data da extração (YYYY-MM-DD)")
    parser.add_argument("--extraction-routine", default=None, help="rotina/query de extração")
    parser.add_argument("--notes", default=None, help="observações da extração")
    parser.add_argument("--check", action="store_true", help="apenas valida integridade, sem escrever")
    args = parser.parse_args()

    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent

    if args.check:
        return run_checks(root)

    meta_path = root / "schema_metadata.json"
    meta = load_metadata(meta_path)

    if args.winthor_version is not None:
        meta["winthor_version"] = args.winthor_version
    if args.extracted_at is not None:
        meta["extracted_at"] = args.extracted_at
    if args.extraction_routine is not None:
        meta["extraction_routine"] = args.extraction_routine
    if args.notes is not None:
        meta["notes"] = args.notes

    meta["last_build_at"] = dt.date.today().isoformat()

    table_paths = sorted(root.glob("tables/*/*.md"))
    tables: list[tuple[Path, str]] = []
    table_map: dict[str, str] = {}
    total_columns = 0
    for path in table_paths:
        text = path.read_text(encoding="utf-8")
        total_columns += count_table_columns(text)
        tables.append((path, text))
        table_map[path.stem.upper()] = text

    meta["tables_count"] = len(tables)
    meta["columns_count"] = total_columns

    llms_full_content = build_llms_full(tables, meta)
    llms_full_path = root / "llms-full.txt"
    write_lf(llms_full_path, llms_full_content)

    meta["llms_full_lines"] = llms_full_content.count("\n")
    meta["llms_full_bytes"] = llms_full_path.stat().st_size

    # Gera contextos fatiados (Nível 1)
    for slice_name, (title, names) in MODULE_SLICES.items():
        # Para Reforma Tributária, inclui também qualquer tabela com IBSCBS no nome
        extra = []
        if slice_name == "llms-fiscal-reforma.txt":
            extra = [t for t in sorted(table_map) if t not in names and TAX_REFORM_RE.search(t)]
        slice_content = build_slice_file(title, names + extra, table_map, meta)
        slice_path = root / slice_name
        write_lf(slice_path, slice_content)
        kb = slice_path.stat().st_size / 1024
        print(f"  {slice_name}: {slice_content.count(chr(10))} linhas ({kb:.1f} KB)")

    indice_content = build_indice_geral(tables, meta)
    write_lf(root / "_INDICE_GERAL.md", indice_content)

    write_lf(meta_path, json.dumps(meta, indent=2, ensure_ascii=False) + "\n")

    size_mb = meta["llms_full_bytes"] / (1024 * 1024)
    print(f"Tabelas consolidadas: {meta['tables_count']}")
    print(f"Colunas documentadas: {meta['columns_count']}")
    print(f"llms-full.txt: {meta['llms_full_lines']} linhas ({size_mb:.2f} MB)")
    print("_INDICE_GERAL.md e schema_metadata.json atualizados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
