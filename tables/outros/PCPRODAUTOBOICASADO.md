# 📊 Tabela: PCPRODAUTOBOICASADO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENTORIG | NUMBER(10,0) | Numtransent da nota de entrada | OPERACIONAL | — |
| CODCONTORIG | NUMBER(10,0) | Cód. Contábil da nota de entrada | OPERACIONAL | — |
| NUMTRANSENTDEST | NUMBER(10,0) | Numtransent da nota de produção | OPERACIONAL | — |
| CODCONTDEST | NUMBER(10,0) | Cód. Contábil da nota de produção | OPERACIONAL | — |
| DATA | DATE | Data da produção | OPERACIONAL | — |
| NUMTRANSVENDAORIG | NUMBER(10,0) | número da transação de venda que gerou a movimentação de estoque | OPERACIONAL | — |
| NUMTRANSVENDADEST | NUMBER(10,0) | número da transação de venda para onde foi destinado o estoque | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
