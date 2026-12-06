# 📊 Tabela: PCCLIENTENDENT

### Estrutura de Colunas e Restrições

        Tabela           Coluna   Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCLIENTENDENT           CODCLI    NUMBER(6,0)                                Código Cliente.    CHAVE PRIMÁRIA (PK)                        —
PCCLIENTENDENT     CODENDENTCLI    NUMBER(6,0)                    Código Endereço de Entrega.    CHAVE PRIMÁRIA (PK)                        —
PCCLIENTENDENT     CODBAIRROENT    NUMBER(6,0)                      Código Bairro de Entrega.            OPERACIONAL                        —
PCCLIENTENDENT        BAIRROENT   VARCHAR2(40)                             Bairro de entrega.            OPERACIONAL                        —
PCCLIENTENDENT         MUNICENT   VARCHAR2(15)                          Município de entrega.            OPERACIONAL                        —
PCCLIENTENDENT           ESTENT    VARCHAR2(2)                             Estado de entrega.            OPERACIONAL                        —
PCCLIENTENDENT           CEPENT    VARCHAR2(9)                                Cep de Entrega.            OPERACIONAL                        —
PCCLIENTENDENT         ENDERENT   VARCHAR2(40)                           Endereço de entrega.            OPERACIONAL                        —
PCCLIENTENDENT   COMPLEMENTOENT   VARCHAR2(60)                        Complemento de entrega.            OPERACIONAL                        —
PCCLIENTENDENT      CODPRACAENT    NUMBER(6,0)                      Código praça de entrega .            OPERACIONAL                        —
PCCLIENTENDENT        NUMEROENT    VARCHAR2(6)                  Número do endereço de entrega            OPERACIONAL                        —
PCCLIENTENDENT     CODMUNICIPIO   NUMBER(10,0)                            Código do municipio            OPERACIONAL                        —
PCCLIENTENDENT        CODCIDADE    NUMBER(6,0)                               Código da cidade            OPERACIONAL                        —
PCCLIENTENDENT       PONTOREFER   VARCHAR2(80)                            Ponto de referência            OPERACIONAL                        —
PCCLIENTENDENT        LONGITUDE   VARCHAR2(20)                                      Longitude            OPERACIONAL                        —
PCCLIENTENDENT         LATITUDE   VARCHAR2(20)                                       Latitude            OPERACIONAL                        —
PCCLIENTENDENT       DTEXCLUSAO           DATE           Data de exclusão endereço de entrega            OPERACIONAL                        —
PCCLIENTENDENT       CODFUNCCAD    NUMBER(8,0)            Código do funcionário que cadastrou            OPERACIONAL                        —
PCCLIENTENDENT  CODFUNCULTALTER    NUMBER(8,0)       Código do último funcionário que alterou            OPERACIONAL                        —
PCCLIENTENDENT            DTCAD           DATE                               Data do cadastro            OPERACIONAL                        —
PCCLIENTENDENT       DTULTALTER           DATE                       Data da última alteração            OPERACIONAL                        —
PCCLIENTENDENT       OBSERVACAO VARCHAR2(4000)                                     OBSERVAÇÃO            OPERACIONAL                        —
PCCLIENTENDENT        NUMREGIAO    NUMBER(4,0)                                            Sem descrição            OPERACIONAL                        —
PCCLIENTENDENT         FANTASIA  VARCHAR2(100)      Identificação da empresa onde é a entrega            OPERACIONAL                        —
PCCLIENTENDENT        CODSEQEND    NUMBER(8,0) Código sequencial de identificação de endereço            OPERACIONAL                        —
PCCLIENTENDENT   DTSYNCPATHFIND           DATE Indica a Data de Sincronização com o Path Find            OPERACIONAL                        —
PCCLIENTENDENT    FONERECEBEDOR   NUMBER(14,0)                             Telefone Recebedor            OPERACIONAL                        —
PCCLIENTENDENT CODPAISRECEBEDOR    NUMBER(6,0)                                    Codigo Pais            OPERACIONAL                        —
PCCLIENTENDENT   RAZAORECEBEDOR   VARCHAR2(60)                                   Razão Social            OPERACIONAL                        —
PCCLIENTENDENT   EMAILRECEBEDOR   VARCHAR2(60)                                         E-mail            OPERACIONAL                        —
PCCLIENTENDENT     CEPRECEBEDOR    VARCHAR2(9)                                  CEP Recebedor            OPERACIONAL                        —
PCCLIENTENDENT       DTMXSALTER           DATE                                            Sem descrição            OPERACIONAL                        —
PCCLIENTENDENT   APELIDOUNIDADE VARCHAR2(4000)                                            Sem descrição            OPERACIONAL                        —
PCCLIENTENDENT      IERECEBEDOR   NUMBER(15,0)                                            Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*