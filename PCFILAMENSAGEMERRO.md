# 📊 Tabela: PCFILAMENSAGEMERRO

### Estrutura de Colunas e Restrições

            Tabela              Coluna  Tipo/Tamanho                                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILAMENSAGEMERRO          IDMENSAGEM  NUMBER(10,0)                                                          Idmensagem da venda            OPERACIONAL                        —
PCFILAMENSAGEMERRO       DATATRANSACAO          DATE                                                       Datatransacao da venda            OPERACIONAL                        —
PCFILAMENSAGEMERRO           CODFILIAL   VARCHAR2(2)                                                           Codfilial da venda            OPERACIONAL                        —
PCFILAMENSAGEMERRO            NUMCAIXA   NUMBER(4,0)                                                            Numcaixa da venda            OPERACIONAL                        —
PCFILAMENSAGEMERRO             NUMNOTA  NUMBER(10,0)                                                              Número da nota             OPERACIONAL                        —
PCFILAMENSAGEMERRO               SERIE   NUMBER(4,0)                                                                Serie da nota            OPERACIONAL                        —
PCFILAMENSAGEMERRO          CHAVESEFAZ  VARCHAR2(44)                                                           Chavesefaz da nota            OPERACIONAL                        —
PCFILAMENSAGEMERRO           PROTOCOLO  VARCHAR2(20)                                                           Protocolo da venda            OPERACIONAL                        —
PCFILAMENSAGEMERRO        CONTINGENCIA   VARCHAR2(1)                                                        Contingencia da venda            OPERACIONAL                        —
PCFILAMENSAGEMERRO           IDEXTERNO VARCHAR2(100)                                        Idexterno do pdv que realizou a venda            OPERACIONAL                        —
PCFILAMENSAGEMERRO              STATUS   NUMBER(1,0)                                 Status relacionado ao processamento da venda            OPERACIONAL                        —
PCFILAMENSAGEMERRO     QTPROCESSAMENTO   NUMBER(1,0)                                                     Qtprocessamento da venda            OPERACIONAL                        —
PCFILAMENSAGEMERRO       TIPODOCUMENTO   VARCHAR2(3)                    Tipodocumento para indentificar o tipo de operação no pdv            OPERACIONAL                        —
PCFILAMENSAGEMERRO        TIPOOPERACAO   VARCHAR2(5)                                                        Tipooperacao da venda            OPERACIONAL                        —
PCFILAMENSAGEMERRO            MENSAGEM          CLOB                                                      Mensagem dados da venda            OPERACIONAL                        —
PCFILAMENSAGEMERRO        TIPOMENSAGEM   NUMBER(1,0) Tipomensagem relacionado qual tipo de dado que está dentro do campo mensagem            OPERACIONAL                        —
PCFILAMENSAGEMERRO          CODIGOERRO   NUMBER(4,0)                                                                  Codigoerro             OPERACIONAL                        —
PCFILAMENSAGEMERRO DATAULTIMAALTERACAO          DATE                                                          Dataultimaalteracao            OPERACIONAL                        —
PCFILAMENSAGEMERRO           PDVORIGEM  VARCHAR2(20)                                                                   Pdvorigem             OPERACIONAL                        —
PCFILAMENSAGEMERRO        REPROCESSADO   VARCHAR2(3)                                                                Reprocessado             OPERACIONAL                        —
PCFILAMENSAGEMERRO      QTREPROCESSADO   NUMBER(1,0)                                                               Qtreprocessado            OPERACIONAL                        —
PCFILAMENSAGEMERRO            SEQDOCTO  NUMBER(10,0)                                     CAMPO REPRESENTADO A INTEGRACAO CONSINCO            OPERACIONAL                        —
PCFILAMENSAGEMERRO   VERSAOFATURAMENTO  VARCHAR2(20)                                            Versão do servidor de faturamento            OPERACIONAL                        —
PCFILAMENSAGEMERRO            TERMINAL VARCHAR2(100)                                                 Terminal que inseriu a linha            OPERACIONAL                        —
PCFILAMENSAGEMERRO       DATADOCUMENTO          DATE                                              Data de referencia do documento            OPERACIONAL                        —
PCFILAMENSAGEMERRO             DETALHE          CLOB                                                  Detalhe relacionado ao erro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*