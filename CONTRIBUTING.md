# Como contribuir

Obrigado por querer melhorar este dicionário do WinThor! Contribuições de qualquer tamanho são bem-vindas — de uma descrição de coluna corrigida a uma tabela nova.

## O que precisa de ajuda

- **Descrições de colunas**: a maior parte do trabalho pendente é substituir `Sem descrição` por descrições reais, conferidas no WinThor ou na documentação da rotina. Priorize as tabelas mais usadas: `PCPEDC`, `PCPEDI`, `PCPRODUT`, `PCEST`, `PCCLIENT`, `PCPREST`, `PCNFSAID`.
- **Tabelas faltantes**: se uma tabela do seu WinThor não está no repositório, gere o arquivo dela seguindo o padrão Markdown dos demais.
- **Correções**: tipo de dado errado, PK/FK errada, link quebrado no `README.md` ou no `llms.txt`.

## Como contribuir

1. Faça um fork do repositório.
2. Crie uma branch com um nome claro, ex.: `docs/pcpedc-descricoes` ou `fix/link-pcpedido`.
3. Faça **uma mudança por commit**, com mensagem no padrão usado no histórico, ex.: `docs(PCPEDC): descrever colunas de totais do pedido`.
4. Não inclua dados de negócio, senhas, credenciais, CNPJ/CPF reais nem dumps de dados — só estrutura do schema.
5. Abra um Pull Request descrevendo o que mudou e como você conferiu (rotina do WinThor, tela, ou documentação TOTVS).

## Padrão dos arquivos de tabela

- Um arquivo por tabela, nome igual ao da tabela: `PCPEDC.md`, `PCPRODUT.md`.
- Cabeçalho `# 📊 Tabela: <NOME>`, subtítulo `### Estrutura de Colunas e Restrições` e tabela Markdown com 5 colunas:

```markdown
| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
```

- Não altere a ordem das colunas sem motivo: ela segue a ordem do dicionário de dados.
- Escape pipes literais nas descrições como `\|`.
- Após editar ou importar arquivos de tabela, rode a normalização, regenere o consolidado e valide a integridade antes de commitar:

```bash
python3 scripts/normalize_dictionary.py --dry-run   # verifica normalização/conversão
python3 scripts/normalize_dictionary.py             # aplica normalização
python3 scripts/build_dictionary.py                 # regenera llms-full.txt, _INDICE_GERAL.md e schema_metadata.json
python3 scripts/build_dictionary.py --check         # valida integridade (0 erros)
```

Se a atualização vier de uma nova extração do banco Oracle, informe também os metadados da extração:

```bash
python3 scripts/build_dictionary.py \
  --winthor-version "<VERSAO_WINTHOR>" \
  --extracted-at "<YYYY-MM-DD>" \
  --extraction-routine "<ROTINA_OU_QUERY>"
```

## Código de conduta

Seja respeitoso e objetivo. Divergência sobre o significado de uma coluna se resolve com evidência: tela/rotina do WinThor ou documentação oficial.

---

## Contribuindo com novas rotinas (Statement Tracer)

1. Capture o SQL/comportamento da rotina usando o Statement Tracer do WinThor (salve temporariamente em `scripts/extracts/`).
2. **Anonimize e parametrize 100%:** troque datas, códigos de filial, CNPJ, clientes e valores reais por `:DTINI`, `:DTFIM`, `:CODFILIAL`, etc.
3. **Remova filtros `PCLIB`** das queries-modelo para que rodem fora do ERP sem depender de usuário logado.
4. Salve em `queries/rotina_<CODIGO>/<descricao>.md`, adicione referência em `WINTHOR_PLAYBOOK.md` e apague o log/print bruto.
5. Valide com `python3 scripts/build_dictionary.py --check` antes do PR.
