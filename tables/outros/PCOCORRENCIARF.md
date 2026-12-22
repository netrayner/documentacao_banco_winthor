# 📊 Tabela: PCOCORRENCIARF

> **Descrição (Oracle):** Tabela de ocorrência dos coletores de RF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data do lançamento da ocorrência pelao usuário. | OPERACIONAL | — |
| CODMOTIVO | NUMBER(4,0) | Código do motivo da ocorrência que deve estar cadastrada na PCTABDEV. | OPERACIONAL | — |
| DOCUMENTO | NUMBER(20,0) | Número do documento da ocorrência. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código do funcionário que deu origem a ocorrência. | OPERACIONAL | — |
| CODFUNCAUD | NUMBER(8,0) | Código do funcionário que irá fazer a auditoria na ocorrência. | OPERACIONAL | — |
| TIPODOC | VARCHAR2(2) | Tipo do documento da ocorrência [P] pedido, [C] carregamento, [OS] ordem serviço e [OE] ordem serviço entrada. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto em que foi lançada a ocorrência. | OPERACIONAL | — |
| ACAO | VARCHAR2(2000) | Ação que o funcionário que realizou a auditoria executou. | OPERACIONAL | — |
| DATAAUD | DATE | Data da realização da auditoria. | OPERACIONAL | — |
| RUACONF | NUMBER(6,0) | A rua que foi conferida | OPERACIONAL | — |
| ACAOAUDI | VARCHAR2(200) | Ação de auditoria do RF | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(80) | Rotina que lançou a ocorrencia | OPERACIONAL | — |
| CODSEP | NUMBER(8,0) | Separador | OPERACIONAL | — |
| TIPOOS | NUMBER(2,0) | Tipo da OS | OPERACIONAL | — |
| OPERACAO | VARCHAR2(15) | Operação  onde ocorreu  a ocorrênciia | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
