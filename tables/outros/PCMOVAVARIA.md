# 📊 Tabela: PCMOVAVARIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(9,0) | Descricao coluna CODCLI | OPERACIONAL | — |
| QT | NUMBER(20,6) | Descricao coluna QT | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMTRANSCPAGAR | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| DTMOVLOG | DATE | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| CODROTINALANC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODDEVOL | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Indica o código da rotina que incluiu o registro. | OPERACIONAL | — |
| NUMTRANSWMS | NUMBER(10,0) | Numero de transação gerada no WMS. | OPERACIONAL | — |
| DTEXPORTACAOWMS | DATE | Data da exportação do WMS | OPERACIONAL | — |
| DTIMPORTACAOWMS | DATE | Data de importação do WMS | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código do Depósito | OPERACIONAL | — |
| IDENTIFICADOR | NUMBER(10,0) | Número da transação de entrada, saída ou bônus usado para movimentar o estoque bloqueado. | OPERACIONAL | — |
| DTESTORNO | DATE | Data do estorno da operação de bloqueio do estoque na tabela PCEST. | OPERACIONAL | — |
| CODFUNCESTORNO | NUMBER(8,0) | Código do funcionário que estornou o bloqueio. | OPERACIONAL | — |
| ROTINAESTORNO | VARCHAR2(48) | Código da rotina que fez o estorno do lançamento. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
