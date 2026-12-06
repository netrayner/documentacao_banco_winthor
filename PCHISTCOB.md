# 📊 Tabela: PCHISTCOB

### Estrutura de Colunas e Restrições

   Tabela             Coluna   Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHISTCOB               DATA           DATE                              Sem descrição            OPERACIONAL                        —
PCHISTCOB            CODFUNC    NUMBER(8,0)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB             CODCLI    NUMBER(6,0)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB             TELCOB   VARCHAR2(13)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB            CONTATO   VARCHAR2(40)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB               OBS1  VARCHAR2(200)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB               OBS2  VARCHAR2(200)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB               OBS3  VARCHAR2(200)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB               OBS4  VARCHAR2(200)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB      DTPROXCONTATO           DATE                              Sem descrição            OPERACIONAL                        —
PCHISTCOB        TIPOCONTATO    VARCHAR2(1)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB          CODFORNEC    NUMBER(6,0)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB    HORAPROXCONTATO    NUMBER(2,0)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB  MINUTOPROXCONTATO    NUMBER(2,0)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB               OBS5 VARCHAR2(2000)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB       RESULTADOCOB    VARCHAR2(1)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB AGENDARNOVOCONTATO    VARCHAR2(1)                              Sem descrição            OPERACIONAL                        —
PCHISTCOB TIPOACOMPANHAMENTO    VARCHAR2(1) Indica o tipo de acompanhamento.            OPERACIONAL                        —
PCHISTCOB       CODSTATUSCOB    NUMBER(4,0)   Indica a situação da cobrança.            OPERACIONAL                        —
PCHISTCOB           NUMVERBA    NUMBER(6,0)        Indica o número da verba.            OPERACIONAL                        —
PCHISTCOB          NUMREGCOB   NUMBER(10,0)  Número do registro de cobrança.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*