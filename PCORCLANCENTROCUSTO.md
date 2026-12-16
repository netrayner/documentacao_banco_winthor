# 📊 Tabela: PCORCLANCENTROCUSTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ANO | NUMBER(4,0) | Ano do orçamento do centro de custo. | CHAVE PRIMÁRIA (PK) | — |
| MES | NUMBER(2,0) | Mês do orçamento do centro de custo. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial do orçamento do centro de custo. | CHAVE PRIMÁRIA (PK) | — |
| CODCONTA | NUMBER(10,0) | Código da conta do orçamento do centro de custo. | CHAVE PRIMÁRIA (PK) | — |
| CODIGOCENTROCUSTO | VARCHAR2(40) | Código do centro de custo do orçamento. | CHAVE PRIMÁRIA (PK) | — |
| VALOR | NUMBER(14,2) | Valor do orçamento do centro de custo. | CHAVE PRIMÁRIA (PK) | — |
| PERCRATEIO | NUMBER(18,6) | Percentual do rateio do orçamento do centro de custo. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
