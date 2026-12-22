# 📊 Tabela: PCVINCULARCSTPISCOFINS

> **Descrição (Oracle):** Informar os CST e as alíquotas de PIS e de COFINS das aquisições de frete, correspondente a cada situação tributaria de PIS/COFINS das operações de venda

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Codigo da Filial | CHAVE PRIMÁRIA (PK) | — |
| CSTVENDA | NUMBER(3,0) | CST de venda | CHAVE PRIMÁRIA (PK) | — |
| CSTTRANSPORTE | NUMBER(3,0) | CST de transporte | CHAVE PRIMÁRIA (PK) | — |
| PERCPIS | NUMBER(10,2) | Percentual de Pis | OPERACIONAL | — |
| PERCCOFINS | NUMBER(10,2) | Percentual de cofins | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
