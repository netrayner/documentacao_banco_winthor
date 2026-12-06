# 📊 Tabela: PCVENDACONSUMECF

### Estrutura de Colunas e Restrições

          Tabela                    Coluna  Tipo/Tamanho                                                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVENDACONSUMECF                      DATA          DATE                                                                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCVENDACONSUMECF                 NUMPEDECF  NUMBER(10,0)                                                                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCVENDACONSUMECF                 CODFUNCCX   NUMBER(8,0)                                                                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCVENDACONSUMECF                  NUMCAIXA   NUMBER(4,0)                                                                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCVENDACONSUMECF                 CODFILIAL   VARCHAR2(2)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF             NUMSERIEEQUIP  VARCHAR2(30)                                                                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCVENDACONSUMECF                  NUMCUPOM  NUMBER(10,0)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                  SERIEECF   VARCHAR2(2)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                    NUMPED  NUMBER(10,0)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                   CLIENTE  VARCHAR2(60)                                                                      Descricao coluna CLIENTE            OPERACIONAL                        —
PCVENDACONSUMECF                    CGCENT  VARCHAR2(18)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                  ENDERENT  VARCHAR2(40)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                 BAIRROENT  VARCHAR2(40)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                    TELENT  VARCHAR2(13)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                  MUNICENT  VARCHAR2(16)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                    ESTENT   VARCHAR2(2)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                    CEPENT   VARCHAR2(9)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                     IEENT  VARCHAR2(15)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                       OBS VARCHAR2(100)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF               NOMECONTATO  VARCHAR2(40)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF           TELEFONECONTATO  VARCHAR2(13)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                OBSCONTATO  VARCHAR2(75)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                 IMPORTADO   VARCHAR2(1)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                 EXPORTADO   VARCHAR2(1)                                                                 Flag se a exportação ocorreu.            OPERACIONAL                        —
PCVENDACONSUMECF                 CODCIDADE   NUMBER(6,0)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF                     EMAIL VARCHAR2(100)                                                                                           Sem descrição            OPERACIONAL                        —
PCVENDACONSUMECF              DTEXPORTACAO          DATE                                                 Data em que a exportação do BD local ocorreu.            OPERACIONAL                        —
PCVENDACONSUMECF                 NUMEROENT   VARCHAR2(6)                                                                            Número do endereço            OPERACIONAL                        —
PCVENDACONSUMECF                        RG  VARCHAR2(20)                  Caso haja bebida alcoolica na venda será necessário infomar o RG do cliente.            OPERACIONAL                        —
PCVENDACONSUMECF                    DTNASC          DATE Caso haja bebida alcoolica na venda será necessário informar a data de nascimento do cliente.            OPERACIONAL                        —
PCVENDACONSUMECF IDENTIFICACAO_ESTRANGEIRO  VARCHAR2(20)                                                       Identificação de estrangeiros na venda.            OPERACIONAL                        —
PCVENDACONSUMECF           CONSUMIDORFINAL   VARCHAR2(1)                                                          Indica se cliente é consumidor final            OPERACIONAL                        —
PCVENDACONSUMECF              CONTRIBUINTE   VARCHAR2(1)                                                              Indica se cliente é contribuinte            OPERACIONAL                        —
PCVENDACONSUMECF                ASSINATURA VARCHAR2(256)                                                                                           Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*