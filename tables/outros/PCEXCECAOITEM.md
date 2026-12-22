# 📊 Tabela: PCEXCECAOITEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código sequencial identificador do registro | CHAVE PRIMÁRIA (PK) | — |
| CODEXCECAO | NUMBER(10,0) | Código de identificação do cabeçalho da exceção | CHAVE ESTRANGEIRA (FK) | [PCEXCECAODOCFISCAL](../fiscal/PCEXCECAODOCFISCAL.md) |
| CODTIPOEXCECAO | NUMBER(10,0) | Código do item da exceção | CHAVE ESTRANGEIRA (FK) | [PCEXCECAOTIPO](PCEXCECAOTIPO.md) |
| VALOR | VARCHAR2(120) | Valor do item da exceção | OPERACIONAL | — |
| PRIORIDADE | NUMBER(3,0) | Prioridade na ordem de exceção | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(250) | Descrição do item da exceção | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
