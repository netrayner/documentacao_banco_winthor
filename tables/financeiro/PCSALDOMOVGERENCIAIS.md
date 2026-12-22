# 📊 Tabela: PCSALDOMOVGERENCIAIS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | VARCHAR2(20) | Indica qual o tipo de movimentação esta inserida na linha. | OPERACIONAL | — |
| DTMOV | DATE | Indica a data da movimentação do estoque | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica a filial informada na analise das movimentações | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto informado na analise das movimentações | OPERACIONAL | — |
| SALDO | NUMBER(20,6) | Indica a quantidade movimentada na data analisada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
