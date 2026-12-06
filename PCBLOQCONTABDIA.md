# 📊 Tabela: PCBLOQCONTABDIA

### Estrutura de Colunas e Restrições

         Tabela                 Coluna Tipo/Tamanho                                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBLOQCONTABDIA              CODFILIAL  VARCHAR2(2)                                                        Código da filial            OPERACIONAL                        —
PCBLOQCONTABDIA                    ANO  NUMBER(4,0)                                                         Ano do bloqueio            OPERACIONAL                        —
PCBLOQCONTABDIA                    MES  NUMBER(2,0)                                                         Mês do bloqueio            OPERACIONAL                        —
PCBLOQCONTABDIA                    DIA  NUMBER(2,0)                                                         Dia do bloqueio            OPERACIONAL                        —
PCBLOQCONTABDIA              BLOQUEADO  VARCHAR2(1)                                                Indica se está bloqueado            OPERACIONAL                        —
PCBLOQCONTABDIA       CODCONFEXERCICIO  NUMBER(8,0)                                                    Código do exercício.            OPERACIONAL                        —
PCBLOQCONTABDIA         ROTINABLOQUEIO  NUMBER(4,0)                                                  Código rotina bloqueio            OPERACIONAL                        —
PCBLOQCONTABDIA     BLOQUEADO_CONTADOR  VARCHAR2(1) Coluna referente ao bloqueio realizado pelo processo de Perfil Contador            OPERACIONAL                        —
PCBLOQCONTABDIA BLOQUEIOPERFILCONTADOR  VARCHAR2(1)     Indica se o dia está bloqueio para o perfil de contador da empresa.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*