# 📊 Tabela: PCVOLUMEOS

### Estrutura de Colunas e Restrições

    Tabela             Coluna Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVOLUMEOS              NUMOS NUMBER(10,0)                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS            CODFUNC  NUMBER(8,0)                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS               DATA         DATE                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS    DATAAGRUPAMENTO         DATE                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS CODFUNCAGRUPAMENTO  NUMBER(8,0)                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS             NUMVOL  NUMBER(4,0)                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS          DTESTORNO         DATE                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS     CODFUNCESTORNO  NUMBER(8,0)                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS              LETRA  VARCHAR2(4)                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS        CODENDERECO NUMBER(10,0)                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS CODENDERECOESTORNO NUMBER(10,0)                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS   CODROTINAESTORNO  VARCHAR2(4)                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS          CODROTINA  NUMBER(8,0)                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS     DATAUTILIZACAO         DATE                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS          NUMPALETE  NUMBER(6,0)                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS CODFUNCMONTAPALETE  NUMBER(8,0)                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS         DATAPALETE         DATE Data do palete no agrupamento            OPERACIONAL                        —
PCVOLUMEOS          EMBARCADO      CHAR(1)              Volume embarcado            OPERACIONAL                        —
PCVOLUMEOS      VOLUMECORTADO      CHAR(1)                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS       CODFUNCCORTE  NUMBER(8,0)                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS            DTCORTE         DATE                           Sem descrição            OPERACIONAL                        —
PCVOLUMEOS                CLP  VARCHAR2(1)            Integração com CLP            OPERACIONAL                        —
PCVOLUMEOS         DTMXSALTER         DATE                           Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*