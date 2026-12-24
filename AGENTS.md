# Instruções para Agentes de IA (`AGENTS.md`)

Este repositório é a documentação técnica do banco Oracle do **TOTVS WinThor** (`9.0.17.000`).

## Por onde começar
1. Leia [`WINTHOR_PLAYBOOK.md`](WINTHOR_PLAYBOOK.md) (fluxos, joins canônicos, armadilhas SQL e tabelas gigantes).
2. Ative/siga as skills em [`skills/winthor-sql/SKILL.md`](skills/winthor-sql/SKILL.md) e [`skills/winthor-fiscal-reforma/SKILL.md`](skills/winthor-fiscal-reforma/SKILL.md).
3. Prefira o servidor MCP `winthor-docs` (`scripts/mcp_server.py`) antes de abrir arquivos grandes:
   - `get_table_profile`, `get_table`, `search_columns`, `search_tables`, `get_related`, `search_objects`.
4. Consulte as **15 rotinas oficiais** em `queries/` antes de escrever queries de faturamento, estoque, financeiro ou fiscal.

## Regras de segurança e manutenção
- **Nunca** commitar logs brutos, prints ou CSVs com dados reais (`scripts/extracts/*.csv` está no `.gitignore`).
- **Nunca** incluir filtros `PCLIB` em queries-modelo de BI/ETL fora do ERP sem pedido explícito.
- Após alterações estruturais em tabelas/índices, rode `python3 scripts/build_dictionary.py --check`.
