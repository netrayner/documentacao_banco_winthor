# 📊 Tabela: PCSALDTRANSITO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Codigo da filial | OPERACIONAL | — |
| QTDTRANSITO | NUMBER(18,4) | Saldo consolidado em transito | OPERACIONAL | — |
| CODPROD | NUMBER(10,0) | Codigo do produto | OPERACIONAL | — |
| DTULTALTER | DATE | Data da ultima alteracao | OPERACIONAL | — |
| CODCLI | NUMBER(9,0) | Codigo do cliente | OPERACIONAL | — |
| MOTIVO | VARCHAR2(100) | Motivo da alteração de saldo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
