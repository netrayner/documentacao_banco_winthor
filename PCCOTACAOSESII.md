# 📊 Tabela: PCCOTACAOSESII

> **Descrição (Oracle):** Tabela de itens da cotação para integração SESI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCOTACAO | NUMBER(10,0) | Código da cotação. | CHAVE PRIMÁRIA (PK) | [PCCOTACAOSESI](PCCOTACAOSESI.md) |
| CODBARRA | NUMBER(14,0) | Código de barras do item. | OPERACIONAL | — |
| QTDE | NUMBER(10,3) | Qtde item na cotação. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Codigo do produto. | CHAVE PRIMÁRIA (PK) | — |
| VLREFERENCIA | NUMBER(10,2) | Valor de referência do item. | OPERACIONAL | — |
| VLCOTACAO | NUMBER(10,2) | Valor de cotação do item. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
