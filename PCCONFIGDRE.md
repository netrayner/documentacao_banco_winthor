# 📊 Tabela: PCCONFIGDRE

### Estrutura de Colunas e Restrições

     Tabela           Coluna   Tipo/Tamanho                                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFIGDRE        CODCONFIG    NUMBER(5,0)                                                                   Sem descrição            OPERACIONAL                        —
PCCONFIGDRE            ORDEM    NUMBER(3,0)                                                                   Sem descrição            OPERACIONAL                        —
PCCONFIGDRE    DESC_OPERACAO   VARCHAR2(60)                                                                   Sem descrição            OPERACIONAL                        —
PCCONFIGDRE            REGRA  VARCHAR2(100)                                                                   Sem descrição            OPERACIONAL                        —
PCCONFIGDRE     CODCONFIGPAI    NUMBER(5,0)                                                                   Sem descrição            OPERACIONAL                        —
PCCONFIGDRE    TIPORESULTADO    VARCHAR2(1)                                                                   Sem descrição            OPERACIONAL                        —
PCCONFIGDRE      VALORMANUAL   NUMBER(12,2)                                                                   Sem descrição            OPERACIONAL                        —
PCCONFIGDRE   DESC_RESULTADO VARCHAR2(4000)                                                                   Sem descrição            OPERACIONAL                        —
PCCONFIGDRE CODCONTAREDUZIDO   VARCHAR2(12)                                              Código da conta reduzido            OPERACIONAL                        —
PCCONFIGDRE       CODDEMONST    NUMBER(6,0) . Faz relacionamento com o demonstrativo a qual as regras pertencem.             OPERACIONAL                        —
PCCONFIGDRE     BASEVERTICAL    VARCHAR2(1)                                 Indica o grupo para análise vertical.            OPERACIONAL                        —
PCCONFIGDRE    CODPLANOCONTA    NUMBER(5,0)                                   Indica o código do plano de contas.            OPERACIONAL                        —
PCCONFIGDRE     NATUREZALANC    VARCHAR2(1)                                    Considera ST NF no Custo Contábil.            OPERACIONAL                        —
PCCONFIGDRE         SALDODFC    NUMBER(1,0)                                  Considera ST Guia no Custo Contábil.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*