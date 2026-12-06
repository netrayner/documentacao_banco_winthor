# 📊 Tabela: PCFIGURATRIBDESONICMS

### Estrutura de Colunas e Restrições

               Tabela                         Coluna Tipo/Tamanho                                                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFIGURATRIBDESONICMS                         CODIGO  NUMBER(8,0)                                                                               Código    CHAVE PRIMÁRIA (PK)                        —
PCFIGURATRIBDESONICMS                      DESCRICAO VARCHAR2(50)                                                                            Descrição            OPERACIONAL                        —
PCFIGURATRIBDESONICMS                            CST  NUMBER(3,0)                                                                                  Cst            OPERACIONAL                        —
PCFIGURATRIBDESONICMS              MOTIVODESONERACAO  NUMBER(3,0)                                                                Motivo da desoneração            OPERACIONAL                        —
PCFIGURATRIBDESONICMS                      CODFILIAL  VARCHAR2(2)                                                                        Código Filial            OPERACIONAL                        —
PCFIGURATRIBDESONICMS                    TIPOCLIENTE  VARCHAR2(5)                                                                                  Sem descrição            OPERACIONAL                        —
PCFIGURATRIBDESONICMS          CODFILIALFIGURAORIGEM  NUMBER(8,0)                                                                                  Sem descrição            OPERACIONAL                        —
PCFIGURATRIBDESONICMS                CODFIGURAORIGEM  VARCHAR2(2)                                                                                  Sem descrição            OPERACIONAL                        —
PCFIGURATRIBDESONICMS DESCONSIDERAR_SUFRAMA_DESCICMS  VARCHAR2(1) Desconsidera o valor suframa ou desconto de icms da base de cálculo para desoneração            OPERACIONAL                        —
PCFIGURATRIBDESONICMS     INCLUIRICMSBASEDESONERACAO  VARCHAR2(1)                            Incluir percentual de icms normal na base da desoneração.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*