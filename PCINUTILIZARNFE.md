# 📊 Tabela: PCINUTILIZARNFE

### Estrutura de Colunas e Restrições

         Tabela                Coluna   Tipo/Tamanho                                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINUTILIZARNFE                 SERIE    VARCHAR2(3)                                                                Série da NF-e inutilizada.    CHAVE PRIMÁRIA (PK)                        —
PCINUTILIZARNFE               NUMNOTA    NUMBER(9,0)                                             Número da nota fiscal eletrônica inutilizada.    CHAVE PRIMÁRIA (PK)                        —
PCINUTILIZARNFE               TIPOMOV    VARCHAR2(2)                                                                     Tipo da movimentação.            OPERACIONAL                        —
PCINUTILIZARNFE          NUMTRANSACAO   NUMBER(10,0)                                                                      Número da transação.    CHAVE PRIMÁRIA (PK)                        —
PCINUTILIZARNFE                DTLANC           DATE                                                     Data de lançamento para inutilização.            OPERACIONAL                        —
PCINUTILIZARNFE        DTINUTILIZACAO           DATE                                                             Data da inutilização efetiva.            OPERACIONAL                        —
PCINUTILIZARNFE              CHAVENFE   VARCHAR2(45)                                                                    Chave de acesso da Nfe            OPERACIONAL                        —
PCINUTILIZARNFE             RECIBONFE   VARCHAR2(20)                                                                 Número do Recibo do Sefaz            OPERACIONAL                        —
PCINUTILIZARNFE            NUMLOTENFE   VARCHAR2(15)                                                                            Número do Lote            OPERACIONAL                        —
PCINUTILIZARNFE      NUMTRANSACAONOVA   NUMBER(10,0)                                                                Transação da nota inserida            OPERACIONAL                        —
PCINUTILIZARNFE              MENSAGEM VARCHAR2(1000)                                                                    Mensagem de orientação            OPERACIONAL                        —
PCINUTILIZARNFE         NUMTENTATIVAS   NUMBER(10,0) Número de tentativas de processamento pelo DocFiscal, para evitar loop e consumo indevido            OPERACIONAL                        —
PCINUTILIZARNFE NUMTRANSCONTRAPARTIDA   NUMBER(10,0)                                                         Transação da contrapartida gerada            OPERACIONAL                        —
PCINUTILIZARNFE                 CSTAT    VARCHAR2(5)                                                                   Código retorno da SEFAZ            OPERACIONAL                        —
PCINUTILIZARNFE      DTHORAREQUISICAO           DATE                                                          Data e hora da última requisição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*