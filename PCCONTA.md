# 📊 Tabela: PCCONTA

### Estrutura de Colunas e Restrições

 Tabela                     Coluna   Tipo/Tamanho                                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONTA                   CODCONTA   NUMBER(10,0)                                                                             Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCONTA                      CONTA   VARCHAR2(40)                                                                             Sem descrição            OPERACIONAL                        —
PCCONTA                 GRUPOCONTA    NUMBER(4,0)                                                                             Sem descrição            OPERACIONAL                        —
PCCONTA             CODCONTAMASTER   NUMBER(10,0)                                                                             Sem descrição            OPERACIONAL                        —
PCCONTA                       TIPO    VARCHAR2(1)                                                                             Sem descrição            OPERACIONAL                        —
PCCONTA               INVESTIMENTO    VARCHAR2(1)                                                                             Sem descrição            OPERACIONAL                        —
PCCONTA                    BONIFIC    VARCHAR2(1)                                                                             Sem descrição            OPERACIONAL                        —
PCCONTA                  VLORCAMES   NUMBER(14,2)                                                                             Sem descrição            OPERACIONAL                        —
PCCONTA               FIXAVARIAVEL    VARCHAR2(1)                                                                             Sem descrição            OPERACIONAL                        —
PCCONTA         GERAPROVLANCCONTAB    VARCHAR2(1)                                                                             Sem descrição            OPERACIONAL                        —
PCCONTA      CODCONTACONTRAPARTIDA   NUMBER(10,0)                                                                             Sem descrição            OPERACIONAL                        —
PCCONTA       USARATEIOCENTROCUSTO    VARCHAR2(1)                                                 Usa rateio por Centro de Custo?            OPERACIONAL                        —
PCCONTA       CODCENTROCUSTOPADRAO   NUMBER(10,0)                                                Código do Centro de Custo Padrão            OPERACIONAL                        —
PCCONTA                      VERBA    VARCHAR2(1)                                                        Conta contábil de verba.            OPERACIONAL                        —
PCCONTA              CONTACONTABIL   VARCHAR2(12)                                                                             Sem descrição            OPERACIONAL                        —
PCCONTA          CODEVENTOINTFOLHA VARCHAR2(1000)                                                          Cód. Evento folha - RM            OPERACIONAL                        —
PCCONTA           CODSECAOINTFOLHA   VARCHAR2(50)                                                Código da seção integração folha            OPERACIONAL                        —
PCCONTA      RESTRINGIRNOBALANCETE    VARCHAR2(1) Campo que define a restricao de apresentacao da conta no balancete (rotina 124)            OPERACIONAL                        —
PCCONTA UTILIZACENTROCUSTORESTRITO    VARCHAR2(2)                          Indica se a conta utiliza restrição de centro de custo            OPERACIONAL                        —
PCCONTA          PRESTACAODECONTAS    VARCHAR2(1)                                                 É conta de prestação de contas?            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*