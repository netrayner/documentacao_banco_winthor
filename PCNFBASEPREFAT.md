# 📊 Tabela: PCNFBASEPREFAT

### Estrutura de Colunas e Restrições

        Tabela                 Coluna  Tipo/Tamanho                                                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCNFBASEPREFAT                ALIQFCP   NUMBER(5,2)                                                Aliquota de FCP (fundo de combate a pobreza)            OPERACIONAL                        —
PCNFBASEPREFAT        ALIQINTERNADEST   NUMBER(5,2)                                                   Aliquota de ICMS interna na UF de destino            OPERACIONAL                        —
PCNFBASEPREFAT      ALIQINTERORIGPART  NUMBER(18,6)                                                               Valor de ICMS da UF de origem            OPERACIONAL                        —
PCNFBASEPREFAT               ALIQUOTA   NUMBER(5,2)                                                                           Valor da aliquota            OPERACIONAL                        —
PCNFBASEPREFAT                CODCONT  NUMBER(10,0)                                                                    Código da conta contábil            OPERACIONAL                        —
PCNFBASEPREFAT              CODFISCAL   NUMBER(8,0)                                                                               Código fiscal            OPERACIONAL                        —
PCNFBASEPREFAT    DTEXPORTACAOSERVINT          DATE                                                              Data de exportação do servidor            OPERACIONAL                        —
PCNFBASEPREFAT  DTIMPORTACAOSERVPRINC          DATE                                                              Data de importação do servidor            OPERACIONAL                        —
PCNFBASEPREFAT       EXPORTADOSERVINT   VARCHAR2(1)                                                         Indica se foi exportado do servidor            OPERACIONAL                        —
PCNFBASEPREFAT    GERAICMSLIVROFISCAL   VARCHAR2(1)                                                                                  Gera ICMS.            OPERACIONAL                        —
PCNFBASEPREFAT     IMPORTADOSERVPRINC   VARCHAR2(1)                                                         Indica se foi importado do servidor            OPERACIONAL                        —
PCNFBASEPREFAT            NUMTRANSENT  NUMBER(10,0)                                                              Número de transação de entrada            OPERACIONAL                        —
PCNFBASEPREFAT      NUMTRANSPISCOFINS  NUMBER(10,0)                                                          Número de transação de PIS/COFINS.            OPERACIONAL                        —
PCNFBASEPREFAT          NUMTRANSVENDA  NUMBER(10,0)                                                                Número de transação de venda            OPERACIONAL                        —
PCNFBASEPREFAT        PERCBASEREDPART   NUMBER(5,2)                                                        Redução aplicada na base de Partilha            OPERACIONAL                        —
PCNFBASEPREFAT                PERCISS   NUMBER(5,2)                                                  Percentual de ISS de serviço de transporte            OPERACIONAL                        —
PCNFBASEPREFAT           PERCPROVPART   NUMBER(5,2)                                                   Percentual provisório de partilha de ICMS            OPERACIONAL                        —
PCNFBASEPREFAT            PERCREDCIMS   NUMBER(5,2)                                                                 Porcentagem redução de icms            OPERACIONAL                        —
PCNFBASEPREFAT       PERCREDICMSCUSTO   NUMBER(5,2)                                      % de dedução do ICMS do frete FOB no cálculo do custo.            OPERACIONAL                        —
PCNFBASEPREFAT              SITTRIBUT   VARCHAR2(3)                                              Código de Situação Tributária de Saída/Entrada            OPERACIONAL                        —
PCNFBASEPREFAT           SITTRIBUTIPI   VARCHAR2(3)                                              Código de Situação Tributária de Saída/Entrada            OPERACIONAL                        —
PCNFBASEPREFAT                   TIPO   VARCHAR2(1)                                                                                        Tipo            OPERACIONAL                        —
PCNFBASEPREFAT                 VLBASE  NUMBER(12,2)                                                                               Valor da base            OPERACIONAL                        —
PCNFBASEPREFAT               VLBASENF  NUMBER(12,2)                                                                       Valor da base da nota            OPERACIONAL                        —
PCNFBASEPREFAT         VLBASEPARTDEST  NUMBER(18,6)                                                   Valor da base de calculo na Uf de destino            OPERACIONAL                        —
PCNFBASEPREFAT             VLCONTABIL  NUMBER(12,2)                                               Valor Contábil para efeito de Cálculo do ICMS            OPERACIONAL                        —
PCNFBASEPREFAT              VLFCPPART  NUMBER(18,6)                                                                             Valor do FUNCEP            OPERACIONAL                        —
PCNFBASEPREFAT                 VLICMS  NUMBER(12,2)                                                                               Valor do ICMS            OPERACIONAL                        —
PCNFBASEPREFAT      VLICMSDIFALIQPART  NUMBER(18,6)                                Valor de ICMS do diferencial de aliquota da partilha de ICMS            OPERACIONAL                        —
PCNFBASEPREFAT         VLICMSDIFERIDO  NUMBER(18,6)                                                                     Valor do ICMS Diferido.            OPERACIONAL                        —
PCNFBASEPREFAT             VLICMSPART  NUMBER(18,6) Valor de ICMS de partilha (valor que deverá ser utilizado para acrescer o valor do produto)            OPERACIONAL                        —
PCNFBASEPREFAT         VLICMSPARTDEST  NUMBER(18,6)                                               Valor do ICMS Interestadual para a UF Destino            OPERACIONAL                        —
PCNFBASEPREFAT          VLICMSPARTREM  NUMBER(18,6)                                                 Valor do ICMS de partilha para UF remetente            OPERACIONAL                        —
PCNFBASEPREFAT              VLISENTAS  NUMBER(12,2)                                                                               Valor insento            OPERACIONAL                        —
PCNFBASEPREFAT               VLMEXIVA  NUMBER(12,2)         Valor de IVA informado para NFs de consumo/imobilizado (quando a NF não tem itens).            OPERACIONAL                        —
PCNFBASEPREFAT DATACONSOLIDACAOPREFAT          DATE                                                           Data Consolidação Pré Faturamento            OPERACIONAL                        —
PCNFBASEPREFAT     CODBENEFICIOFISCAL  VARCHAR2(10)                                                                  Código do Benefício Fiscal            OPERACIONAL                        —
PCNFBASEPREFAT          CODPRODAJUSTE  VARCHAR2(12)                                                   Código de produto para NF-e de ajuste FEM            OPERACIONAL                        —
PCNFBASEPREFAT    DESCRICAOPRODAJUSTE VARCHAR2(120)                                                Descrição de produto para NF-e de ajuste FEM            OPERACIONAL                        —
PCNFBASEPREFAT          NCMPRODAJUSTE  VARCHAR2(15)                                                      NCM de produto para NF-e de ajuste FEM            OPERACIONAL                        —
PCNFBASEPREFAT      UNIDADEPRODAJUSTE   VARCHAR2(6)                                                  Unidade de produto para NF-e de ajuste FEM            OPERACIONAL                        —
PCNFBASEPREFAT        VLTOTPRODAJUSTE  NUMBER(18,6)                                                     Valor total bruto para NF de ajuste FEM            OPERACIONAL                        —
PCNFBASEPREFAT                 PIBSUF   NUMBER(7,4)                                                                    Alíquota do IBS Estadual            OPERACIONAL                        —
PCNFBASEPREFAT              CSTIBSCBS   VARCHAR2(3)                                                    Código da Situação Tributária do IBS/CBS            OPERACIONAL                        —
PCNFBASEPREFAT             CCLASSTRIB   VARCHAR2(6)                                               Código da Classificação Tributária do IBS/CBS            OPERACIONAL                        —
PCNFBASEPREFAT                    VBC  NUMBER(15,2)                                                    Valor da Base de cálculo comum a IBS/CBS            OPERACIONAL                        —
PCNFBASEPREFAT                 VIBSUF  NUMBER(15,2)                                                           Valor do IBS de competência da UF            OPERACIONAL                        —
PCNFBASEPREFAT                PIBSMUN   NUMBER(7,4)                                                                   Alíquota do IBS Municipal            OPERACIONAL                        —
PCNFBASEPREFAT                VIBSMUN  NUMBER(15,2)                                                    Valor do IBS de competência do município            OPERACIONAL                        —
PCNFBASEPREFAT                   PCBS   NUMBER(7,4)                                                                             Alíquota da CBS            OPERACIONAL                        —
PCNFBASEPREFAT                   VCBS  NUMBER(15,2)                                                                                Valor da CBS            OPERACIONAL                        —
PCNFBASEPREFAT         PREDALIQ_IBSUF   NUMBER(7,4)                          Percentual da redução de Alíquota do cClassTrib referente ao IBSUF            OPERACIONAL                        —
PCNFBASEPREFAT        PALIQEFET_IBSUF   NUMBER(7,4)                        Alíquota efetiva do IBS de competência das UF que referente ao IBSUF            OPERACIONAL                        —
PCNFBASEPREFAT        PREDALIQ_IBSMUN   NUMBER(7,4)                         Percentual da redução de Alíquota do cClassTrib referente ao IBSMUN            OPERACIONAL                        —
PCNFBASEPREFAT       PALIQEFET_IBSMUN   NUMBER(7,4)                       Alíquota efetiva do IBS de competência das UF que referente ao IBSMUN            OPERACIONAL                        —
PCNFBASEPREFAT           PREDALIQ_CBS   NUMBER(7,4)                            Percentual da redução de Alíquota do cClassTrib referente ao CBS            OPERACIONAL                        —
PCNFBASEPREFAT          PALIQEFET_CBS   NUMBER(7,4)                          Alíquota efetiva do IBS de competência das UF que referente ao CBS            OPERACIONAL                        —
PCNFBASEPREFAT             CSTTRIBREG   VARCHAR2(3)                                                  Código de Situação Tributária do IBS e CBS            OPERACIONAL                        —
PCNFBASEPREFAT          CCLASSTRIBREG   VARCHAR2(6)                                             Código de Classificação Tributária do IBS e CBS            OPERACIONAL                        —
PCNFBASEPREFAT      PALIQEFETREGIBSUF   NUMBER(7,4)                                                              Valor da alíquota do IBS da UF            OPERACIONAL                        —
PCNFBASEPREFAT          VTRIBREGIBSUF  NUMBER(15,2)                                                               Valor do Tributo do IBS da UF            OPERACIONAL                        —
PCNFBASEPREFAT     PALIQEFETREGIBSMUN   NUMBER(7,4)                                                       Valor da alíquota do IBS do Município            OPERACIONAL                        —
PCNFBASEPREFAT         VTRIBREGIBSMUN  NUMBER(15,2)                                                        Valor do Tributo do IBS do Município            OPERACIONAL                        —
PCNFBASEPREFAT        PALIQEFETREGCBS   NUMBER(7,4)                                                                    Valor da alíquota da CBS            OPERACIONAL                        —
PCNFBASEPREFAT            VTRIBREGCBS  NUMBER(15,2)                                                                     Valor do Tributo da CBS            OPERACIONAL                        —
PCNFBASEPREFAT            SOMATOTALNF   VARCHAR2(1)                                    Informar se novos impostos serão somados ao total da nf.            OPERACIONAL                        —
PCNFBASEPREFAT             PALIQIBSUF   NUMBER(7,4)                                                                Alíquota IBS da UF utilizada            OPERACIONAL                        —
PCNFBASEPREFAT             VTRIBIBSUF  NUMBER(15,2)                                   Valor do Tributo do IBS da UF Valor que seria devido a UF            OPERACIONAL                        —
PCNFBASEPREFAT            PALIQIBSMUN   NUMBER(7,4)                                                         Alíquota IBS do Município utilizada            OPERACIONAL                        —
PCNFBASEPREFAT            VTRIBIBSMUN  NUMBER(15,2)                    Valor do Tributo do Município da UF  Valor que seria devido ao Município            OPERACIONAL                        —
PCNFBASEPREFAT               PALIQCBS   NUMBER(7,4)                                                               Alíquota IBS do CBS utilizada            OPERACIONAL                        —
PCNFBASEPREFAT               VTRIBCBS  NUMBER(15,2)                                       Valor do Tributo da CBS  Valor que seria devido a CBS            OPERACIONAL                        —
PCNFBASEPREFAT             VLTOTALIBS  NUMBER(15,2)                                                                             Valor Total IBS            OPERACIONAL                        —
PCNFBASEPREFAT     DFEREF_CHAVEACESSO  VARCHAR2(44)                                                             Chave do documento referenciado            OPERACIONAL                        —
PCNFBASEPREFAT           DFEREF_NITEM   NUMBER(3,0)                                                             NITEMXML documento referenciado            OPERACIONAL                        —
PCNFBASEPREFAT            NITEMDOCREF  NUMBER(38,0)                               Armazena o NITEMXML correspondente ao item da NF referenciada            OPERACIONAL                        —
PCNFBASEPREFAT            CHAVEDOCREF  VARCHAR2(60)                                       Armazena a Chave da NF-e ou CT-e da nota referenciada            OPERACIONAL                        —
PCNFBASEPREFAT            VIBSESTCRED  NUMBER(15,2)                                                                Valor IBS Estorno de Crédito            OPERACIONAL                        —
PCNFBASEPREFAT            VCBSESTCRED  NUMBER(15,2)                                                                Valor CBS Estorno de Crédito            OPERACIONAL                        —
PCNFBASEPREFAT        CTSUBSTITDEICMS   VARCHAR2(1)                                            Conhecimento Transporte com Substituição de ICMS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*