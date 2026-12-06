# 📊 Tabela: PCAPLICVERBAI

### Estrutura de Colunas e Restrições

       Tabela                       Coluna Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAPLICVERBAI                     NUMAPLIC  NUMBER(8,0)                                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAPLICVERBAI                    CODFILIAL  VARCHAR2(2)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                     NUMVERBA  NUMBER(8,0)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                      CODPROD  NUMBER(6,0)                                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAPLICVERBAI                      DTAPLIC         DATE                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                     CODCONTA NUMBER(10,0)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                     QTESTGER NUMBER(16,3)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                  CUSTOFINANT NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                 CUSTOREALANT NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                      VLAPLIC NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                CUSTOFINATUAL NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI               CUSTOREALATUAL NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                  CUSTOREPANT NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                CUSTOREPATUAL NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI               CUSTOULTENTANT NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI             CUSTOULTENTATUAL NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                      QTVENDA NUMBER(20,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                      VLVENDA NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                VLCUSTOFINANT NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                   VLCUSTOFIN NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI               VLCUSTOREALANT NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                  VLCUSTOREAL NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI            CUSTOREALSEMSTANT NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI          CUSTOREALSEMSTATUAL NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI             DTINICIOVIGENCIA         DATE                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                DTFIMVIGENCIA         DATE                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                    PERCAPLIC NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI              VLAPLICUNITARIO NUMBER(18,6)                 Indica o valor unitário rebaixa CMV.            OPERACIONAL                        —
PCAPLICVERBAI        CUSTOPROXIMACOMPRAANT NUMBER(18,6)  Custo da próxima compra antes da aplicação de verba            OPERACIONAL                        —
PCAPLICVERBAI      CUSTOPROXIMACOMPRAATUAL NUMBER(18,6)    Custo da próxima compra após a aplicação da verba            OPERACIONAL                        —
PCAPLICVERBAI               CUSTOFORNECANT NUMBER(18,6)           Custo fornecedor após a aplicação da verba            OPERACIONAL                        —
PCAPLICVERBAI             CUSTOFORNECATUAL NUMBER(18,6)                                                  Sem descrição            OPERACIONAL                        —
PCAPLICVERBAI                    CONDVENDA  NUMBER(5,0)                                    Condição de Venda            OPERACIONAL                        —
PCAPLICVERBAI             CUSTOFINSEMSTANT NUMBER(18,6)                          Custo financeiro sem ST Ant            OPERACIONAL                        —
PCAPLICVERBAI           CUSTOFINSEMSTATUAL NUMBER(18,6)                        Custo financeiro sem ST Atual            OPERACIONAL                        —
PCAPLICVERBAI          CUSTOFORNECSEMSTANT NUMBER(18,6)                          Custo fornecedor sem ST Ant            OPERACIONAL                        —
PCAPLICVERBAI        CUSTOFORNECSEMSTATUAL NUMBER(18,6)                        Custo fornecedor sem ST Atual            OPERACIONAL                        —
PCAPLICVERBAI   CUSTOPROXIMACOMPRASEMSTANT NUMBER(18,6)                      Custo próxima compra sem ST Ant            OPERACIONAL                        —
PCAPLICVERBAI CUSTOPROXIMACOMPRASEMSTATUAL NUMBER(18,6)                    Custo próxima compra sem ST Atual            OPERACIONAL                        —
PCAPLICVERBAI          CUSTOULTENTSEMSTANT NUMBER(18,6)                      Custo última entrada sem ST Ant            OPERACIONAL                        —
PCAPLICVERBAI        CUSTOULTENTSEMSTATUAL NUMBER(18,6)                    Custo última entrada sem ST Atual            OPERACIONAL                        —
PCAPLICVERBAI                   ROTINALANC VARCHAR2(13)                         Nome da rotina de lançamento            OPERACIONAL                        —
PCAPLICVERBAI                       CODCLI  NUMBER(9,0)                                    Código do cliente            OPERACIONAL                        —
PCAPLICVERBAI            CUSTOULTENTFINANT NUMBER(18,6)          Custo da Última Entrada Financeira Anterior            OPERACIONAL                        —
PCAPLICVERBAI          CUSTOULTENTFINATUAL NUMBER(18,6)             Custo da Última Entrada Financeira Atual            OPERACIONAL                        —
PCAPLICVERBAI       CUSTOULTENTFINSEMSTANT NUMBER(18,6)   Custo da Última Entrada Financeira sem ST Anterior            OPERACIONAL                        —
PCAPLICVERBAI     CUSTOULTENTFINSEMSTATUAL NUMBER(18,6)      Custo da Última Entrada Financeira sem ST Atual            OPERACIONAL                        —
PCAPLICVERBAI         TIPORATEIOVALORVERBA  VARCHAR2(1)                     Tipo de rateio do valor da verba            OPERACIONAL                        —
PCAPLICVERBAI            CODROTINAPOLITICA VARCHAR2(48) Nome/Código da rotina que criou a política comercial            OPERACIONAL                        —
PCAPLICVERBAI                  CODPOLITICA NUMBER(10,0)                Código da politica comercial de venda            OPERACIONAL                        —
PCAPLICVERBAI                NUMTRANSVENDA NUMBER(10,0)                         Transação de venda de origem            OPERACIONAL                        —
PCAPLICVERBAI                       NUMPED NUMBER(10,0)                           Numero do pedido de origem            OPERACIONAL                        —
PCAPLICVERBAI                       NUMSEQ NUMBER(20,0)        Numero de sequência da movimentação de origem            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*