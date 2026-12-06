# 📊 Tabela: PCLOGRCA

### Estrutura de Colunas e Restrições

  Tabela                         Coluna  Tipo/Tamanho                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGRCA                           DATA          DATE                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                     DTBLOQUEIO          DATE                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                    DTBLOQCOMIS          DATE                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                        CODFUNC   NUMBER(8,0)                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                        CODUSUR   NUMBER(8,0)                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                         ROTINA   NUMBER(6,0)                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                     VLCORRENTE  NUMBER(10,2)                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                      VLLIMCRED  NUMBER(10,2)                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                  VLCORRENTEANT  NUMBER(10,2)                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                   VLLIMCREDANT  NUMBER(10,2)                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                      HISTORICO  VARCHAR2(60)                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                         NUMPED  NUMBER(10,0)                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                        POSICAO   VARCHAR2(1)                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                  NUMTRANSVENDA  NUMBER(10,0)                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                    NUMTRANSENT  NUMBER(10,0)                                            Número Transentrada            OPERACIONAL                        —
PCLOGRCA                        CODPROD   NUMBER(6,0)                                      Indica o produto vendido.            OPERACIONAL                        —
PCLOGRCA                         NUMSEQ  NUMBER(20,0)                          Número de seqüência do item na venda.            OPERACIONAL                        —
PCLOGRCA                     HISTORICO2 VARCHAR2(300)     Indica o historico do motivo da alteração do saldo do RCA.            OPERACIONAL                        —
PCLOGRCA                    VLDIFERENCA  NUMBER(14,6)                                    Percentual restante do RCA.            OPERACIONAL                        —
PCLOGRCA                      VLRESERVA  NUMBER(18,6)                                              Valor da reserva.            OPERACIONAL                        —
PCLOGRCA               PERCSALDORESERVA   NUMBER(5,2)                                      Percentual saldo reserva.            OPERACIONAL                        —
PCLOGRCA                      CODFILIAL   VARCHAR2(2)                                               Código da filial            OPERACIONAL                        —
PCLOGRCA                HISTORICOTRANSF VARCHAR2(200)          Histórico da transferência, RCA que esta movimentando            OPERACIONAL                        —
PCLOGRCA                      SEQLOGRCA  NUMBER(18,0)       Campo utlizado para gravar a ordem da inserção na tabela            OPERACIONAL                        —
PCLOGRCA                      CODMXSMOV VARCHAR2(100)                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                     NOMEMXSMOV VARCHAR2(500)                                                            Sem descrição            OPERACIONAL                        —
PCLOGRCA                         PVENDA  NUMBER(18,6)                                                 Preço de Venda            OPERACIONAL                        —
PCLOGRCA                             ST  NUMBER(18,6)                               Valor da Substituição Tributária            OPERACIONAL                        —
PCLOGRCA                       PBASERCA  NUMBER(18,6)                                           Preço da Base do RCA            OPERACIONAL                        —
PCLOGRCA                     STPBASERCA  NUMBER(18,6)                                     ST do Preço da Base do RCA            OPERACIONAL                        —
PCLOGRCA                        PTABELA  NUMBER(18,6)                                                Preço de Tabela            OPERACIONAL                        —
PCLOGRCA                      STPTABELA  NUMBER(18,6)                                          St do Preço de Tabela            OPERACIONAL                        —
PCLOGRCA                        BONIFIC   VARCHAR2(1)                                                    Bonificação            OPERACIONAL                        —
PCLOGRCA                             QT  NUMBER(20,6)                                                     Quantidade            OPERACIONAL                        —
PCLOGRCA             USADEBCREDRCABRIND   VARCHAR2(1)                                  Usa Débito Crédito RCA Brinde            OPERACIONAL                        —
PCLOGRCA      MOVIMENTACONTACORRENTERCA   VARCHAR2(1)                                Movimenta Conta Corrente do RCA            OPERACIONAL                        —
PCLOGRCA        AUTORIZEDICAOITEMPEDMED   VARCHAR2(1)                              Autoriza Ediçaõ do Item do Pedido            OPERACIONAL                        —
PCLOGRCA  MOTIVOAUTORIZEDICAOITEMPEDMED VARCHAR2(200)                       Motivo Autoriza Edição do Item do Pedido            OPERACIONAL                        —
PCLOGRCA CODFUNCAUTORIZEDICAOITEMPEDMED   NUMBER(8,0) Código do Funcionário que Autorizou a Edição do Item do Pedido            OPERACIONAL                        —
PCLOGRCA                 CODPROMOCAOMED   NUMBER(9,0)                                             Código da Promoção            OPERACIONAL                        —
PCLOGRCA                          PREST   VARCHAR2(2)                                                     Prestação             OPERACIONAL                        —
PCLOGRCA          PERCRATEIOLIQUIDEZMED  NUMBER(18,6)                                  Percentual de Rateio Liquidez            OPERACIONAL                        —
PCLOGRCA    PERCRATEIOCREDRCASUPERVISOR  NUMBER(12,2)                 Percentual de Rateio do Crédito RCA/Supervisor            OPERACIONAL                        —
PCLOGRCA                 NUMREGISTROMED  NUMBER(20,0)                                             Número de Registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*