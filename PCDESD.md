# 📊 Tabela: PCDESD

### Estrutura de Colunas e Restrições

Tabela            Coluna Tipo/Tamanho                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDESD NUMTRANSVENDADEST NUMBER(10,0)                                                     Sem descrição            OPERACIONAL                        —
PCDESD         PRESTDEST  VARCHAR2(2)                                                     Sem descrição            OPERACIONAL                        —
PCDESD        CODCLIDEST  NUMBER(6,0)                                                     Sem descrição            OPERACIONAL                        —
PCDESD NUMTRANSVENDAORIG NUMBER(10,0)                                                     Sem descrição            OPERACIONAL                        —
PCDESD         PRESTORIG  VARCHAR2(2)                                                     Sem descrição            OPERACIONAL                        —
PCDESD        CODCLIORIG  NUMBER(6,0)                                                     Sem descrição            OPERACIONAL                        —
PCDESD            DTLANC         DATE                                                     Sem descrição            OPERACIONAL                        —
PCDESD      CODFUNCCXMOT  NUMBER(8,0)                                                     Sem descrição            OPERACIONAL                        —
PCDESD         CODROTINA  NUMBER(6,0)    Código da rotina onde o desdobramento foi efetuado.             OPERACIONAL                        —
PCDESD        CODCOBORIG  VARCHAR2(4)                             Código da cobrança original            OPERACIONAL                        —
PCDESD        CODCOBDEST  VARCHAR2(4)                              Código da cobrança destino            OPERACIONAL                        —
PCDESD  NUMTRANSVENDAPAI NUMBER(10,0) Num Trans Venda PAI (Mantem em todos os desdobramentos)            OPERACIONAL                        —
PCDESD          PRESTPAI  VARCHAR2(2)          Prest  Pai (Mantem em todos os desdobramentos)            OPERACIONAL                        —
PCDESD         CODCOBPAI  VARCHAR2(4)         Cod Cob Pai (Mantem em todos os desdobramentos)            OPERACIONAL                        —
PCDESD       DESDINICIAL NUMBER(10,0)                Desdobramento inicial(primeira desdobra)            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*