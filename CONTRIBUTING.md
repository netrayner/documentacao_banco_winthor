# Como contribuir

Obrigado por querer melhorar este dicionário do WinThor! Contribuições de qualquer tamanho são bem-vindas — de uma descrição de coluna corrigida a uma tabela nova.

## O que precisa de ajuda

- **Descrições de colunas**: a maior parte do trabalho pendente é trocar os `NaN` (descrição ausente) por descrições reais, conferidas no WinThor ou na documentação da rotina. Priorize as tabelas mais usadas: `PCPEDC`, `PCPEDI`, `PCPRODUT`, `PCEST`, `PCCLIENT`, `PCPREST`, `PCNFSAID`.
- **Tabelas faltantes**: se uma tabela do seu WinThor não está no repositório, gere o arquivo dela seguindo o padrão dos demais.
- **Correções**: tipo de dado errado, PK/FK errada, link quebrado no README ou no `llms.txt`.

## Como contribuir

1. Faça um fork do repositório.
2. Crie uma branch com um nome claro, ex.: `docs/pcpedc-descricoes` ou `fix/link-pcpedcomp`.
3. Faça **uma mudança por commit**, com mensagem no padrão usado no histórico, ex.: `docs(PCPEDC): descrever colunas de totais do pedido`.
4. Não inclua dados de negócio, senhas, credenciais, CNPJ/CPF reais nem dumps de dados — só estrutura do schema.
5. Abra um Pull Request descrevendo o que mudou e como você conferiu (rotina do WinThor, tela, ou documentação TOTVS).

## Padrão dos arquivos de tabela

- Um arquivo por tabela, nome igual ao da tabela: `PCPEDC.md`, `PCPRODUT.md`.
- Cabeçalho `# 📊 Tabela: <NOME>` seguido da estrutura de colunas.
- Não altere a ordem das colunas sem motivo: ela segue a ordem do dicionário de dados.
- Rode o script de normalização antes de commitar, se mexeu em arquivos gerados:

```bash
python3 scripts/normalize_dictionary.py --dry-run   # só mostra o que mudaria
python3 scripts/normalize_dictionary.py             # aplica: NaN -> "Sem descrição" (ou "—" se for a FK)
```

## Código de conduta

Seja respeitoso e objetivo. Divergência sobre o significado de uma coluna se resolve com evidência: tela/rotina do WinThor ou documentação oficial.
