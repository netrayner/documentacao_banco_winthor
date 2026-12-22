# 📊 Tabela: PCWMSNUMSERIE

> **Descrição (Oracle):** Tabela de controle de número de série de expedição de produto.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOS | NUMBER(20,0) | Indica o número da ordem de serviço. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto da ordem de serviço. | OPERACIONAL | — |
| DATA | DATE | Indica a data do lançamento do registro. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica a filial da ordem de serviço. | OPERACIONAL | — |
| NUMEROSERIE | VARCHAR2(50) | Indica o número de série do produto da ordem de serviço. | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Indica a data da exportação do registro pela rotina 1742. | OPERACIONAL | — |
| SEMAFORO | NUMBER(1,0) | Indica o controle de exportação. | OPERACIONAL | — |
| QT | NUMBER(20,8) | Campo referente a quantidade para serie | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
