# 📊 Tabela: PCLOTE

### Estrutura de Colunas e Restrições

Tabela             Coluna  Tipo/Tamanho                                                                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOTE            CODPROD   NUMBER(6,0)                                                                                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLOTE                 QT  NUMBER(22,8)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE           QTRESERV  NUMBER(22,8)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE        DTULTMOVSAI          DATE                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE        DTULTMOVENT          DATE                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE         DTVALIDADE          DATE                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE          CODFUNCRM   NUMBER(8,0)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE     DATAFABRICACAO          DATE                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE            NUMLOTE  VARCHAR2(15)                                                                                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLOTE        QTBLOQUEADA  NUMBER(20,6)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE         NUMLOTEFAB  VARCHAR2(20)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE      NUMLOTEFORNEC  VARCHAR2(20)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE         FABRICANTE  VARCHAR2(60)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE               OBS1  VARCHAR2(80)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE               OBS2  VARCHAR2(80)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE          EMBALAGEM   VARCHAR2(1)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE            UMIDADE   VARCHAR2(1)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE           IMPUREZA   VARCHAR2(1)                                                                                          Pesquisa de Impurezas            OPERACIONAL                        —
PCLOTE              LAUDO   VARCHAR2(1)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE        NUMTRANSENT  NUMBER(10,0)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE      IDENTIFICACAO   VARCHAR2(1)                                                                                       Identificação da Análise            OPERACIONAL                        —
PCLOTE           LAUDOFAB   VARCHAR2(1)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE            ANALISE   VARCHAR2(1)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE     NUMCERTIFICADO  VARCHAR2(15)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE        DTLIBERACAO          DATE                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE         OBSANALISE VARCHAR2(100)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE          CODFUNCCQ   NUMBER(8,0)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE  NUMTRANSENTDEVCLI  NUMBER(10,0)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE  OBSBLOQUEIOMANUAL VARCHAR2(150)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE          CODFILIAL   VARCHAR2(2)                                                                                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLOTE        OBSBLOQUEIO VARCHAR2(100)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE        DTBLOQUEIO1          DATE                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE        DTBLOQUEIO2          DATE                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE           PERCTEOR  NUMBER(10,2)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE       DTINSPVISUAL          DATE                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE          QTINDENIZ  NUMBER(20,6)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE          DTPREVLIB          DATE                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE        FATORPUREZA   NUMBER(5,2)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE       DTAREANALISE          DATE                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE           CODBARRA   VARCHAR2(9)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE         NUMNOTAENT  NUMBER(10,0)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE  MOTIVOBLOQESTOQUE  VARCHAR2(80)                                                               Indica o motivo do bloqueio do estoque por lote.            OPERACIONAL                        —
PCLOTE         DTEXCLUSAO          DATE                                                                             Indica a data de exclusão do lote.            OPERACIONAL                        —
PCLOTE    CODFUNCEXCLUSAO   NUMBER(6,0)                                                                      Código do funcionário que excluiu o lote.            OPERACIONAL                        —
PCLOTE        PRECOCOMPRA  NUMBER(18,6)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE      NUMNEGOCIACAO  NUMBER(12,0)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE        TXCONVERSAO  NUMBER(18,6)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE    DATACONCILIACAO          DATE                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE CODFUNCCONCILIACAO   NUMBER(6,0)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE    PAGTOANTECIPADO   VARCHAR2(1)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE    NUMTRANSENTORIG  NUMBER(10,0) Número da transação de entrada original, que será alimentado através da rotina de manutenção de lotes (1183).             OPERACIONAL                        —
PCLOTE         VLCALORICO VARCHAR2(100)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE           PROTEINA VARCHAR2(100)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE            LIPIDEO VARCHAR2(100)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE     UMIDADEANALISE VARCHAR2(100)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE              COL95 VARCHAR2(100)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE          SALMONELA VARCHAR2(100)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE   BOLORESLEVEDURAS VARCHAR2(100)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE        ESTFAUREAUS VARCHAR2(100)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE             MOFADO VARCHAR2(100)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE         TOTDEFEITO VARCHAR2(100)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE      PESQPATOGENOS VARCHAR2(100)                                                                                          Pesquisa de Patógenos            OPERACIONAL                        —
PCLOTE        ANALISEDESC VARCHAR2(100)                                                                                           Descontos de Análise            OPERACIONAL                        —
PCLOTE          VOLPESMED VARCHAR2(100)                                                                                         Volume / Peso e Medida            OPERACIONAL                        —
PCLOTE                 PH VARCHAR2(100)                                                                                                 Pesquisa de PH            OPERACIONAL                        —
PCLOTE          DENSIDADE VARCHAR2(100)                                                                                          Pesquisa de Densidade            OPERACIONAL                        —
PCLOTE         DOSEAMENTO VARCHAR2(100)                                                                                         Pesquisa de Doseamento            OPERACIONAL                        —
PCLOTE     CONTMICROBIANA VARCHAR2(100)                                                                                        Contaminação Microbiana            OPERACIONAL                        —
PCLOTE   AN_IDENTIFICACAO VARCHAR2(100)                                                                              Pesquisa de Análise Identificação            OPERACIONAL                        —
PCLOTE        AN_IMPUREZA VARCHAR2(100)                                                                                 Pesquisa Análises de Impurezas            OPERACIONAL                        —
PCLOTE       FRIABILIDADE VARCHAR2(100)                                                                                       Pesquisa de Friabilidade            OPERACIONAL                        —
PCLOTE      DESINTEGRACAO VARCHAR2(100)                                                                                      Pesquisa de Desintegração            OPERACIONAL                        —
PCLOTE         DISSOLUCAO VARCHAR2(100)                                                                                         Pesquisa de Dissolução            OPERACIONAL                        —
PCLOTE       UNIFORMIDADE VARCHAR2(100)                                                                                       Pesquisa de Uniformidade            OPERACIONAL                        —
PCLOTE     PROXNUMSEQLOTE   NUMBER(4,0)                                                                 Indica o próximo número da sequencia de lotes.            OPERACIONAL                        —
PCLOTE         NUMREVISAO   NUMBER(6,4)                                                                                    Indica o número da revisão.            OPERACIONAL                        —
PCLOTE            DTLAUDO          DATE                                                                     Indica a data do laudo de análise do lote.            OPERACIONAL                        —
PCLOTE        QTINDUSTRIA  NUMBER(20,6)                                                                            Estoque físico da industria no lote            OPERACIONAL                        —
PCLOTE             CAGREG  VARCHAR2(20)                                                                                    Chave para rastreio de lote            OPERACIONAL                        —
PCLOTE       CODAGREGACAO  VARCHAR2(20)                                                                Responsavel por armazenar o código de agregação            OPERACIONAL                        —
PCLOTE      IDENTIFICADOR  NUMBER(16,0)                                                           NUMERO DO PEDIDO/ MOVIMENTACAO QUE MOVIMENTOU O LOTE            OPERACIONAL                        —
PCLOTE              QTEST  NUMBER(22,8)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE          QTEST_AUX  NUMBER(22,8)                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE        QTCROSSDOCK  NUMBER(22,8)                                                                                  Saldo Estoque em Crossdocking            OPERACIONAL                        —
PCLOTE    QTTEMPINDUSTRIA  NUMBER(22,8)                                                                           USO EXCLUSIVO DO INDUSTRIA! NÃO USAR            OPERACIONAL                        —
PCLOTE         DTMXSALTER          DATE                                                                                                            Sem descrição            OPERACIONAL                        —
PCLOTE          DTALTERC5  TIMESTAMP(6)                                                                                  Data de alteração do registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*