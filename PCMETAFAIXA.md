# 📊 Tabela: PCMETAFAIXA

### Estrutura de Colunas e Restrições

     Tabela        Coluna Tipo/Tamanho                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMETAFAIXA        CODIGO  NUMBER(8,0)                                      Indica o código da meta relacionada.            OPERACIONAL                        —
PCMETAFAIXA     CODFILIAL  VARCHAR2(2)                                                Indica o código da filial.            OPERACIONAL                        —
PCMETAFAIXA      TIPOMETA  VARCHAR2(2)                                                    Indica o tipo de meta.            OPERACIONAL                        —
PCMETAFAIXA      DTINICIO         DATE              Indica a data de início do período de vigência da pontuação.            OPERACIONAL                        —
PCMETAFAIXA         DTFIM         DATE               Indica a data de final do período de vigência da pontuação.            OPERACIONAL                        —
PCMETAFAIXA        COLUNA VARCHAR2(32)           Indica o nome da coluna de meta a que se refere esta pontuação.            OPERACIONAL                        —
PCMETAFAIXA      FAIXAINI NUMBER(12,4)                    Indica o % de início desta faixa de pontuação da meta.            OPERACIONAL                        —
PCMETAFAIXA      FAIXAFIM NUMBER(12,4)                     Indica o % de final desta faixa de pontuação da meta.            OPERACIONAL                        —
PCMETAFAIXA      QTPONTOS  NUMBER(8,2) Indica a quantidade de pontos ao atingir a meta nesta faixa de pontuação.            OPERACIONAL                        —
PCMETAFAIXA    TIPOPREMIO  VARCHAR2(2)                                               Indica o tipo de premiação.            OPERACIONAL                        —
PCMETAFAIXA       CODIGO2  NUMBER(8,0)                              Indica o segundo código da meta relacionada.            OPERACIONAL                        —
PCMETAFAIXA      CODMETAC  NUMBER(8,0)                                 Indica o valor da chave da tabela PCMETAC            OPERACIONAL                        —
PCMETAFAIXA       CODUSUR  NUMBER(4,0)                                                    Indica o codigo do RCA            OPERACIONAL                        —
PCMETAFAIXA CODSUPERVISOR  NUMBER(4,0)                                             Indica o codigo do Supervisor            OPERACIONAL                        —
PCMETAFAIXA    DTMXSALTER         DATE                                                                       Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*