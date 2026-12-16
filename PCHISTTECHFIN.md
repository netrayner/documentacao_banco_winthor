# 📊 Tabela: PCHISTTECHFIN

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Codigo da Filial | OPERACIONAL | — |
| DATAINTEGRACAO | TIMESTAMP(6) | Data da Integracao | OPERACIONAL | — |
| URI | VARCHAR2(100) | URI da Integracao | OPERACIONAL | — |
| ARQUIVO | CLOB | Arquivo JSON | OPERACIONAL | — |
| OPERACAO | VARCHAR2(2) | 2 - Receber Status Pre Autorizacao Pedido, 4 - Receber Status Autorizacao Faturamento NF, 8 - Receber Status Cancelamento Nota Fiscal, 99 - Pos Venda, 10 - Devolucao de Nota Fiscal, 11 - Prorrogacao, 12 - Bonificacao, 14 - Liberar NCC, 20 - Conciliacao | OPERACIONAL | — |
| DESCRICAOOPERACAO | VARCHAR2(100) | Descrição da operação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
