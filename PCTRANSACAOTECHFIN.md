# 📊 Tabela: PCTRANSACAOTECHFIN

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANS | NUMBER(10,0) | Número de transação original do título a receber que esta sendo processado | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial que esta sendo processada | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de saída do título que esta sendo processado | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Número da prestação do título a receber que esta sendo processado | OPERACIONAL | — |
| PRODUTO | VARCHAR2(30) | Produto da integração da TECHFIN | OPERACIONAL | — |
| TIPOMOVIMENTACAO | VARCHAR2(30) | Tipo da movimentação que esta sendo processado | OPERACIONAL | — |
| TIPOLANCAMENTO | VARCHAR2(30) | Tipo da transação que esta sendo processado | OPERACIONAL | — |
| TIPOCONCILIACAO | VARCHAR2(30) | Tipo da conciliação que esta sendo processado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
