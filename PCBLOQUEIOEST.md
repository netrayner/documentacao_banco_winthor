# 📊 Tabela: PCBLOQUEIOEST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |
| CODENDERECO | NUMBER(8,0) | Indica o código de endereço. | OPERACIONAL | — |
| CODPROD | NUMBER(8,0) | Indica´o código do produto. | OPERACIONAL | — |
| QT | NUMBER(8,0) | Indica a quantidade. | OPERACIONAL | — |
| CODMOTIVO | NUMBER(8,0) | Indica o código do motivo. | OPERACIONAL | — |
| DTLANC | DATE | Indica a data de lançamento. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Indica o código do funcionário lançamento. | OPERACIONAL | — |
| QTANT | NUMBER(8,0) | Indica a quantidade anterior. | OPERACIONAL | — |
| CODROTINA | NUMBER(8,0) | Indica o código da rotina. | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Indica o tipo de opeção realizada. | OPERACIONAL | — |
| FUNCRESP | VARCHAR2(50) | Indica o código fucionario responsvel pela avaria. | OPERACIONAL | — |
| CODENDERECOORIG | NUMBER(8,0) | Indica o código do endereço de onde o produto avariado foi retirado. | OPERACIONAL | — |
| DATA | DATE | Indica a data do bloqueio. | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | indica o tipo da operação (Bloq ou Desbloq). | OPERACIONAL | — |
| TIPOBLOQ | VARCHAR2(1) | Idica tipo do bloqueio (Comercial, Avaria). | OPERACIONAL | — |
| RESPONSAVEL | VARCHAR2(60) | Indica o responsável pelo Bloqueio / Desbloq. | OPERACIONAL | — |
| OBS | VARCHAR2(60) | Observação. | OPERACIONAL | — |
| SEMAFORO | NUMBER(2,0) | Indica o status do registro. | OPERACIONAL | — |
| DTPROCESSAMENTO | DATE | Indica a data do processamento. | OPERACIONAL | — |
| NUMTRANSWMS | NUMBER(10,0) | Numero de transação gerada no WMS. | OPERACIONAL | — |
| QTPECAS | NUMBER(20,8) | Numero de transação gerada no WMS. | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote lançado na avaria (PCBLOQUEIOEST.NUMLOTE) para gravar na tabela de integração (PCWMSBLOQUEIOEST) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
