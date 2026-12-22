# 📊 Tabela: PCCOMISSAOTERCEIROS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Indica o código do registro de comissão de terceiros. | CHAVE PRIMÁRIA (PK) | — |
| DTCADASTRO | DATE | Indica a data de cadastro. | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Indica o funcionário que cadastrou. | OPERACIONAL | — |
| DTULTALTER | DATE | Indica a data da última alteração. | OPERACIONAL | — |
| CODFUNCALTER | NUMBER(8,0) | Indica o funcionário que fez última alteração. | OPERACIONAL | — |
| TIPO | VARCHAR2(4) | Indica o tipo de comissão. | OPERACIONAL | — |
| TIPOTERCEIRO | VARCHAR2(1) | Indica o tipo de terceiro. | OPERACIONAL | — |
| PRIORIDADE | NUMBER(2,0) | Indica a prioridade. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |
| DTINICIO | DATE | Indica a data de início de vigência. | OPERACIONAL | — |
| DTFIM | DATE | Indica a data final de vigência. | OPERACIONAL | — |
| CODTERCEIRO | NUMBER(8,0) | Indica o código de terceiro. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Indica o código de cliente. | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Indica o código de departamento. | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Indica o código de seção. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto. | OPERACIONAL | — |
| PERCOM | NUMBER(8,4) | Indica o percentual da comissão. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
