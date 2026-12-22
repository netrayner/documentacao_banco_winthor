# 📊 Tabela: PCDESPESAFORANFNOTAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDESPESA | NUMBER(8,0) | Código da despesa | CHAVE PRIMÁRIA (PK) | [PCDESPESAFORANF](PCDESPESAFORANF.md) |
| NUMNOTA | NUMBER(10,0) | Numero da nota de entrada | CHAVE PRIMÁRIA (PK) | — |
| SERIE | VARCHAR2(3) | Serie da nota de entrada | OPERACIONAL | — |
| CODFORNECNF | NUMBER(8,0) | Código do fornecedor da nota de entrada | OPERACIONAL | — |
| VLTOTALNF | NUMBER(18,6) | Valor total da nota de entrada | OPERACIONAL | — |
| PESOTOTALNF | NUMBER(18,6) | Peso total da nota de entrada | OPERACIONAL | — |
| PERCDESPESA | NUMBER(18,4) | Percentual da despesa a ser distribuida na nota | OPERACIONAL | — |
| VLDESPESA | NUMBER(18,6) | Valor da despesa a ser distribuida na nota | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
