# 📊 Tabela: PCPEDIFV

### Estrutura de Colunas e Restrições

  Tabela                    Coluna   Tipo/Tamanho                                                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPEDIFV                 NUMPEDRCA   NUMBER(10,0)                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPEDIFV                    CGCCLI   VARCHAR2(18)                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPEDIFV                   CODUSUR    NUMBER(4,0)                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPEDIFV         DTABERTURAPEDPALM           DATE                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPEDIFV                   CODPROD    NUMBER(6,0)                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPEDIFV                        QT   NUMBER(20,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCPEDIFV                    PVENDA   NUMBER(18,6)                                                                           Descricao coluna PVENDA            OPERACIONAL                        —
PCPEDIFV               CODAUXILIAR   NUMBER(20,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCPEDIFV                    NUMSEQ   NUMBER(20,0)                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPEDIFV           CODFILIALRETIRA    VARCHAR2(2)                                                                                               Sem descrição            OPERACIONAL                        —
PCPEDIFV               QT_FATURADA   NUMBER(20,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCPEDIFV             OBSERVACAO_PC VARCHAR2(4000)                                                                                               Sem descrição            OPERACIONAL                        —
PCPEDIFV                DTINCLUSAO           DATE                                                                      Data de Inclusão no registro            OPERACIONAL                        —
PCPEDIFV             UNIDADE_FRIOS    VARCHAR2(2)                                                           Determina o tipo de unidade para frios.            OPERACIONAL                        —
PCPEDIFV                   BONIFIC    VARCHAR2(1)                       Serve para o palm enviar para a package a informação se o item é bonificado            OPERACIONAL                        —
PCPEDIFV                  CODCOMBO   NUMBER(10,0)                                                                          Informar código do combo            OPERACIONAL                        —
PCPEDIFV       POLITICAPRIORITARIA    VARCHAR2(1)                                         Informar se item utiliza politica de desconto prioritaria            OPERACIONAL                        —
PCPEDIFV               DTALTERACAO           DATE                                                                     Data de Alteração no registro            OPERACIONAL                        —
PCPEDIFV               PERCDESCEDI   NUMBER(18,6)                                                           Percentual de Desconto enviado pelo EDI            OPERACIONAL                        —
PCPEDIFV         CODMOTIVONAOATEND    NUMBER(3,0)                                                               Código do Motivo de Não Atendimento            OPERACIONAL                        —
PCPEDIFV             PERDESCBOLETO   NUMBER(12,4)                                                                  Percentual de Desconto do Boleto            OPERACIONAL                        —
PCPEDIFV                 CODPRODOL   VARCHAR2(20)                                                                           Código do Produto no OL            OPERACIONAL                        —
PCPEDIFV                     CORTE    VARCHAR2(1)                                                    Informa se teve corte ou não no item do pedido            OPERACIONAL                        —
PCPEDIFV                  SUGESTAO    VARCHAR2(1)                                                           Informa se o item foi sugestão de venda            OPERACIONAL                        —
PCPEDIFV               TIPOENTREGA    VARCHAR2(2)                                                              Tipo de entrega do item para venda 7            OPERACIONAL                        —
PCPEDIFV                    NUMPED   NUMBER(10,0)                                                                       Número do pedido no winthor            OPERACIONAL                        —
PCPEDIFV           RESTRICAOTRANSP    VARCHAR2(1)                                                         Indica o tipo de restrição de transporte.            OPERACIONAL                        —
PCPEDIFV                  TIPOTV11    VARCHAR2(1)                              Define se o produto será a enviar(E) ou recolher(R) nos pedidos TV11            OPERACIONAL                        —
PCPEDIFV                 VERSAOPKG   VARCHAR2(20)                                                          Versão da Package que Processou o Pedido            OPERACIONAL                        —
PCPEDIFV            VLBASEPARTDEST   NUMBER(18,6)                                                         Valor da base de calculo na Uf de destino            OPERACIONAL                        —
PCPEDIFV                   ALIQFCP   NUMBER(18,6)                                                      Aliquota de FCP (fundo de combate a pobreza)            OPERACIONAL                        —
PCPEDIFV           ALIQINTERNADEST   NUMBER(18,6)                                                         Aliquota de ICMS interna na UF de destino            OPERACIONAL                        —
PCPEDIFV                 VLFCPPART   NUMBER(18,6)                                                                                   Valor do FUNCEP            OPERACIONAL                        —
PCPEDIFV            VLICMSPARTDEST   NUMBER(18,6)                                                     Valor do ICMS Interestadual para a UF Destino            OPERACIONAL                        —
PCPEDIFV                VLICMSPART   NUMBER(18,6)       Valor de ICMS de partilha (valor que deverá ser utilizado para acrescer o valor do produto)            OPERACIONAL                        —
PCPEDIFV              PERCPROVPART    NUMBER(5,2)                                                         Percentual provisório de partilha de ICMS            OPERACIONAL                        —
PCPEDIFV         VLICMSDIFALIQPART   NUMBER(22,6)                                      Valor de ICMS do diferencial de aliquota da partilha de ICMS            OPERACIONAL                        —
PCPEDIFV           PERCBASEREDPART    NUMBER(5,2)                                                              Redução aplicada na base de Partilha            OPERACIONAL                        —
PCPEDIFV             VLICMSPARTREM   NUMBER(18,6)                                                       Valor do ICMS de partilha para UF remetente            OPERACIONAL                        —
PCPEDIFV         ALIQINTERORIGPART   NUMBER(18,6)                                                                 Aliquota de  ICMS da UF de origem            OPERACIONAL                        —
PCPEDIFV          USAUNIDADEMASTER    VARCHAR2(1)                          Indica se a quantidade do produto deve ser múltipla da quantidade master            OPERACIONAL                        —
PCPEDIFV      CODDESCONTOSIMULADOR    NUMBER(8,0)                                                                   Código de simulador do desconto            OPERACIONAL                        —
PCPEDIFV          DEVOLUCAOCARCACA    VARCHAR2(1)                                       Define se o produto irá ser com devolução de carcaça ou não            OPERACIONAL                        —
PCPEDIFV             VLDESCCARCACA   NUMBER(18,6)                                                             Contém o valor do desconto de carcaça            OPERACIONAL                        —
PCPEDIFV                 TIPOCOMBO    VARCHAR2(1)                            Identifica se o compo 'A - Ativando campanha ' ou 'C - Combo Contínuo'            OPERACIONAL                        —
PCPEDIFV MOVIMENTACONTACORRENTERCA    VARCHAR2(1)                                            Identifica se irá movimentar conta corrente RCA ou não            OPERACIONAL                        —
PCPEDIFV             VLBASEFCPICMS   NUMBER(18,6)                                            Valor da base de calculo do Fundo de Combate a Pobreza            OPERACIONAL                        —
PCPEDIFV               VLBASEFCPST   NUMBER(18,6)                                         Valor de base de calculo do Fundo de Combate a Pobreza ST            OPERACIONAL                        —
PCPEDIFV              VLBCFCPSTRET   NUMBER(18,6)                                       Valor da base de calculo do FCP retido anteriormente por ST            OPERACIONAL                        —
PCPEDIFV               PERFCPSTRET   NUMBER(12,4)                                Percentual do FCP retido anteriormente por Substituição Tributaria            OPERACIONAL                        —
PCPEDIFV                VLFCPSTRET   NUMBER(18,6)                                                   Valor do FCP retido por Substituição Tributária            OPERACIONAL                        —
PCPEDIFV                  PERFCPSN   NUMBER(12,4)                                        Aliquota aplicável de cálculo do crédito(SIMPLES NACIONAL)            OPERACIONAL                        —
PCPEDIFV           VLCREDFCPICMSSN   NUMBER(18,6) Valor crédito do ICMS que pode ser aproveitado nos termos do art. 23 da LC 123 (SIMPLES NACIONAL)            OPERACIONAL                        —
PCPEDIFV                    VLFECP   NUMBER(18,6)                                                                                       Valor Fecp.            OPERACIONAL                        —
PCPEDIFV         VLACRESCIMOFUNCEP   NUMBER(18,6)                                                                            Valor Acrescimo FUNCEP            OPERACIONAL                        —
PCPEDIFV        PERACRESCIMOFUNCEP   NUMBER(12,4)                                                                       Percentual Acrescimo FUNCEP            OPERACIONAL                        —
PCPEDIFV              ALIQICMSFECP   NUMBER(12,4)                                                                            Alíquota de ICMS Fecp.            OPERACIONAL                        —
PCPEDIFV              PERREDCOMISS   NUMBER(18,6)                                                                       Aplicar Redução de Comissão            OPERACIONAL                        —
PCPEDIFV                 NUMPEDCLI   NUMBER(10,0)                                             Indica o número do pedido original de comprar do item            OPERACIONAL                        —
PCPEDIFV                NUMITEMPED    NUMBER(8,0)                                                                     NÚMERO DO ITEM NO XML DA NOTA            OPERACIONAL                        —
PCPEDIFV               CODDESCONTO    NUMBER(8,0)                                                     Código da politica prioritária que será usada            OPERACIONAL                        —
PCPEDIFV            CODDESCONTOMED    NUMBER(8,0)                                           Código do desconto selecionado no pedido de venda farma            OPERACIONAL                        —
PCPEDIFV                 DTENTREGA           DATE                                                                                   Data de entrega            OPERACIONAL                        —
PCPEDIFV            RESPQUESTFRETE    VARCHAR2(1)                                                       Resposta do Questionamento do rateio frete.            OPERACIONAL                        —
PCPEDIFV               USACASHBACK    VARCHAR2(1)                                  Indica que o % informado PERDESCBOLETO é relacionado a CASHBACK.            OPERACIONAL                        —
PCPEDIFV                      IDFV   VARCHAR2(60)                                                Campo que identifica o pedido do força de vendas\t            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*