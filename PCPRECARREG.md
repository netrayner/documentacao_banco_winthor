# 📊 Tabela: PCPRECARREG

### Estrutura de Colunas e Restrições

     Tabela         Coluna   Tipo/Tamanho                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRECARREG      NUMPRECAR    NUMBER(8,0)                                      Número do pré-carga    CHAVE PRIMÁRIA (PK)                        —
PCPRECARREG        DTSAIDA           DATE                               Data de saída da pré-carga            OPERACIONAL                        —
PCPRECARREG   CODMOTORISTA    NUMBER(8,0)                                      Código do motorista            OPERACIONAL                        —
PCPRECARREG     CODVEICULO    NUMBER(4,0)                                        Código do veículo            OPERACIONAL                        —
PCPRECARREG        TOTPESO   NUMBER(12,4)                               Total do peso da pré-carga            OPERACIONAL                        —
PCPRECARREG      TOTVOLUME   NUMBER(12,4)                             Total do volume da pré-carga            OPERACIONAL                        —
PCPRECARREG        VLTOTAL   NUMBER(12,4)                                 Valor total da pré-carga            OPERACIONAL                        —
PCPRECARREG   CODFUNCFECHA    NUMBER(8,0)             Código do funcionário que fechou a pré-carga            OPERACIONAL                        —
PCPRECARREG        DTFECHA           DATE                          Data do fechamento da pré-carga            OPERACIONAL                        —
PCPRECARREG        DESTINO   VARCHAR2(20)                                        Destino principal            OPERACIONAL                        —
PCPRECARREG       NUMNOTAS    NUMBER(4,0)                     Número de notas fiscais da pré-carga            OPERACIONAL                        —
PCPRECARREG       PREVCHEQ           DATE                              Data de previsão de entrega            OPERACIONAL                        —
PCPRECARREG      DTRETORNO           DATE                               Data de retorno da entrega            OPERACIONAL                        —
PCPRECARREG        CODCONF    NUMBER(8,0)                                     Código do conferente            OPERACIONAL                        —
PCPRECARREG     CODFUNCMON    NUMBER(8,0)                          Código do montador da pré-carga            OPERACIONAL                        —
PCPRECARREG        DATAMON           DATE                            Data de montagem da pré-carga            OPERACIONAL                        —
PCPRECARREG        QTITENS    NUMBER(4,0)                         Quantidade de itens na pré-carga            OPERACIONAL                        —
PCPRECARREG DTSAIDAVEICULO           DATE                                 Data de saída do veículo            OPERACIONAL                        —
PCPRECARREG   CODROTAPRINC    NUMBER(4,0)                                 Código da rota principal            OPERACIONAL                        —
PCPRECARREG      QTPEDIDOS    NUMBER(4,0)                                    Quantidade de pedidos            OPERACIONAL                        —
PCPRECARREG       OBSFRETE VARCHAR2(4000)                                      Observação de frete            OPERACIONAL                        —
PCPRECARREG CODTIPOVEICULO    NUMBER(3,0)                                Código do tipo do veículo            OPERACIONAL                        —
PCPRECARREG     OBSDESTINO   VARCHAR2(80)                                    Observação do destino            OPERACIONAL                        —
PCPRECARREG     NUMPEDTV10   NUMBER(10,0) Número do pedido TV10 gerado para transferir os produtos            OPERACIONAL                        —
PCPRECARREG        NUMONDA   NUMBER(18,6)                                  Indica o número da onda            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*