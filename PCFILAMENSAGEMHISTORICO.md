# 📊 Tabela: PCFILAMENSAGEMHISTORICO

### Estrutura de Colunas e Restrições

                 Tabela              Coluna  Tipo/Tamanho                                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILAMENSAGEMHISTORICO          IDMENSAGEM  NUMBER(10,0)                                                                      Idmensagem            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO       DATATRANSACAO          DATE                                                                   Datatransacao            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO           CODFILIAL   VARCHAR2(2)                                                              Codfilial da venda            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO            NUMCAIXA   VARCHAR2(4)                                                               Numcaixa da venda            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO             NUMNOTA  NUMBER(10,0)                                                                Numnota da venda            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO               SERIE   NUMBER(4,0)                                                                 Serie da venda             OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO          CHAVESEFAZ  VARCHAR2(44)                                                                      Chavesefaz            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO           PROTOCOLO  VARCHAR2(20)                                                                      Protocolo             OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO        CONTINGENCIA   VARCHAR2(1)                                                           Contingencia da venda            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO           IDEXTERNO VARCHAR2(100)                                                                      Idexterno             OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO              STATUS   NUMBER(1,0)                                                                 Status da venda            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO     QTPROCESSAMENTO   NUMBER(1,0)                                                                Qtprocessamento             OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO       TIPODOCUMENTO   VARCHAR2(3)                                                          Tipodocumento de venda            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO        TIPOOPERACAO   VARCHAR2(5)                                                                    Tipooperacao            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO            MENSAGEM          CLOB                                                               Mensagem de venda            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO        TIPOMENSAGEM   NUMBER(1,0)                                                                   Tipomensagem             OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO          CODIGOERRO   NUMBER(4,0)                                                                     Codigoerro             OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO DATAULTIMAALTERACAO          DATE                                                             Dataultimaalteracao            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO           PDVORIGEM  VARCHAR2(20)                                                              PDVORIGEM da venda            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO     DATAFATURAMENTO          DATE                                                                 Datafaturamento            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO           IDWINTHOR VARCHAR2(100) REPRESENTA O NUMTRASNVENDA CASOS PARA VENDA OU NUMVALE PARA CASO DE SANG OU SUP            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO            SEQDOCTO  NUMBER(10,0)                                        CAMPO REPRESENTADO A INTEGRACAO CONSINCO            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO   VERSAOFATURAMENTO  VARCHAR2(20)                                              Versão do servidor de faturamento             OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO            TERMINAL VARCHAR2(100)                                                    Terminal que inseriu a linha            OPERACIONAL                        —
PCFILAMENSAGEMHISTORICO       DATADOCUMENTO          DATE                                                 Data de referencia do documento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*