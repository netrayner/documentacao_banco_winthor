# 📊 Tabela: PCVENDACONSUM

### Estrutura de Colunas e Restrições

       Tabela                    Coluna  Tipo/Tamanho                                                                                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVENDACONSUM                    NUMPED  NUMBER(10,0)                                                                                                                Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCVENDACONSUM                   CLIENTE  VARCHAR2(60)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM                    CGCENT  VARCHAR2(18)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM                  ENDERENT  VARCHAR2(40)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM                 BAIRROENT  VARCHAR2(40)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM                    TELENT  VARCHAR2(15)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM                  MUNICENT  VARCHAR2(15)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM                    ESTENT   VARCHAR2(2)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM                    CEPENT   VARCHAR2(9)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM                     IEENT  VARCHAR2(15)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM                       OBS VARCHAR2(100)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM               NOMECONTATO  VARCHAR2(40)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM           TELEFONECONTATO  VARCHAR2(15)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM                OBSCONTATO  VARCHAR2(75)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM                 CODCIDADE   NUMBER(6,0) Campo ncessário para relacionamento na tabela PCCIDADE, afim de obter a normalização de CIDADE, ESTADO e COD.IBGE.            OPERACIONAL                        —
PCVENDACONSUM       DTEXPORTACAOSERVINT          DATE                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM          EXPORTADOSERVINT   VARCHAR2(1)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM        IMPORTADOSERVPRINC   VARCHAR2(1)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM     DTIMPORTACAOSERVPRINC          DATE                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM                     EMAIL VARCHAR2(100)                                                                                                                Sem descrição            OPERACIONAL                        —
PCVENDACONSUM                 NUMEROENT   VARCHAR2(6)                                                                                                  Número de entrega            OPERACIONAL                        —
PCVENDACONSUM                        RG  VARCHAR2(20)                                       Caso haja bebida alcoolica na venda será necessário infomar o RG do cliente.            OPERACIONAL                        —
PCVENDACONSUM                    DTNASC          DATE                      Caso haja bebida alcoolica na venda será necessário informar a data de nascimento do cliente.            OPERACIONAL                        —
PCVENDACONSUM IDENTIFICACAO_ESTRANGEIRO  VARCHAR2(20)                                                                            Identificação de estrangeiros na venda.            OPERACIONAL                        —
PCVENDACONSUM           CONSUMIDORFINAL   VARCHAR2(1)                                                                               Indica se cliente é consumidor final            OPERACIONAL                        —
PCVENDACONSUM              CONTRIBUINTE   VARCHAR2(1)                                                                                   Indica se cliente é contribuinte            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*