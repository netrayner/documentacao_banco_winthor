# 📊 Tabela: PCFRETE

### Estrutura de Colunas e Restrições

 Tabela             Coluna Tipo/Tamanho                                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFRETE           CODFRETE NUMBER(10,0)                                                              Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCFRETE          CODFORNEC  NUMBER(6,0)                                                              Sem descrição            OPERACIONAL                        —
PCFRETE     CODPRACAORIGEM  NUMBER(4,0)                                                              Sem descrição            OPERACIONAL                        —
PCFRETE    CODPRACADESTINO  NUMBER(4,0)                                                              Sem descrição            OPERACIONAL                        —
PCFRETE           VLMINIMO NUMBER(12,2)                                                              Sem descrição            OPERACIONAL                        —
PCFRETE           PERFRETE  NUMBER(8,4)                                                              Sem descrição            OPERACIONAL                        —
PCFRETE           ALIQICMS  NUMBER(8,4)                                                              Sem descrição            OPERACIONAL                        —
PCFRETE VLFRETEKGEXCEDENTE NUMBER(12,4)                                                              Sem descrição            OPERACIONAL                        —
PCFRETE           SITUACAO  VARCHAR2(1)                                                              Sem descrição            OPERACIONAL                        —
PCFRETE           VLFRETE1 NUMBER(12,2)                                                    Valor Frete 1            OPERACIONAL                        —
PCFRETE           VLFRETE2 NUMBER(12,2)                                                    Valor Frete 2            OPERACIONAL                        —
PCFRETE           VLFRETE3 NUMBER(12,2)                                                    Valor Frete 3            OPERACIONAL                        —
PCFRETE           VLFRETE4 NUMBER(12,2)                                                    Valor Frete 4            OPERACIONAL                        —
PCFRETE           VLFRETE5 NUMBER(12,2)                                                    Valor Frete 5            OPERACIONAL                        —
PCFRETE           VLFRETE6 NUMBER(12,2)                                                    Valor Frete 6            OPERACIONAL                        —
PCFRETE           VLFRETE7 NUMBER(12,2)                                                    Valor Frete 7            OPERACIONAL                        —
PCFRETE           VLFRETE8 NUMBER(12,2)                                                    Valor Frete 8            OPERACIONAL                        —
PCFRETE           VLFRETE9 NUMBER(12,2)                                                    Valor Frete 9            OPERACIONAL                        —
PCFRETE          VLFRETE10 NUMBER(12,2)                                                   Valor Frete 10            OPERACIONAL                        —
PCFRETE              VLTAS NUMBER(18,6)                                                              Sem descrição            OPERACIONAL                        —
PCFRETE        ZONAFLUVIAL  VARCHAR2(1)                                                              Sem descrição            OPERACIONAL                        —
PCFRETE         DTEXCLUSAO         DATE                                                              Sem descrição            OPERACIONAL                        —
PCFRETE    CODFUNCEXCLUSAO  NUMBER(6,0)                                                              Sem descrição            OPERACIONAL                        —
PCFRETE          VLPERGRIS  NUMBER(8,4)                                                              Sem descrição            OPERACIONAL                        —
PCFRETE          VLPEDAGIO NUMBER(12,2)                                                              Sem descrição            OPERACIONAL                        —
PCFRETE            PERGRIS  NUMBER(8,4)                                                              Sem descrição            OPERACIONAL                        —
PCFRETE VALORCOMISSAOFRETE NUMBER(12,2)                  Indica o valor da comissão paga a esta entrega.            OPERACIONAL                        —
PCFRETE   VLFAIXAPEDAGIOKG NUMBER(12,4)                                         FAIXA DE PEDÁGIO POR KG.            OPERACIONAL                        —
PCFRETE         VLDESPACHO NUMBER(12,4)                                                VALOR DE DESPACHO            OPERACIONAL                        —
PCFRETE               VLKG NUMBER(12,4)                                                    VALOR POR KG.            OPERACIONAL                        —
PCFRETE          PERSEGURO NUMBER(12,4)                                             PERCENTUAL DO SEGURO            OPERACIONAL                        —
PCFRETE              VLTDE NUMBER(12,4)                          VALOR DA TAXA DE DIFILCUDADE DE ENTREGA            OPERACIONAL                        —
PCFRETE           VLPALETE NUMBER(12,4)                                                 VALOR POR PALETE            OPERACIONAL                        —
PCFRETE          VLCUBAGEM NUMBER(12,4)                                           VALOR POR METRO CÚBICO            OPERACIONAL                        —
PCFRETE  TRANSPPRIORITARIA  VARCHAR2(1)                              DEFINE PRIORIDADE DA TRANSPORTADORA            OPERACIONAL                        —
PCFRETE          TIPOFRETE  VARCHAR2(1)                                      Tipo do frete a considerar.            OPERACIONAL                        —
PCFRETE         PERCFRETE1 NUMBER(12,2)                                            Percentual do Frete 1            OPERACIONAL                        —
PCFRETE         PERCFRETE2 NUMBER(12,2)                                            Percentual do Frete 2            OPERACIONAL                        —
PCFRETE         PERCFRETE3 NUMBER(12,2)                                            Percentual do Frete 3            OPERACIONAL                        —
PCFRETE         PERCFRETE4 NUMBER(12,2)                                            Percentual do Frete 4            OPERACIONAL                        —
PCFRETE         PERCFRETE5 NUMBER(12,2)                                            Percentual do Frete 5            OPERACIONAL                        —
PCFRETE         PERCFRETE6 NUMBER(12,2)                                            Percentual do Frete 6            OPERACIONAL                        —
PCFRETE         PERCFRETE7 NUMBER(12,2)                                            Percentual do Frete 7            OPERACIONAL                        —
PCFRETE         PERCFRETE8 NUMBER(12,2)                                            Percentual do Frete 8            OPERACIONAL                        —
PCFRETE         PERCFRETE9 NUMBER(12,2)                                            Percentual do Frete 9            OPERACIONAL                        —
PCFRETE        PERCFRETE10 NUMBER(12,2)                                           Percentual do Frete 10            OPERACIONAL                        —
PCFRETE         VLKGFRETE1 NUMBER(12,2)                                               VALOR FRETE POR KG            OPERACIONAL                        —
PCFRETE         VLKGFRETE2 NUMBER(12,2)                                               VALOR FRETE POR KG            OPERACIONAL                        —
PCFRETE         VLKGFRETE3 NUMBER(12,2)                                               VALOR FRETE POR KG            OPERACIONAL                        —
PCFRETE         VLKGFRETE4 NUMBER(12,2)                                               VALOR FRETE POR KG            OPERACIONAL                        —
PCFRETE         VLKGFRETE5 NUMBER(12,2)                                               VALOR FRETE POR KG            OPERACIONAL                        —
PCFRETE         VLKGFRETE6 NUMBER(12,2)                                               VALOR FRETE POR KG            OPERACIONAL                        —
PCFRETE         VLKGFRETE7 NUMBER(12,2)                                               VALOR FRETE POR KG            OPERACIONAL                        —
PCFRETE         VLKGFRETE8 NUMBER(12,2)                                               VALOR FRETE POR KG            OPERACIONAL                        —
PCFRETE         VLKGFRETE9 NUMBER(12,2)                                               VALOR FRETE POR KG            OPERACIONAL                        —
PCFRETE        VLKGFRETE10 NUMBER(12,2)                                               VALOR FRETE POR KG            OPERACIONAL                        —
PCFRETE          CODFILIAL  VARCHAR2(2)                                                 CÓDIGO DA FILIAL            OPERACIONAL                        —
PCFRETE        COLUNAFRETE  VARCHAR2(2)                                                  COLUNA DO FRETE            OPERACIONAL                        —
PCFRETE        KMDISTANCIA  NUMBER(8,0)                           KM da distância entre origem e destino            OPERACIONAL                        —
PCFRETE  APLICAROUTRASDESP  VARCHAR2(1) Aplicar o frete automático no valor do frete ou outras despesas.            OPERACIONAL                        —
PCFRETE          VLFRETENF NUMBER(12,4)                                                Valor nota fiscal            OPERACIONAL                        —
PCFRETE       VLTAXACOLETA NUMBER(12,2)                                 Valor da taxa de coleta do frete            OPERACIONAL                        —
PCFRETE             TIPOFJ  VARCHAR2(1)                             Tipo do cliente (físico ou jurídico)            OPERACIONAL                        —
PCFRETE   VLMINIMOCOBFRETE NUMBER(12,2)                                                     NUMBER(12,2)            OPERACIONAL                        —
PCFRETE    VLMINIMOENTREGA NUMBER(12,2)                                                     NUMBER(12,2)            OPERACIONAL                        —
PCFRETE         DTMXSALTER         DATE                                                              Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*