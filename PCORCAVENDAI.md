# 📊 Tabela: PCORCAVENDAI

### Estrutura de Colunas e Restrições

      Tabela                   Coluna  Tipo/Tamanho                                                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCORCAVENDAI                  NUMORCA  NUMBER(10,0)                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCORCAVENDAI                     DATA          DATE                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                   CODCLI   NUMBER(6,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                  CODPROD   NUMBER(6,0)                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCORCAVENDAI                  CODUSUR   NUMBER(4,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                       QT  NUMBER(20,6)                                                                 Quantidade do item no orçamento..            OPERACIONAL                        —
PCORCAVENDAI                   PVENDA  NUMBER(19,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                  PTABELA  NUMBER(19,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                   NUMCAR   NUMBER(8,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                  POSICAO   VARCHAR2(2)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                       ST  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               VLCUSTOFIN  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI              VLCUSTOREAL  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                   PERCOM   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                  PERDESC  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                  QTFALTA  NUMBER(20,6)                                                         Quantidade da falta do item no orçamento.            OPERACIONAL                        —
PCORCAVENDAI                   NUMSEQ  NUMBER(20,0)                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCORCAVENDAI                 TIPOPESO   VARCHAR2(1)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                PERCOMTAB   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               PERDESCTAB   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI       NUMEROETIQIMPRESSA   NUMBER(1,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                   REFCOR  VARCHAR2(20)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                   MARGEM  NUMBER(10,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               PERDESCAUX   NUMBER(5,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               PVENDABASE  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                    CODST   NUMBER(4,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                      IVA   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                ALIQICMS1   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                ALIQICMS2   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                    PAUTA   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI              PERCBASERED   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                VLDESCCOM  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               PERDESCCOM  NUMBER(12,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               PERDESCFIN  NUMBER(12,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                VLBONIFIC  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               PERBONIFIC  NUMBER(12,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                VLDESCFIN  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI              CUSTOFINEST  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI              PERFRETECMV   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI             VLDESCRODAPE  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI            PERCBASEREDST   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI       PERCBASEREDSTFONTE   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI              COMPLEMENTO  VARCHAR2(40)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                  PERCISS   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                    VLISS  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                  PERCIPI  NUMBER(12,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                    VLIPI  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI              CODAUXILIAR  NUMBER(20,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI              LOCALIZACAO  VARCHAR2(40)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI              CODPROMOCAO  VARCHAR2(10)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               PRAZOMEDIO   NUMBER(4,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI         VLDESCICMISENCAO  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                VLREPASSE  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI          CODFILIALRETIRA   VARCHAR2(2)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                PERCVENDA   NUMBER(5,2)                                                           Indica o percentual negociado na venda.            OPERACIONAL                        —
PCORCAVENDAI         VLDESCPISSUFRAMA  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                PORIGINAL  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI              VLCUSTOCONT  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               VLCUSTOREP  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI              PERDESCFLEX  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               VLDESCFLEX  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI             PERREDCOMISS  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI              VLREDCOMISS  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI         TIPODESCAPLICADO   VARCHAR2(2)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                 PBASERCA  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                PESOBRUTO   NUMBER(7,3)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               VLVERBACMV  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI           NUMVERBAREBCMV   NUMBER(6,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                PERCOMSUP   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI          PERREDCOMISSSUP  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI           VLREDCOMISSSUP  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                     QTCX  NUMBER(14,6)                                                                             Quantidade de caixas.            OPERACIONAL                        —
PCORCAVENDAI                  QTPECAS  NUMBER(14,6)                                                                              Quantidade de peças.            OPERACIONAL                        —
PCORCAVENDAI             PERDESCCUSTO   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                  TXVENDA   NUMBER(8,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                CODICMTAB   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI        PERDESCISENTOICMS   NUMBER(4,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               PERCOMPROF   NUMBER(6,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                ESCANIADO   NUMBER(4,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI            NUMSEQFORMULA  NUMBER(20,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               CODMAQUINA   NUMBER(4,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI           CHAVEPRINCIPAL  VARCHAR2(40)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               CODFORMULA  VARCHAR2(20)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI             CODPRODTINTA  VARCHAR2(40)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                  CODBASE  VARCHAR2(40)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI           VOLUMEDESEJADO  NUMBER(12,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI           SIGLAQUALIDADE  VARCHAR2(10)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI              ALTERNATIVO  VARCHAR2(10)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                  PVENDA1  NUMBER(18,6)              Valor do preço a vista, para realização de cálculo de comissão sobre preço a vista.             OPERACIONAL                        —
PCORCAVENDAI          PERCAGREGADORST   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               QTENTREGUE  NUMBER(16,3)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI            QTENTREGUEAUX  NUMBER(16,3)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI               QTIMEDIATA  NUMBER(16,3)                                                                   Quantidade de Entrega Imediata.            OPERACIONAL                        —
PCORCAVENDAI              QTPOSTERIOR  NUMBER(16,3)                                                                  Quantidade de Entrega Posterior.            OPERACIONAL                        —
PCORCAVENDAI               QTENTREGAR  NUMBER(16,3)                                                                        Quantidade a ser Entregue.            OPERACIONAL                        —
PCORCAVENDAI                QTRETIRA1  NUMBER(16,3)                                                     Quantidade a ser retirada na filial número 1.            OPERACIONAL                        —
PCORCAVENDAI                QTRETIRA2  NUMBER(16,3)                                                     Quantidade a ser retirada na filial número 2.            OPERACIONAL                        —
PCORCAVENDAI                QTRETIRA3  NUMBER(16,3)                                                     Quantidade a ser retirada na filial número 3.            OPERACIONAL                        —
PCORCAVENDAI    PRODDESCRICAOCONTRATO VARCHAR2(300)                                                              Indica a especificação do Contrato.             OPERACIONAL                        —
PCORCAVENDAI     GERAGNRE_CNPJCLIENTE   VARCHAR2(1)                                             Campo para definir se a GNRE será paga pelo cliente.             OPERACIONAL                        —
PCORCAVENDAI           VLDIFALIQUOTAS  NUMBER(18,6)                                                                  Valor da diferença de aliquotas.            OPERACIONAL                        —
PCORCAVENDAI         BASEDIFALIQUOTAS  NUMBER(18,6)                                                                Base da diferença entre alíquotas.            OPERACIONAL                        —
PCORCAVENDAI         PERCDIFALIQUOTAS   NUMBER(8,4)                                                            Percentual de diferença de tributação.            OPERACIONAL                        —
PCORCAVENDAI              TIPOENTREGA   VARCHAR2(2)                     Indica o tipo de entrega do Produto. (RP-Retira posterior/EN-Entrega Normal.             OPERACIONAL                        —
PCORCAVENDAI           PVENDAANTERIOR  NUMBER(18,6)                                                                Indica o preço de venda anterior.             OPERACIONAL                        —
PCORCAVENDAI          PERDESCPOLITICA   NUMBER(8,2)                                                        Indica o percentual de desconto política.             OPERACIONAL                        —
PCORCAVENDAI           VLDESCCUSTOCMV  NUMBER(12,4)                                                                        Valor desconto custo CMV.             OPERACIONAL                        —
PCORCAVENDAI            VLDESCSUFRAMA  NUMBER(18,6)                                                                          Valor desconto suframa.             OPERACIONAL                        —
PCORCAVENDAI            STCLIENTEGNRE  NUMBER(18,6)                                                                           Valor ST cliente GNRE.             OPERACIONAL                        —
PCORCAVENDAI                   BRINDE   VARCHAR2(1)                                                                                  Item de brinde.             OPERACIONAL                        —
PCORCAVENDAI                 BASEICST  NUMBER(18,6)                                                                              Base de cálculo ST.             OPERACIONAL                        —
PCORCAVENDAI              LETRACOMISS   VARCHAR2(2)                                                             Letra de comissão por lucratividade.             OPERACIONAL                        —
PCORCAVENDAI               EANCODPROD  NUMBER(14,0)                                                                     Código EAN item do contrato.             OPERACIONAL                        —
PCORCAVENDAI            VLVERBACMVCLI  NUMBER(18,6)                                                                      Valor verba CMV do cliente.             OPERACIONAL                        —
PCORCAVENDAI                EXPORTADO   VARCHAR2(1)                                            STATUS DO REGISTRO, INDICA SE O REGISTRO FOI EXPORTADO            OPERACIONAL                        —
PCORCAVENDAI             DTEXPORTACAO          DATE                                                                   Data de exportação do orçamento            OPERACIONAL                        —
PCORCAVENDAI      POLITICAPRIORITARIA   VARCHAR2(1)                                                  Indica que a política de desconto é prioritária.            OPERACIONAL                        —
PCORCAVENDAI                QTUNITEMB  NUMBER(18,6)                                                         Indica a quantidade uitaria da embalagem.            OPERACIONAL                        —
PCORCAVENDAI              TRUNCARITEM   VARCHAR2(1)                                                          Indica se trunca o varlor total do item.            OPERACIONAL                        —
PCORCAVENDAI                  PERCOM2   NUMBER(8,4)                                                       Indica a comissão do primeiro profissional.            OPERACIONAL                        —
PCORCAVENDAI                  PERCOM3   NUMBER(8,4)                                                        Indica a comissão do segundo profissional.            OPERACIONAL                        —
PCORCAVENDAI                  PERCOM4   NUMBER(8,4)                                                       Indica a comissão do terceiro profissional.            OPERACIONAL                        —
PCORCAVENDAI                 TIPOMERC   VARCHAR2(2)                                                                               Tipo de Mercadoria.            OPERACIONAL                        —
PCORCAVENDAI              NUMSEQCESTA  NUMBER(20,0)                                                              Número de sequência da cesta básica.            OPERACIONAL                        —
PCORCAVENDAI              CODDESCONTO   NUMBER(8,0)                                                                   Código da política de desconto.            OPERACIONAL                        —
PCORCAVENDAI               FATORPRECO  NUMBER(20,8)                                                           Índice que se aplica ao preço de venda.            OPERACIONAL                        —
PCORCAVENDAI               PVENDAATAC  NUMBER(12,3)                                                                           Preço de Venda Atacado.            OPERACIONAL                        —
PCORCAVENDAI          QTMINIMAATACADO  NUMBER(18,6)                                                                     Quantidade Mínima de Atacado.            OPERACIONAL                        —
PCORCAVENDAI            PERCDESCQUANT   NUMBER(6,2)                                                            Percentual de Desconto por Quantidade.            OPERACIONAL                        —
PCORCAVENDAI        PERCDESC_POLITICA  NUMBER(10,4)                                                              Percentual por Política de Desconto.            OPERACIONAL                        —
PCORCAVENDAI                PRECOFIXO  NUMBER(18,6)                                                                                       Preço Fixo.            OPERACIONAL                        —
PCORCAVENDAI                 CODCOMBO   NUMBER(6,0)                                                                      Código da política de combo.            OPERACIONAL                        —
PCORCAVENDAI     VLREDPVENDASIMPLESNA  NUMBER(18,6)                                 Valor de redução no preço de venda para cliente Simples Nacional.            OPERACIONAL                        —
PCORCAVENDAI       VLREDCMVSIMPLESNAC  NUMBER(18,6)                                            Valor de redução no CMV para cliente Simples Nacional.            OPERACIONAL                        —
PCORCAVENDAI            CODOFERTAORIG   NUMBER(6,0)                                                                                  Codigo da oferta            OPERACIONAL                        —
PCORCAVENDAI               STPBASERCA  NUMBER(18,6)                                                            Valor de ST relativo ao preço base RCA            OPERACIONAL                        —
PCORCAVENDAI                STPTABELA  NUMBER(18,6)                                                           Valor de ST relativo ao preço de tabela            OPERACIONAL                        —
PCORCAVENDAI         GRUPOFATURAMENTO   VARCHAR2(1)                                                                                 Grupo Faturamento            OPERACIONAL                        —
PCORCAVENDAI                DTENTREGA          DATE                                                                           Data de entrega do item            OPERACIONAL                        —
PCORCAVENDAI              RP_IMEDIATA   VARCHAR2(1)                                                                                  Retira posterior            OPERACIONAL                        —
PCORCAVENDAI       NUMSEQITEMCONTRATO   NUMBER(6,0)                                                           Número da Sequência do Item no Contrato            OPERACIONAL                        —
PCORCAVENDAI                 NUMLISTA   NUMBER(6,0)                                                                       Número da Lista de Presente            OPERACIONAL                        —
PCORCAVENDAI         PERDESCNEGOCIADO  NUMBER(18,6)                                                                Percentudal de desconto negociado.            OPERACIONAL                        —
PCORCAVENDAI          FORMANEGOCIACAO   VARCHAR2(1)                                                                              Forma de negociação.            OPERACIONAL                        —
PCORCAVENDAI            PERDESCAVISTA  NUMBER(18,6)                                                                   Percentual de desconta à vista.            OPERACIONAL                        —
PCORCAVENDAI      NEGOCIACAOPOSTERIOR   VARCHAR2(1)                                                                             Negociação Posterior.            OPERACIONAL                        —
PCORCAVENDAI    CODEMITENTEITEMPEDIDO   NUMBER(8,0)                                                                         Código emite item pedido.            OPERACIONAL                        —
PCORCAVENDAI             CODPRECOFIXO  NUMBER(18,6)                                                                                Código preço fixo.            OPERACIONAL                        —
PCORCAVENDAI           VLACRESFRETEKG  NUMBER(12,6)                                                                    Valor de acréscimo Frete (kG).            OPERACIONAL                        —
PCORCAVENDAI             STATUSSUCATA   NUMBER(1,0)                                                                                    Status Sucata.            OPERACIONAL                        —
PCORCAVENDAI              NUMORCAORIG  NUMBER(10,0)                                                                       Número orçamento de origem.            OPERACIONAL                        —
PCORCAVENDAI             NUMFICHAORIG  NUMBER(10,0)                                                                        Número da ficha de origem.            OPERACIONAL                        —
PCORCAVENDAI                MATRICULA   NUMBER(8,0)                                                                                        Matrícula.            OPERACIONAL                        —
PCORCAVENDAI               DTULTALTER          DATE                                                                            Data última alteração.            OPERACIONAL                        —
PCORCAVENDAI                  NUMLOTE  VARCHAR2(15)                                                                                   Número do lote.            OPERACIONAL                        —
PCORCAVENDAI               OBSERVACAO VARCHAR2(300)                                                                      Observação de Item da Ficha.            OPERACIONAL                        —
PCORCAVENDAI                  BAIXADO   VARCHAR2(1)                                                          Estado do orçamento como baixado ou não.            OPERACIONAL                        —
PCORCAVENDAI             PERDESCPAUTA  NUMBER(18,6)                                         Percentual de desconto utilizado para produtos com pauta.            OPERACIONAL                        —
PCORCAVENDAI                 ORIGEMST   VARCHAR2(1)                                                                           Origem do cálculo de ST            OPERACIONAL                        —
PCORCAVENDAI                  UNIDADE   VARCHAR2(2)                                                                       Unidade da fórmula de tinta            OPERACIONAL                        —
PCORCAVENDAI                 AMBIENTE  VARCHAR2(50)                                                                                  Nome do Ambiente            OPERACIONAL                        —
PCORCAVENDAI        TAXACASOMOEDAREAL  NUMBER(12,6)                                                          Taxa caso a moeda escolhida seja o real.            OPERACIONAL                        —
PCORCAVENDAI       CODMOEDAESTRAGEIRA   NUMBER(6,0)                                             Guarda código da moeda estrageira no momento da venda            OPERACIONAL                        —
PCORCAVENDAI       VLRMOEDAESTRAGEIRA  NUMBER(18,6)                                          Guarda valor da conversão do real para moeda extrangeira            OPERACIONAL                        —
PCORCAVENDAI        QTDIASENTREGAITEM   NUMBER(4,0)                                                  Qtde de dias para entregar o produto sem estoque            OPERACIONAL                        —
PCORCAVENDAI       IMPRIMERESTAURANTE   VARCHAR2(1)                                                           Embalagem permite impressão restaurante            OPERACIONAL                        —
PCORCAVENDAI      IMPRESSORESTAURANTE   VARCHAR2(1)                                                                       Status de impressão do item            OPERACIONAL                        —
PCORCAVENDAI                   CODIMP  NUMBER(10,0)                                                                              Código da Impressora            OPERACIONAL                        —
PCORCAVENDAI          NUMSEQIMPRESSAO   NUMBER(6,0)                                                                            Sequência de impressão            OPERACIONAL                        —
PCORCAVENDAI              NUMITEMORCA   NUMBER(6,0)                                                                    Número item orçamento cliente.            OPERACIONAL                        —
PCORCAVENDAI      VLACRESCCOMPLEMENTO  NUMBER(18,6)                                                                Valor de acréscimo do complemento.            OPERACIONAL                        —
PCORCAVENDAI           PERCREDALIQIPI  NUMBER(18,6)                                                                   % de Redução da Alíquota de IPI            OPERACIONAL                        —
PCORCAVENDAI             CODPRODCESTA   NUMBER(6,0)                                                                Código do produto cesta Kit Aberto            OPERACIONAL                        —
PCORCAVENDAI   CODINDICEMULTIPLICADOR   NUMBER(6,0)                                                            código indice multiplicador de serviço            OPERACIONAL                        —
PCORCAVENDAI                PVENDALIQ  NUMBER(18,6)                                                                                     preço líquido            OPERACIONAL                        —
PCORCAVENDAI           VLBASEPARTDEST  NUMBER(18,6)                                                         Valor da base de cálculo na UF de destino            OPERACIONAL                        —
PCORCAVENDAI                  ALIQFCP  NUMBER(18,6)                                                       Aliquota de FCP(Fundo de combate à pobreza)            OPERACIONAL                        —
PCORCAVENDAI          ALIQINTERNADEST  NUMBER(18,6)                                                        Aliquota de ]ICMS interna na UF de destino            OPERACIONAL                        —
PCORCAVENDAI                VLFCPPART  NUMBER(18,6)                                                                                   Valor do FUNCEP            OPERACIONAL                        —
PCORCAVENDAI           VLICMSPARTDEST  NUMBER(18,6)                                                     Valor do ICMS interestadual para a UF destino            OPERACIONAL                        —
PCORCAVENDAI               VLICMSPART  NUMBER(18,6)         Valor de ICMS de partilha(valor que deverá ser utilizado para acrescer o valor do produto            OPERACIONAL                        —
PCORCAVENDAI             PERCPROVPART   NUMBER(5,2)                                                         Percentual provisório de partilha de ICMS            OPERACIONAL                        —
PCORCAVENDAI        VLICMSDIFALIQPART  NUMBER(22,6)                                      Valor de ICMS do diferencial de aliquota da partilha de ICMS            OPERACIONAL                        —
PCORCAVENDAI          PERCBASEREDPART   NUMBER(5,2)                                                 Redução aplicada na base de Partilha no orçamento            OPERACIONAL                        —
PCORCAVENDAI            VLICMSPARTREM  NUMBER(18,6)                                                       Valor do ICMS de partilha para UF remetente            OPERACIONAL                        —
PCORCAVENDAI        ALIQINTERORIGPART  NUMBER(18,6)                                                                 Aliquota de  ICMS da UF de origem            OPERACIONAL                        —
PCORCAVENDAI             VLIPIPTABELA  NUMBER(18,6)                                                          Valor de IPI relativo ao preço de tabela            OPERACIONAL                        —
PCORCAVENDAI            VLIPIPBASERCA  NUMBER(18,6)                                                           Valor de IPI relativo ao preço base RCA            OPERACIONAL                        —
PCORCAVENDAI        VLICMSPARTPTABELA  NUMBER(18,6)                                                   Valor ICMS Partilha relativo ao preço de tabela            OPERACIONAL                        —
PCORCAVENDAI       VLICMSPARTPBASERCA  NUMBER(18,6)                                                    Valor ICMS Partilha relativo ao preço base RCA            OPERACIONAL                        —
PCORCAVENDAI               NUMITEMPED  NUMBER(10,0)                                                                       Número do Item no XML da NF            OPERACIONAL                        —
PCORCAVENDAI                  BONIFIC   VARCHAR2(1)                                                                  Identificação do item bonificado            OPERACIONAL                        —
PCORCAVENDAI                     OBS1 VARCHAR2(400)                                                                                      Observação 1            OPERACIONAL                        —
PCORCAVENDAI                     OBS2 VARCHAR2(400)                                                                                      Observação 2            OPERACIONAL                        —
PCORCAVENDAI                 PBONIFIC  NUMBER(18,6)                                                                          Valor do item bonificado            OPERACIONAL                        —
PCORCAVENDAI               ROTINALANC  VARCHAR2(48)                                                                Última rotina que alterou a tabela            OPERACIONAL                        —
PCORCAVENDAI    CODMOTIVONAOATENDPROD   NUMBER(3,0)                                          CÓDIGO DO MOTIVO DO NÃO ATENDIMENTO DO ITEM DO ORÇAMENTO            OPERACIONAL                        —
PCORCAVENDAI              PERCDESCPIS  NUMBER(12,4)                                                                                 Indica o % de pis            OPERACIONAL                        —
PCORCAVENDAI         VLDESCREDUCAOPIS  NUMBER(24,6)                                               indica o valor de desconto de PIS aplicado na venda            OPERACIONAL                        —
PCORCAVENDAI           PERCDESCCOFINS  NUMBER(12,4)                                                                              Indica o % de COFINS            OPERACIONAL                        —
PCORCAVENDAI      VLDESCREDUCAOCOFINS  NUMBER(24,6)                                            Indica o valor de desconto de COFINS aplicado na venda            OPERACIONAL                        —
PCORCAVENDAI    CODFIGVENDATRIANGULAR   NUMBER(4,0)                                        Define o código da figura tributaria para venda triangular            OPERACIONAL                        —
PCORCAVENDAI                CODFISCAL   NUMBER(8,0)                                                                Define o CFOP do item no orçamento            OPERACIONAL                        —
PCORCAVENDAI                SITTRIBUT   VARCHAR2(3)                                                                 Define o CST do item no orçamento            OPERACIONAL                        —
PCORCAVENDAI    VERSAOSERVICOPARTILHA  VARCHAR2(10)                                                                Versão do servido de ICMS Partilha            OPERACIONAL                        —
PCORCAVENDAI             VLTOTSERVICO  NUMBER(22,6)                                                    VALOR TOTAL DO SERVIÇO DO PRODUTO NO ORÇAMENTO            OPERACIONAL                        —
PCORCAVENDAI           PRODUZIR_TINTA   VARCHAR2(1)                                                                         Produzir Tinta Manipulada            OPERACIONAL                        —
PCORCAVENDAI                 PROMOCAO   VARCHAR2(1)                                                                                          Promoção            OPERACIONAL                        —
PCORCAVENDAI DESCONSIDERARDESCATACADO   VARCHAR2(1)                                                         Desconsiderar item no calculo de atacado.            OPERACIONAL                        —
PCORCAVENDAI     CODDESCONTOSIMULADOR   NUMBER(8,0)                                                  Indica o código do desconto de simulador no item            OPERACIONAL                        —
PCORCAVENDAI            DTENTREGAMESA          DATE                                                                           Data de entrega da mesa            OPERACIONAL                        —
PCORCAVENDAI       CODFUNCENTREGAMESA   NUMBER(8,0)                                                                    funcionário de entrega da mesa            OPERACIONAL                        —
PCORCAVENDAI        PRODIMPORTADOPEPS   VARCHAR2(1)                                                                            Produto Importado PEPS            OPERACIONAL                        —
PCORCAVENDAI          NUMTRANSENTPEPS  NUMBER(10,0)                                                                         Transação de Entrada PEPS            OPERACIONAL                        —
PCORCAVENDAI        PTABELAFABRICAZFM  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI                  SERVIMP  NUMBER(10,0)                                                                   Código do Servidor de impressão            OPERACIONAL                        —
PCORCAVENDAI             ORIGMERCTRIB   VARCHAR2(1)                                Código de origem da mercadoria para geração da situação tributária            OPERACIONAL                        —
PCORCAVENDAI            CODIMPSERVIMP  NUMBER(10,0)                                                                   Código do Servidor de impressão            OPERACIONAL                        —
PCORCAVENDAI         DTENVIOSERVCARGA          DATE                                                            Data de envio para o servidor de carga            OPERACIONAL                        —
PCORCAVENDAI             DESCRICAOPAF VARCHAR2(200)                                                                      Descrição de impressão Cupom            OPERACIONAL                        —
PCORCAVENDAI                   MD5PAF VARCHAR2(200)                                                                 Assinatura MD5 do registro do PAF            OPERACIONAL                        —
PCORCAVENDAI            VLBASEFCPICMS  NUMBER(18,6)                                            Valor da base de calculo do Fundo de Combate a Pobreza            OPERACIONAL                        —
PCORCAVENDAI              VLBASEFCPST  NUMBER(18,6)                                         Valor de base de calculo do Fundo de Combate a Pobreza ST            OPERACIONAL                        —
PCORCAVENDAI             VLBCFCPSTRET  NUMBER(18,6)                                       Valor da base de calculo do FCP retido anteriormente por ST            OPERACIONAL                        —
PCORCAVENDAI              PERFCPSTRET  NUMBER(12,4)                                Percentual do FCP retido anteriormente por Substituição Tributaria            OPERACIONAL                        —
PCORCAVENDAI               VLFCPSTRET  NUMBER(18,6)                                                   Valor do FCP retido por Substituição Tributária            OPERACIONAL                        —
PCORCAVENDAI                 PERFCPSN  NUMBER(12,4)                                        Aliquota aplicável de cálculo do crédito(SIMPLES NACIONAL)            OPERACIONAL                        —
PCORCAVENDAI          VLCREDFCPICMSSN  NUMBER(18,6) Valor crédito do ICMS que pode ser aproveitado nos termos do art. 23 da LC 123 (SIMPLES NACIONAL)            OPERACIONAL                        —
PCORCAVENDAI                   VLFECP  NUMBER(18,6)                                                                                       Valor Fecp.            OPERACIONAL                        —
PCORCAVENDAI        VLACRESCIMOFUNCEP  NUMBER(18,6)                                                                            Valor Acrescimo FUNCEP            OPERACIONAL                        —
PCORCAVENDAI       PERACRESCIMOFUNCEP  NUMBER(12,4)                                                                       Percentual Acrescimo FUNCEP            OPERACIONAL                        —
PCORCAVENDAI             ALIQICMSFECP  NUMBER(12,4)                                                                            Alíquota de ICMS Fecp.            OPERACIONAL                        —
PCORCAVENDAI     UTILIZOUMOTORCALCULO   VARCHAR2(1)                                Indica se utilizou motor de calculo para calcular o preço de venda            OPERACIONAL                        —
PCORCAVENDAI                   CODECF   VARCHAR2(6)                                                                                  Aliquotas da ECF            OPERACIONAL                        —
PCORCAVENDAI        BAIXAQTFRENTELOJA   VARCHAR2(1)                                                Identifica baixa de estoque na loja ou no deposito            OPERACIONAL                        —
PCORCAVENDAI         NUMVERBACAMPANHA   NUMBER(8,0)                                                                Nr. da verba atribuída a campanha.            OPERACIONAL                        —
PCORCAVENDAI           PERCCUSTFORNEC  NUMBER(12,4)                                                              Percentual custeado pelo fornecedor.            OPERACIONAL                        —
PCORCAVENDAI             VLCUSTFORNEC  NUMBER(18,6)                                                          Valor unitário custeado pelo fornecedor.            OPERACIONAL                        —
PCORCAVENDAI             VLOUTRASDESP  NUMBER(18,6)                                                                                Acréscimos no item            OPERACIONAL                        —
PCORCAVENDAI           VLACRESCRODAPE  NUMBER(18,6)                                                                              Acréscimos no rodapé            OPERACIONAL                        —
PCORCAVENDAI      CODIGOINTEGRACAOWMS  VARCHAR2(15)                                                             Lote da Promoção para indução do lote            OPERACIONAL                        —
PCORCAVENDAI       NUMLOTEPROMOCAOMED  VARCHAR2(20)                                                                       Código da integração do WMS            OPERACIONAL                        —
PCORCAVENDAI              CODDEPOSITO  NUMBER(10,0)                                    Código do depósito informado para o orçamento durante a venda.            OPERACIONAL                        —
PCORCAVENDAI           CODPROMOCAOMED   NUMBER(9,0)                                                                Código da Promoção de Medicamentos            OPERACIONAL                        —
PCORCAVENDAI                NUMPEDCLI  VARCHAR2(15)                                                                       Número do pedido do cliente            OPERACIONAL                        —
PCORCAVENDAI              CODCONTRATO   NUMBER(6,0)                                                                      Código do contrato utilizado            OPERACIONAL                        —
PCORCAVENDAI     VLDESCCMVPROMOCAOMED  NUMBER(18,6)                                                                        Vl. Verba Fornec. Promocao            OPERACIONAL                        —
PCORCAVENDAI          BCSTRETANTERIOR  NUMBER(18,6)                                                     Base de calculo do ST recolhido anteriormente            OPERACIONAL                        —
PCORCAVENDAI VLICMSSUBSTITUTOANTERIOR  NUMBER(18,6)                                                  Valor do ICMS substituto recolhido anteriormente            OPERACIONAL                        —
PCORCAVENDAI      VLICMSSTRETANTERIOR  NUMBER(18,6)                                                               Valor do ST recolhido anteriormente            OPERACIONAL                        —
PCORCAVENDAI          PMPFMEDICAMENTO  NUMBER(18,6)                                                                                  PMPF Medicamento            OPERACIONAL                        —
PCORCAVENDAI               QBCMONORET  NUMBER(18,6)                                                                                     Base mono ret            OPERACIONAL                        —
PCORCAVENDAI             ADREMICMSRET  NUMBER(18,6)                                                                                      Rem ICMS RET            OPERACIONAL                        —
PCORCAVENDAI             VICMSMONORET  NUMBER(18,6)                                                                               Valor ICMS Mono ret            OPERACIONAL                        —
PCORCAVENDAI            VLIPISUSPENSO  NUMBER(18,6)                                                                             Valor de IPI Suspenso            OPERACIONAL                        —
PCORCAVENDAI             VLIISUSPENSO  NUMBER(18,6)                                                                              Valor de II Suspenso            OPERACIONAL                        —
PCORCAVENDAI           QTCOMBOVIRTUAL  NUMBER(12,4)                                             Quantidade de Combo Utilizado da Campanha de Desconto            OPERACIONAL                        —
PCORCAVENDAI       PERDESCMAXCAMPANHA  NUMBER(18,6)                                                           Percentual máximo da política utilizada            OPERACIONAL                        —
PCORCAVENDAI          PERDESCCAMPANHA  NUMBER(18,6)                                                                 Percentual informado pelo usuário            OPERACIONAL                        —
PCORCAVENDAI            PBASECAMPANHA  NUMBER(18,6)                                        Preço de venda aplicado caso não houvesse nenhuma política            OPERACIONAL                        —
PCORCAVENDAI        PRECOFIXOCAMPANHA  NUMBER(18,6)                        Preço de venda partindo da política da 357, sem outra política de desconto            OPERACIONAL                        —
PCORCAVENDAI                  ALIQCBS NUMBER(23,10)                                                              Aliquota para calculo do valor CBS\t            OPERACIONAL                        —
PCORCAVENDAI                  ALIQIBS NUMBER(23,10)                                                                Aliquota para calculo do valor IBS            OPERACIONAL                        —
PCORCAVENDAI                   ALIQIS NUMBER(23,10)                                                                 Aliquota para calculo do valor IS            OPERACIONAL                        —
PCORCAVENDAI                  BASECBS NUMBER(23,10)                                                              Valor base para calculo do valor CBS            OPERACIONAL                        —
PCORCAVENDAI                  BASEIBS NUMBER(23,10)                                                              Valor base para calculo do valor IBS            OPERACIONAL                        —
PCORCAVENDAI                   BASEIS NUMBER(23,10)                                                               Valor base para calculo do valor IS            OPERACIONAL                        —
PCORCAVENDAI                    VLCBS NUMBER(23,10)                                                                              Valor do imposto CBS            OPERACIONAL                        —
PCORCAVENDAI                    VLIBS NUMBER(23,10)                                                                              Valor do imposto IBS            OPERACIONAL                        —
PCORCAVENDAI                     VLIS NUMBER(23,10)                                                                               Valor do imposto IS            OPERACIONAL                        —
PCORCAVENDAI                   CODCBS  NUMBER(10,0)                                        Código da tributação do imposto CBS na tabela PCTRIBUTACAO            OPERACIONAL                        —
PCORCAVENDAI                   CODIBS  NUMBER(10,0)                                        Código da tributação do imposto IBS na tabela PCTRIBUTACAO            OPERACIONAL                        —
PCORCAVENDAI                    CODIS  NUMBER(10,0)                                         Código da tributação do imposto IS na tabela PCTRIBUTACAO            OPERACIONAL                        —
PCORCAVENDAI             VLCBSPTABELA NUMBER(23,10)                                                  Valor do imposto CBS aplicado no preço de tabela            OPERACIONAL                        —
PCORCAVENDAI             VLIBSPTABELA NUMBER(23,10)                                                  Valor do imposto IBS aplicado no preço de tabela            OPERACIONAL                        —
PCORCAVENDAI              VLISPTABELA NUMBER(23,10)                                                   Valor do imposto IS aplicado no preço de tabela            OPERACIONAL                        —
PCORCAVENDAI            VLCBSPBASERCA NUMBER(23,10)                                                Valor do imposto CBS aplicado no preço base do RCA            OPERACIONAL                        —
PCORCAVENDAI            VLIBSPBASERCA NUMBER(23,10)                                                Valor do imposto IBS aplicado no preço base do RCA            OPERACIONAL                        —
PCORCAVENDAI             VLISPBASERCA NUMBER(23,10)                                                 Valor do imposto IS aplicado no preço base do RCA            OPERACIONAL                        —
PCORCAVENDAI                   NUMCCF   NUMBER(8,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAI   CPFRESPTECNICOAGRIGOLA  VARCHAR2(11)                                                                  CPF Responsável Técnico Agrícola            OPERACIONAL                        —
PCORCAVENDAI   NUMRECEITUARIOAGRICOLA  VARCHAR2(30)                                                                       Número Receituário Agrícola            OPERACIONAL                        —
PCORCAVENDAI   CPFRESPTECNICOAGRICOLA  VARCHAR2(11)                                                                  CPF Responsável Técnico Agrícola            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*