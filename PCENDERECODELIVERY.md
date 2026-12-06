# 📊 Tabela: PCENDERECODELIVERY

### Estrutura de Colunas e Restrições

            Tabela             Coluna  Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCENDERECODELIVERY          CODFUNCCX   NUMBER(8,0)                                     CODFUNCCX    CHAVE PRIMÁRIA (PK)                        —
PCENDERECODELIVERY           NUMCAIXA   NUMBER(4,0)                                      NUMCAIXA    CHAVE PRIMÁRIA (PK)                        —
PCENDERECODELIVERY           SITUACAO   VARCHAR2(2)                                      SITUACAO            OPERACIONAL                        —
PCENDERECODELIVERY             NUMCAR   NUMBER(8,0)                                        NUMCAR            OPERACIONAL                        —
PCENDERECODELIVERY            CPFCNPJ  VARCHAR2(18)                                       CPFCNPJ            OPERACIONAL                        —
PCENDERECODELIVERY        NOMECLIENTE  VARCHAR2(60)                                   NOMECLIENTE            OPERACIONAL                        —
PCENDERECODELIVERY         LOGRADOURO  VARCHAR2(40)                                    LOGRADOURO            OPERACIONAL                        —
PCENDERECODELIVERY             NUMERO   VARCHAR2(6)                                        NUMERO            OPERACIONAL                        —
PCENDERECODELIVERY        COMPLEMENTO  VARCHAR2(40)                                   COMPLEMENTO            OPERACIONAL                        —
PCENDERECODELIVERY             BAIRRO  VARCHAR2(40)                                        BAIRRO            OPERACIONAL                        —
PCENDERECODELIVERY             CIDADE  VARCHAR2(40)                                        CIDADE            OPERACIONAL                        —
PCENDERECODELIVERY             ESTADO  VARCHAR2(40)                                        ESTADO            OPERACIONAL                        —
PCENDERECODELIVERY                CEP   VARCHAR2(9)                                           CEP            OPERACIONAL                        —
PCENDERECODELIVERY           TELEFONE  VARCHAR2(20)                                      TELEFONE            OPERACIONAL                        —
PCENDERECODELIVERY         REFERENCIA VARCHAR2(100)                                    REFERENCIA            OPERACIONAL                        —
PCENDERECODELIVERY          EMBALADOR  VARCHAR2(30)                                     EMBALADOR            OPERACIONAL                        —
PCENDERECODELIVERY           QTCAIXAS   NUMBER(3,0)                                      QTCAIXAS            OPERACIONAL                        —
PCENDERECODELIVERY          NUMCAIXAS VARCHAR2(200)                                     NUMCAIXAS            OPERACIONAL                        —
PCENDERECODELIVERY          QTVOLRESF   NUMBER(3,0)                                     QTVOLRESF            OPERACIONAL                        —
PCENDERECODELIVERY          QTVOLCONG   NUMBER(3,0)                                     QTVOLCONG            OPERACIONAL                        —
PCENDERECODELIVERY         CODVEICULO   NUMBER(4,0)                                    CODVEICULO            OPERACIONAL                        —
PCENDERECODELIVERY                OBS VARCHAR2(400)                                           OBS            OPERACIONAL                        —
PCENDERECODELIVERY MATRICULAMOTORISTA   NUMBER(8,0)                            MATRICULAMOTORISTA            OPERACIONAL                        —
PCENDERECODELIVERY          NUMPEDECF  NUMBER(10,0)     Número do pedido da venda feita no caixa.    CHAVE PRIMÁRIA (PK)                        —
PCENDERECODELIVERY      HORATENTATIVA   VARCHAR2(5) Hora em que foi feita a tentativa da entrega.            OPERACIONAL                        —
PCENDERECODELIVERY     CODBAIRRODELIV   NUMBER(6,0)                 Código do Bairro para entrega            OPERACIONAL                        —
PCENDERECODELIVERY          EXPORTADO   VARCHAR2(1)          Indicador se registro foi exportado.            OPERACIONAL                        —
PCENDERECODELIVERY        DATAENTREGA          DATE                               Data de entrega            OPERACIONAL                        —
PCENDERECODELIVERY  PERIODODIAENTREGA   VARCHAR2(1)                   Período do dia para entrega            OPERACIONAL                        —
PCENDERECODELIVERY          CODCIDADE   NUMBER(6,0)                              Codigo da cidade            OPERACIONAL                        —
PCENDERECODELIVERY              EMAIL  VARCHAR2(60)                     Email responsavel entrega            OPERACIONAL                        —
PCENDERECODELIVERY                 IE  VARCHAR2(15)                            Inscricao Estadual            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*