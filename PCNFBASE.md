# 📊 Tabela: PCNFBASE

### Estrutura de Colunas e Restrições

  Tabela                 Coluna  Tipo/Tamanho                                                                                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCNFBASE               ALIQUOTA   NUMBER(5,2)                                                                                                              Sem descrição            OPERACIONAL                        —
PCNFBASE                 VLBASE  NUMBER(12,2)                                                                                                              Sem descrição            OPERACIONAL                        —
PCNFBASE          NUMTRANSVENDA  NUMBER(10,0)                                                                                                              Sem descrição            OPERACIONAL                        —
PCNFBASE                 VLICMS  NUMBER(12,2)                                                                                                              Sem descrição            OPERACIONAL                        —
PCNFBASE            NUMTRANSENT  NUMBER(10,0)                                                                                                              Sem descrição            OPERACIONAL                        —
PCNFBASE                CODCONT  NUMBER(10,0)                                                                                                              Sem descrição            OPERACIONAL                        —
PCNFBASE              CODFISCAL   NUMBER(8,0)                                                                                                              Sem descrição            OPERACIONAL                        —
PCNFBASE               VLBASENF  NUMBER(12,2)                                                                                                              Sem descrição            OPERACIONAL                        —
PCNFBASE                   TIPO   VARCHAR2(1)                                                                                                              Sem descrição            OPERACIONAL                        —
PCNFBASE              VLISENTAS  NUMBER(12,2)                                                                                                              Sem descrição            OPERACIONAL                        —
PCNFBASE    DTEXPORTACAOSERVINT          DATE                                                                                                              Sem descrição            OPERACIONAL                        —
PCNFBASE       EXPORTADOSERVINT   VARCHAR2(1)                                                                                                              Sem descrição            OPERACIONAL                        —
PCNFBASE  DTIMPORTACAOSERVPRINC          DATE                                                                                                              Sem descrição            OPERACIONAL                        —
PCNFBASE     IMPORTADOSERVPRINC   VARCHAR2(1)                                                                                                              Sem descrição            OPERACIONAL                        —
PCNFBASE               VLMEXIVA  NUMBER(12,2)                             Valor de IVA informado para NFs de consumo/imobilizado (quando a NF não tem itens).             OPERACIONAL                        —
PCNFBASE    GERAICMSLIVROFISCAL   VARCHAR2(1)                                                                                                      Gera ICMS.             OPERACIONAL                        —
PCNFBASE       PERCREDICMSCUSTO   NUMBER(5,2)                                                           % de dedução do ICMS do frete FOB no cálculo do custo.            OPERACIONAL                        —
PCNFBASE             VLCONTABIL  NUMBER(12,2)                                                                    Valor Contábil para efeito de Cálculo do ICMS            OPERACIONAL                        —
PCNFBASE         VLICMSDIFERIDO  NUMBER(18,6)                                                                                          Valor do ICMS Diferido.            OPERACIONAL                        —
PCNFBASE                PERCISS   NUMBER(5,2)                                                                       Percentual de ISS de serviço de transporte            OPERACIONAL                        —
PCNFBASE              SITTRIBUT   VARCHAR2(3)                                                                   Código de Situação Tributária de Saída/Entrada            OPERACIONAL                        —
PCNFBASE      NUMTRANSPISCOFINS  NUMBER(10,0)                                                                               Número de transação de PIS/COFINS.            OPERACIONAL                        —
PCNFBASE           SITTRIBUTIPI   VARCHAR2(3)                                                                   Código de Situação Tributária de Saída/Entrada            OPERACIONAL                        —
PCNFBASE                ALIQFCP   NUMBER(5,2)                                                                     Aliquota de FCP (fundo de combate a pobreza)            OPERACIONAL                        —
PCNFBASE        ALIQINTERNADEST   NUMBER(5,2)                                                                        Aliquota de ICMS interna na UF de destino            OPERACIONAL                        —
PCNFBASE              VLFCPPART  NUMBER(18,6)                                                                                                  Valor do FUNCEP            OPERACIONAL                        —
PCNFBASE         VLICMSPARTDEST  NUMBER(18,6)                                                                    Valor do ICMS Interestadual para a UF Destino            OPERACIONAL                        —
PCNFBASE             VLICMSPART  NUMBER(18,6)                      Valor de ICMS de partilha (valor que deverá ser utilizado para acrescer o valor do produto)            OPERACIONAL                        —
PCNFBASE           PERCPROVPART   NUMBER(5,2)                                                                        Percentual provisório de partilha de ICMS            OPERACIONAL                        —
PCNFBASE      VLICMSDIFALIQPART  NUMBER(18,6)                                                     Valor de ICMS do diferencial de aliquota da partilha de ICMS            OPERACIONAL                        —
PCNFBASE        PERCBASEREDPART   NUMBER(5,2)                                                                             Redução aplicada na base de Partilha            OPERACIONAL                        —
PCNFBASE         VLBASEPARTDEST  NUMBER(18,6)                                                                        Valor da base de calculo na Uf de destino            OPERACIONAL                        —
PCNFBASE          VLICMSPARTREM  NUMBER(18,6)                                                                      Valor do ICMS de partilha para UF remetente            OPERACIONAL                        —
PCNFBASE      ALIQINTERORIGPART  NUMBER(18,6)                                                                                    Valor de ICMS da UF de origem            OPERACIONAL                        —
PCNFBASE            PERCREDCIMS   NUMBER(5,2)                                                                                      Porcentagem redução de icms            OPERACIONAL                        —
PCNFBASE       CODCONTACONTSPED VARCHAR2(255)                                                              Código da conta contábil que será utilizada no sped            OPERACIONAL                        —
PCNFBASE    VLCREDICMSPRESUMIDO  NUMBER(12,2)                                                                           Valor de credito icms retido para ct-e            OPERACIONAL                        —
PCNFBASE DATACONSOLIDACAOPREFAT          DATE                                                                                Data consolidação Pré-Faturamento            OPERACIONAL                        —
PCNFBASE                  PAUTA  NUMBER(18,6)                                                                                           Valor de pauta do ICMS            OPERACIONAL                        —
PCNFBASE            ALIQUOTARED  NUMBER(12,4)                                                                                      Alíquota de redução do ICMS            OPERACIONAL                        —
PCNFBASE     CODBENEFICIOFISCAL  VARCHAR2(10)                                                                                       Código do Benefício Fiscal            OPERACIONAL                        —
PCNFBASE          VLBASEFCPICMS  NUMBER(18,6)                                                           Valor da base de calculo do Fundo de Combate a Pobreza            OPERACIONAL                        —
PCNFBASE           ALIQICMSFECP  NUMBER(12,4)                                                                      Percentual do fundo de combate a pobreza ST            OPERACIONAL                        —
PCNFBASE                 VLFECP  NUMBER(18,6)                                                                           Valor do fundo de combate a pobreza ST            OPERACIONAL                        —
PCNFBASE            VLBASEFCPST  NUMBER(18,6)                                                        Valor de base de calculo do fundo de combate a pobreza ST            OPERACIONAL                        —
PCNFBASE              PERCFCPST  NUMBER(18,6)                                                                               Percentual do FCP em relação ao ST            OPERACIONAL                        —
PCNFBASE                VLFCPST  NUMBER(18,6)                                       Valor do FCP em relação ao ST (deverá calcular autómatico Base x Aliquota)            OPERACIONAL                        —
PCNFBASE           VLBCFCPSTRET  NUMBER(18,6)                                                      Valor da base de calculo do FCP retido anteriormente por ST            OPERACIONAL                        —
PCNFBASE            PERFCPSTRET  NUMBER(12,4)                                                                    Percentual do FCP retido anteriormente por ST            OPERACIONAL                        —
PCNFBASE             VLFCPSTRET  NUMBER(18,6)                                                                                       Valor do FCP retido por ST            OPERACIONAL                        —
PCNFBASE          CODPRODAJUSTE  VARCHAR2(12)                                                                        Código de produto para NF-e de ajuste FEM            OPERACIONAL                        —
PCNFBASE    DESCRICAOPRODAJUSTE VARCHAR2(120)                                                                     Descrição de produto para NF-e de ajuste FEM            OPERACIONAL                        —
PCNFBASE          NCMPRODAJUSTE  VARCHAR2(15)                                                                           NCM de produto para NF-e de ajuste FEM            OPERACIONAL                        —
PCNFBASE      UNIDADEPRODAJUSTE   VARCHAR2(6)                                                                       Unidade de produto para NF-e de ajuste FEM            OPERACIONAL                        —
PCNFBASE        VLTOTPRODAJUSTE  NUMBER(18,6)                                                                          Valor total bruto para NF de ajuste FEM            OPERACIONAL                        —
PCNFBASE             CSTTRIBREG   VARCHAR2(3) Código de Situação Tributária, indicando o tratamento fiscal do produto ou serviço no momento da sua tributação.            OPERACIONAL                        —
PCNFBASE          CCLASSTRIBREG   VARCHAR2(6)         Código de Classificação de Tributo, utilizado para identificar o tipo de tributo que está sendo aplicado            OPERACIONAL                        —
PCNFBASE      PALIQEFETREGIBSUF   NUMBER(7,4)                          Percentual da alíquota efetiva do IBS, de competência dos estados e do Distrito Federal            OPERACIONAL                        —
PCNFBASE          VTRIBREGIBSUF  NUMBER(15,2)                                          Valor do imposto (IBS) de competência dos estados e do Distrito Federal            OPERACIONAL                        —
PCNFBASE      ALIQEFETREGIBSMUN   NUMBER(7,4)                                                            Alíquota efetiva do IBS de competência dos municípios            OPERACIONAL                        —
PCNFBASE         VTRIBREGIBSMUN  NUMBER(15,2)                                                             Valor do imposto (IBS) de competência dos municípios            OPERACIONAL                        —
PCNFBASE        PALIQEFETREGCBS   NUMBER(7,4)                                                   Percentual da alíquota efetiva da CBS, de competência da União            OPERACIONAL                        —
PCNFBASE            VTRIBREGCBS  NUMBER(15,2)                                                                  Valor do imposto (CBS) de competência da União.            OPERACIONAL                        —
PCNFBASE              CSTIBSCBS   VARCHAR2(3)                                                                   CST IBS/CBS - CST único para os dois impostos*            OPERACIONAL                        —
PCNFBASE             CCLASSTRIB   VARCHAR2(6)         Código de Classificação de Tributo, utilizado para identificar o tipo de tributo que está sendo aplicado            OPERACIONAL                        —
PCNFBASE                    VBC  NUMBER(15,2)                                                                         Valor da Base de cálculo comum a IBS/CBS            OPERACIONAL                        —
PCNFBASE                 PIBSUF   NUMBER(7,4)                                                                                         Alíquota do IBS Estadual            OPERACIONAL                        —
PCNFBASE                 VIBSUF  NUMBER(15,2)                                                                                Valor do IBS de competência da UF            OPERACIONAL                        —
PCNFBASE               PREDALIQ   NUMBER(7,4)                                                                  Percentual da redução de Alíquota do cClassTrib            OPERACIONAL                        —
PCNFBASE              PALIQEFET   NUMBER(7,4)                                Alíquota efetiva do CBS de competência das UF que será aplicada a base de cálculo            OPERACIONAL                        —
PCNFBASE                PIBSMUN   NUMBER(7,4)                                                                                        Alíquota do IBS Municipal            OPERACIONAL                        —
PCNFBASE                VIBSMUN  NUMBER(15,2)                                                                         Valor do IBS de competência do município            OPERACIONAL                        —
PCNFBASE                   PCBS   NUMBER(7,4)                                                                                                  Alíquota da CBS            OPERACIONAL                        —
PCNFBASE                   VCBS  NUMBER(15,2)                                                                                                     Valor da CBS            OPERACIONAL                        —
PCNFBASE         PREDALIQ_IBSUF   NUMBER(7,4)                                               Percentual da redução de Alíquota do cClassTrib referente ao IBSUF            OPERACIONAL                        —
PCNFBASE        PALIQEFET_IBSUF   NUMBER(7,4)                                             Alíquota efetiva do IBS de competência das UF que referente ao IBSUF            OPERACIONAL                        —
PCNFBASE        PREDALIQ_IBSMUN   NUMBER(7,4)                                              Percentual da redução de Alíquota do cClassTrib referente ao IBSMUN            OPERACIONAL                        —
PCNFBASE       PALIQEFET_IBSMUN   NUMBER(7,4)                                            Alíquota efetiva do IBS de competência das UF que referente ao IBSMUN            OPERACIONAL                        —
PCNFBASE           PREDALIQ_CBS   NUMBER(7,4)                                                 Percentual da redução de Alíquota do cClassTrib referente ao CBS            OPERACIONAL                        —
PCNFBASE          PALIQEFET_CBS   NUMBER(7,4)                                               Alíquota efetiva do IBS de competência das UF que referente ao CBS            OPERACIONAL                        —
PCNFBASE     PALIQEFETREGIBSMUN   NUMBER(7,4)                                                                            Valor da alíquota do IBS do Município            OPERACIONAL                        —
PCNFBASE            SOMATOTALNF   VARCHAR2(1)                                                         Informar se novos impostos serão somados ao total da nf.            OPERACIONAL                        —
PCNFBASE             VLTOTALIBS  NUMBER(15,2)                                                                                               Valor total de IBS            OPERACIONAL                        —
PCNFBASE             PALIQIBSUF   NUMBER(7,4)                                                                                     Alíquota IBS da UF utilizada            OPERACIONAL                        —
PCNFBASE             VTRIBIBSUF  NUMBER(15,2)                                                        Valor do Tributo do IBS da UF Valor que seria devido a UF            OPERACIONAL                        —
PCNFBASE            PALIQIBSMUN   NUMBER(7,4)                                                                              Alíquota IBS do Município utilizada            OPERACIONAL                        —
PCNFBASE            VTRIBIBSMUN  NUMBER(15,2)                                         Valor do Tributo do Município da UF  Valor que seria devido ao Município            OPERACIONAL                        —
PCNFBASE               PALIQCBS   NUMBER(7,4)                                                                                    Alíquota IBS do CBS utilizada            OPERACIONAL                        —
PCNFBASE               VTRIBCBS  NUMBER(15,2)                                                            Valor do Tributo da CBS  Valor que seria devido a CBS            OPERACIONAL                        —
PCNFBASE           CODANPAJUSTE   VARCHAR2(9)                                                                                                       Código ANP            OPERACIONAL                        —
PCNFBASE         DESCCOMBAJUSTE  VARCHAR2(95)                                                                                         Descrição do combustível            OPERACIONAL                        —
PCNFBASE      CODCOMBPREPAJUSTE   VARCHAR2(9)                                                                              Código de combustível preponderante            OPERACIONAL                        —
PCNFBASE     DFEREF_CHAVEACESSO  VARCHAR2(44)                                                                                  Chave do documento referenciado            OPERACIONAL                        —
PCNFBASE           DFEREF_NITEM   NUMBER(3,0)                                                                                  NITEMXML documento referenciado            OPERACIONAL                        —
PCNFBASE            NITEMDOCREF  NUMBER(38,0)                                                    Armazena o NITEMXML correspondente ao item da NF referenciada            OPERACIONAL                        —
PCNFBASE            CHAVEDOCREF  VARCHAR2(60)                                                            Armazena a Chave da NF-e ou CT-e da nota referenciada            OPERACIONAL                        —
PCNFBASE            VIBSESTCRED  NUMBER(15,2)                                                                                     Valor IBS Estorno de Crédito            OPERACIONAL                        —
PCNFBASE            VCBSESTCRED  NUMBER(15,2)                                                                                     Valor CBS Estorno de Crédito            OPERACIONAL                        —
PCNFBASE        CTSUBSTITDEICMS   VARCHAR2(1)                                                                 Conhecimento Transporte com Substituição de ICMS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*