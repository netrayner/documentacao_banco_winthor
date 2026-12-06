# 📊 Tabela: PCLOGLC

### Estrutura de Colunas e Restrições

 Tabela                     Coluna   Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGLC                     CODCLI    NUMBER(6,0)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                       DATA           DATE                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                   CODEMITE    NUMBER(8,0)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                   PROGRAMA   VARCHAR2(10)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                   BLOQUEIO    VARCHAR2(1)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                BLOQUEIOANT    VARCHAR2(1)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                    LIMCRED   NUMBER(12,2)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                 LIMCREDANT   NUMBER(12,2)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                DTREGLIMANT           DATE                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC              DTVENCLIMCRED           DATE                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC               DTVENCLIMANT           DATE                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                        OBS   VARCHAR2(40)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                     OBSANT   VARCHAR2(40)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                      PRAZO    NUMBER(4,0)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                   PRAZOANT    NUMBER(4,0)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                     CODCOB    VARCHAR2(4)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                  CODCOBANT    VARCHAR2(4)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                       OBS1   VARCHAR2(60)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                       OBS2   VARCHAR2(60)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                       OBS3   VARCHAR2(60)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                       OBS4   VARCHAR2(60)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                   CODPLPAG    NUMBER(4,0)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                CODPLPAGANT    NUMBER(4,0)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC                 LIMCREDCPF   NUMBER(14,2)      Indica o limite de crédito por CNPJ/CPF atual.            OPERACIONAL                        —
PCLOGLC              LIMCREDCPFANT   NUMBER(14,2)   Indica o limite de crédito por CNPJ/CPF anterior.            OPERACIONAL                        —
PCLOGLC             BLOQDEFINITIVO    VARCHAR2(1)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC          BLOQDEFINITIVOANT    VARCHAR2(1)                                                 Sem descrição            OPERACIONAL                        —
PCLOGLC    UTILIZAPLPAGMEDICAMENTO    VARCHAR2(1)          Utiliza plano de pagamento  do medicamento            OPERACIONAL                        —
PCLOGLC UTILIZAPLPAGMEDICAMENTOANT    VARCHAR2(1) Utiliza plano de pagamento  do medicamento anterior            OPERACIONAL                        —
PCLOGLC              CODPLPAGETICO    NUMBER(4,0)                  Código do plano de pagamento ético            OPERACIONAL                        —
PCLOGLC           CODPLPAGETICOANT    NUMBER(4,0)         Código do plano de pagamento ético anterior            OPERACIONAL                        —
PCLOGLC           CODPLPAGGENERICO    NUMBER(4,0)               Código do plano de pagamento genérico            OPERACIONAL                        —
PCLOGLC        CODPLPAGGENERICOANT    NUMBER(4,0)      Código do plano de pagamento genérico anterior            OPERACIONAL                        —
PCLOGLC                  DTULTCOMP           DATE                               Data da Última Compra            OPERACIONAL                        —
PCLOGLC               DTULTCOMPANT           DATE                      Data Anterior da Última Compra            OPERACIONAL                        —
PCLOGLC                     OBSALT VARCHAR2(1000)                            Observações da Alteração            OPERACIONAL                        —
PCLOGLC              NUMTRANSVENDA   NUMBER(10,0)                        Número da transação de venda            OPERACIONAL                        —
PCLOGLC                     DUPLIC   NUMBER(10,0)                                           Duplicata            OPERACIONAL                        —
PCLOGLC                      PREST    VARCHAR2(2)                                           Prestação            OPERACIONAL                        —
PCLOGLC          NUMTRANSVENDAORIG   NUMBER(10,0)               Número da transação de venda original            OPERACIONAL                        —
PCLOGLC                  PRESTORIG    VARCHAR2(2)                                  Prestação original            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*