# 📊 Tabela: PCINUTILIZARCTE

### Estrutura de Colunas e Restrições

         Tabela           Coluna   Tipo/Tamanho                                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINUTILIZARCTE            SERIE    VARCHAR2(3)                                                           Sério do CTE sem retorno SEFAZ.    CHAVE PRIMÁRIA (PK)                        —
PCINUTILIZARCTE           NUMCTE    NUMBER(9,0)                                                          Número do CTE sem retorno SEFAZ.    CHAVE PRIMÁRIA (PK)                        —
PCINUTILIZARCTE          TIPOMOV    VARCHAR2(2)                                                                      Tipo da movimentação            OPERACIONAL                        —
PCINUTILIZARCTE     NUMTRANSACAO   NUMBER(10,0)                                                                       Número da transação            OPERACIONAL                        —
PCINUTILIZARCTE           DTLANC           DATE                                                                        Data de lançamento            OPERACIONAL                        —
PCINUTILIZARCTE   DTINUTILIZACAO           DATE                                                             Data de inutilização na SEFAZ            OPERACIONAL                        —
PCINUTILIZARCTE         CHAVECTE   VARCHAR2(45)                                                                    Chave de acesso do CTE            OPERACIONAL                        —
PCINUTILIZARCTE        RECIBOCTE   VARCHAR2(20)                                                                    Número do recibo SEFAZ            OPERACIONAL                        —
PCINUTILIZARCTE       NUMLOTECTE   VARCHAR2(15)                                                                            Número do lote            OPERACIONAL                        —
PCINUTILIZARCTE NUMTRANSACAONOVA   NUMBER(10,0)                                                                Transação da nota inserida            OPERACIONAL                        —
PCINUTILIZARCTE         MENSAGEM VARCHAR2(1000)                                                                    Mensagem de orientação            OPERACIONAL                        —
PCINUTILIZARCTE    NUMTENTATIVAS   NUMBER(10,0) Número de tentativas de processamento pelo DocFiscal, para evitar loop e consumo indevido            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*