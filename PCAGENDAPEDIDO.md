# 📊 Tabela: PCAGENDAPEDIDO

### Estrutura de Colunas e Restrições

        Tabela                Coluna  Tipo/Tamanho                                                                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAGENDAPEDIDO                NUMPED  NUMBER(10,0)                                                                                Numero pedido de compra             OPERACIONAL                        —
PCAGENDAPEDIDO               NUMPED1  NUMBER(10,0) Numero pedido de compra isso ocorre porque no caminhão pode vir uma carga com até 5 pedidos diferentes.            OPERACIONAL                        —
PCAGENDAPEDIDO               NUMPED2  NUMBER(10,0) Numero pedido de compra isso ocorre porque no caminhão pode vir uma carga com até 5 pedidos diferentes.            OPERACIONAL                        —
PCAGENDAPEDIDO               NUMPED3  NUMBER(10,0) Numero pedido de compra isso ocorre porque no caminhão pode vir uma carga com até 5 pedidos diferentes.            OPERACIONAL                        —
PCAGENDAPEDIDO               NUMPED4  NUMBER(10,0) Numero pedido de compra isso ocorre porque no caminhão pode vir uma carga com até 5 pedidos diferentes.            OPERACIONAL                        —
PCAGENDAPEDIDO              DTAGENDA          DATE                                                                                    Data do agendamento     CHAVE PRIMÁRIA (PK)                        —
PCAGENDAPEDIDO            HORAAGENDA   VARCHAR2(5)                                                                                    Hora do agendamento     CHAVE PRIMÁRIA (PK)                        —
PCAGENDAPEDIDO           HORACHEGADA   VARCHAR2(5)                                                                              Hora que o caminhão chegou            OPERACIONAL                        —
PCAGENDAPEDIDO             TIPOCARGA   NUMBER(1,0)                                                                                  Paletizada ou estivada            OPERACIONAL                        —
PCAGENDAPEDIDO        CARACTERISTICA   NUMBER(1,0)                                                                    Seco, Resfriado, Congelado, Perigoso            OPERACIONAL                        —
PCAGENDAPEDIDO                  PESO  NUMBER(10,3)                                        Peso da carga de todos os pedidos no caminhão. Igual rotina 209             OPERACIONAL                        —
PCAGENDAPEDIDO                VOLUME  NUMBER(10,3)                                      Volume da carga de todos os pedidos no caminhão. Igual rotina 209             OPERACIONAL                        —
PCAGENDAPEDIDO              QTCAIXAS  NUMBER(10,2)                                                            Quantidade de caixas que vieram no caminhão             OPERACIONAL                        —
PCAGENDAPEDIDO         TEMPODESCARGA   VARCHAR2(5)                                                                     Tempo que demorou para descarregar             OPERACIONAL                        —
PCAGENDAPEDIDO             TIPOFRETE   VARCHAR2(1)                                                                                             CIF ou FOB             OPERACIONAL                        —
PCAGENDAPEDIDO                   BOX   NUMBER(2,0)                                          Numero do box onde o caminhão será descarregado. Vai de 0 a 9     CHAVE PRIMÁRIA (PK)                        —
PCAGENDAPEDIDO                   OBS VARCHAR2(200)                                                    Campo observação para anotar algum detalhe da carga             OPERACIONAL                        —
PCAGENDAPEDIDO                 SENHA  VARCHAR2(20)                               Campo contém a senha informada ao caminhoneiro. Sua geração é automatica             OPERACIONAL                        —
PCAGENDAPEDIDO TEMPODESCARGAPREVISTO   VARCHAR2(5)                                                                   Previsão de tempo do descarregamento             OPERACIONAL                        —
PCAGENDAPEDIDO             HORASAIDA   VARCHAR2(5)                                                                        Hora que o caminhão esta saindo             OPERACIONAL                        —
PCAGENDAPEDIDO       HORALIBERACAONF   VARCHAR2(5)                                        Hora que a nota fiscal caminhoneiro foi liberada pela expedição             OPERACIONAL                        —
PCAGENDAPEDIDO           AGENDAMENTO   VARCHAR2(1)                                                         Campo para informar se é um agendamento ou não             OPERACIONAL                        —

---
*Documentação gerada automaticamente.*