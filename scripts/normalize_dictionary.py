#!/usr/bin/env python3
"""Normaliza os arquivos de tabela do dicionário WinThor.

O que faz, em cada arquivo PC*.md (e no dicionário consolidado):
  1. Remove BOM inicial, se houver.
  2. Converte quebras de linha CRLF -> LF.
  3. Troca o marcador literal "NaN" (descrição ausente, resíduo da
     exportação em pandas) por "Sem descrição" quando ele está no
     lugar da descrição da coluna, e por "—" quando ele é o último
     token da linha (coluna "Tabela Relacionada", ou seja, sem FK),
     apenas em linhas de dados (linhas que começam com o nome de
     uma tabela PC*).

Uso:
    python3 scripts/normalize_dictionary.py --dry-run   # só relata
    python3 scripts/normalize_dictionary.py             # aplica

Por padrão roda na raiz do repositório (onde está este script, em
scripts/). Não toca em README.md, llms.txt, ai.txt nem _INDICE_GERAL.md.
Faça backup / commit antes de rodar: são ~2.500 arquivos alterados.
"""

import argparse
import re
import sys
from pathlib import Path

# Linha de dados de tabela: começa com o nome da tabela (PC...) e tem
# pelo menos nome da coluna e tipo. Ex.: "PCPEDC   NUMPED  NUMBER(8,0) ..."
DATA_LINE = re.compile(r"^\s*PC[A-Z0-9_]+[ \t]+")  # algumas tabelas têm espaço à esquerda
NAN_TOKEN = re.compile(r"\bNaN\b")


def normalize_text(text: str) -> tuple[str, int]:
    """Retorna (texto normalizado, nº de NaN trocados)."""
    if text.startswith("\ufeff"):
        text = text[1:]
    # Arquivos originais usam "\r\r\n" como quebra de linha (e alguns
    # "\r\n"). Normalizar do mais longo para o mais curto, senão cada
    # quebra vira duas linhas em branco.
    text = text.replace("\r\r\n", "\n").replace("\r\n", "\n").replace("\r", "\n")
    count = 0
    out_lines = []
    for line in text.split("\n"):
        if DATA_LINE.match(line) and "NaN" in line:
            # Cada ocorrência de NaN: se é o último token da linha, é a
            # coluna "Tabela Relacionada" (sem FK) -> "—". Qualquer outro
            # NaN está no lugar da descrição -> "Sem descrição".
            def _replace(m: re.Match) -> str:
                nonlocal count
                count += 1
                rest = line[m.end():]
                return "—" if rest.strip() == "" else "Sem descrição"

            out_lines.append(NAN_TOKEN.sub(_replace, line))
        else:
            out_lines.append(line)
    return "\n".join(out_lines), count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true",
                        help="apenas relata o que mudaria, sem escrever")
    parser.add_argument("--root", default=None,
                        help="raiz do repositório (padrão: pai de scripts/)")
    args = parser.parse_args()

    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    targets = sorted(root.glob("PC*.md"))
    targets += [root / "DICIONARIO_WINTHOR_COMPLETO.md",
                root / "llms-full.txt"]
    targets = [p for p in targets if p.is_file()]

    changed_files = 0
    total_nan = 0
    for path in targets:
        original = path.read_bytes()
        try:
            text = original.decode("utf-8")
        except UnicodeDecodeError:
            print(f"IGNORADO (não é UTF-8): {path.name}", file=sys.stderr)
            continue
        new_text, n = normalize_text(text)
        total_nan += n
        if new_text != text:
            changed_files += 1
            if not args.dry_run:
                path.write_text(new_text, encoding="utf-8", newline="\n")
            print(f"{'[dry-run] ' if args.dry_run else ''}{path.name}: "
                  f"{n} NaN trocados")

    print(f"\nArquivos analisados: {len(targets)}")
    print(f"Arquivos alterados: {changed_files}")
    print(f"Marcadores NaN trocados: {total_nan}")
    if args.dry_run:
        print("Dry-run: nada foi escrito.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
