# 📊 Tabela: PCORCCONTABILCENTROCUSTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ANO | NUMBER(4,0) | Ano do orçamento | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial do orçamento | CHAVE PRIMÁRIA (PK) | — |
| CODREDUZIDO_PC | VARCHAR2(12) | Código reduzido da conta contabil | CHAVE PRIMÁRIA (PK) | — |
| CODPLANOCONTA | NUMBER(5,0) | Código da conta contabil | CHAVE PRIMÁRIA (PK) | — |
| MES | NUMBER(2,0) | Mês do rateio | CHAVE PRIMÁRIA (PK) | — |
| CODIGOCENTROCUSTO | VARCHAR2(40) | Código da conta de centro de custo | CHAVE PRIMÁRIA (PK) | — |
| PERCRATEIO | NUMBER(6,2) | Valor percentual do rateio | OPERACIONAL | — |
| VALOR | NUMBER(14,2) | Valor do rateio | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
