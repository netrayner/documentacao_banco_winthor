# 📊 Tabela: PCINVENTENDERECOI

### Estrutura de Colunas e Restrições

           Tabela          Coluna Tipo/Tamanho                                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINVENTENDERECOI     CODENDERECO NUMBER(10,0)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI         CODPROD  NUMBER(8,0)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI              QT NUMBER(20,8)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI         NUMLOTE VARCHAR2(15)                          Indica o lote referente ao produto contado.            OPERACIONAL                        —
PCINVENTENDERECOI          STATUS  VARCHAR2(2)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI          NUMSEQ  NUMBER(6,0)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI        CONTAGEM  NUMBER(4,0)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI           DTVAL         DATE                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI       NUMINVENT       NUMBER                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI      ATUALIZADO  VARCHAR2(1)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI         LEGENDA  NUMBER(2,0)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI       DTCONTINI         DATE                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI       DTCONTFIM         DATE                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI        INVENTOS NUMBER(10,0)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI          MATDIG  NUMBER(8,0)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI         MATCONT  NUMBER(8,0)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI         DATADIG         DATE                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI              RF  VARCHAR2(1)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI           QTUND NUMBER(20,8)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI            QTCX NUMBER(20,8)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI      DATADIGINI         DATE                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI           QTEST NUMBER(20,8)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI   DTVALIDADEEST         DATE                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI INPUTINVENTARIO  VARCHAR2(1)                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTENDERECOI         NUMVIAS  NUMBER(3,0)                               Indica o numero de listagem impressas.            OPERACIONAL                        —
PCINVENTENDERECOI   IDENTIFICADOR VARCHAR2(70)                                                        IDENTIFICADOR            OPERACIONAL                        —
PCINVENTENDERECOI         QTPECAS NUMBER(20,8)                                                             Qt peças            OPERACIONAL                        —
PCINVENTENDERECOI        QTLASTRO NUMBER(20,8) Armazena a quantidade de lastros digitadas na contagem do inventário            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*