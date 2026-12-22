# 📊 Tabela: PCTRANSACAOANTECIPA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANS | NUMBER(10,0) | Número de transação original do título a receber que esta sendo processado | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial que esta sendo processada | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de saída do título que esta sendo processado | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Número da prestação do título a receber que esta sendo processado | OPERACIONAL | — |
| OPERACAO | VARCHAR2(2) | Código de operação da API do antecipa realizada | OPERACIONAL | — |
| TIPOMOVIMENTACAO | VARCHAR2(30) | Tipo da movimentação: Taxa, Valor total , Estorno taxa antecipação | OPERACIONAL | — |
| TIPOLANCAMENTO | VARCHAR2(30) | Tipo da transação: Principal, Contrapartida | OPERACIONAL | — |
| TIPOCONCILIACAO | VARCHAR2(30) | Tipo da conciliação realizada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
