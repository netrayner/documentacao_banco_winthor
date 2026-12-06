# 📊 Tabela: PCMOVCIAPPREENT

### Estrutura de Colunas e Restrições

         Tabela                  Coluna   Tipo/Tamanho                                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVCIAPPREENT             NUMTRANSENT   NUMBER(10,0)                                                                      Numero de transação.            OPERACIONAL                        —
PCMOVCIAPPREENT                 CODPROD    NUMBER(6,0)                                                                        Código do produto.            OPERACIONAL                        —
PCMOVCIAPPREENT               CODFISCAL    NUMBER(6,0)                                                                             CFOP do item.            OPERACIONAL                        —
PCMOVCIAPPREENT                  VLITEM   NUMBER(18,2)                                                                            Valor do item.            OPERACIONAL                        —
PCMOVCIAPPREENT             ALIQICMSINT    NUMBER(5,2)                                                                         Aliquota Interna.            OPERACIONAL                        —
PCMOVCIAPPREENT             ALIQICMSEXT    NUMBER(5,2)                                                                         Aliquota externa.            OPERACIONAL                        —
PCMOVCIAPPREENT               VLCREDITO   NUMBER(10,2)                                                                         Valor de Crédito.            OPERACIONAL                        —
PCMOVCIAPPREENT           VLDIFALIQUOTA   NUMBER(10,2)                                                                 Valor do Dif. De aliquota            OPERACIONAL                        —
PCMOVCIAPPREENT               ALIQICMS1   NUMBER(12,4)                                                                 Alíquota de ICMS Interna.            OPERACIONAL                        —
PCMOVCIAPPREENT               ALIQICMS2   NUMBER(12,4)                                                                 Alíquota de ICMS Externa.            OPERACIONAL                        —
PCMOVCIAPPREENT                BASEICMS   NUMBER(18,6)                                                                             Base do ICMS.            OPERACIONAL                        —
PCMOVCIAPPREENT                BASEICST   NUMBER(18,6)                                                 Valor Base de Substituição de Tributação.            OPERACIONAL                        —
PCMOVCIAPPREENT                  CODCLI    NUMBER(8,0)                                                                        Código do Cliente.            OPERACIONAL                        —
PCMOVCIAPPREENT               CODFILIAL    VARCHAR2(2)                                                                         Código da Filial.            OPERACIONAL                        —
PCMOVCIAPPREENT               CODFORNEC    NUMBER(6,0)                                                                        Código fornecedor.            OPERACIONAL                        —
PCMOVCIAPPREENT             CODFUNCLANC    NUMBER(8,0)                                                                       Código Funcionário.            OPERACIONAL                        —
PCMOVCIAPPREENT CODMOTIVOICMSDESONERADO    VARCHAR2(2)                                                      Código do Motivo Desoneração do ICMS            OPERACIONAL                        —
PCMOVCIAPPREENT                 CODOPER    VARCHAR2(2)                                                                        Códio da operação.            OPERACIONAL                        —
PCMOVCIAPPREENT           CODPRODIMOPRI    NUMBER(6,0)                                           Código de produto do bem imobilizado principal.            OPERACIONAL                        —
PCMOVCIAPPREENT           CODSITTRIBIPI    NUMBER(3,0)                                                                Situação Tributária do IPI            OPERACIONAL                        —
PCMOVCIAPPREENT     CODSITTRIBPISCOFINS    NUMBER(3,0)                                                               Cód. Sit. Trib. Pis/Cofins.            OPERACIONAL                        —
PCMOVCIAPPREENT               CUSTOCONT   NUMBER(18,6)                                                                           Custo Contábil.            OPERACIONAL                        —
PCMOVCIAPPREENT                CUSTOFIN   NUMBER(18,6)                                                                         Custo Financeiro.            OPERACIONAL                        —
PCMOVCIAPPREENT               CUSTOREAL   NUMBER(18,6)                                                                               Custo Real.            OPERACIONAL                        —
PCMOVCIAPPREENT          CUSTOREALSEMST   NUMBER(18,6)                                                                        Custo Real sem ST.            OPERACIONAL                        —
PCMOVCIAPPREENT                CUSTOREP   NUMBER(18,6)                                                                       Custo de Reposição.            OPERACIONAL                        —
PCMOVCIAPPREENT             CUSTOREPANT   NUMBER(18,6)                                                                 Custo Reposição Anterior.            OPERACIONAL                        —
PCMOVCIAPPREENT        DESCCOMPLEMENTAR VARCHAR2(1500)                                               Descrição complementar para entrada do bem.            OPERACIONAL                        —
PCMOVCIAPPREENT          DESCRFUNCAOBEM  VARCHAR2(255)                                Descrição da função do bem na atividade do estabelecimento            OPERACIONAL                        —
PCMOVCIAPPREENT       GERADOCONTASPAGAR    VARCHAR2(1)                                                            Gerado contas a pagar para NF.            OPERACIONAL                        —
PCMOVCIAPPREENT     GERAICMSLIVROFISCAL    VARCHAR2(1)                                                                Gera ICMS no Livro Fiscal.            OPERACIONAL                        —
PCMOVCIAPPREENT                     IVA    NUMBER(8,4)                                                                           Percentual IVA.            OPERACIONAL                        —
PCMOVCIAPPREENT               MODBCICMS    VARCHAR2(1)                                            Modalidade de Redução da Base de Cálculo do ST            OPERACIONAL                        —
PCMOVCIAPPREENT              MOTDESICMS    VARCHAR2(1)                                                             Motivo da Desoneração do ICMS            OPERACIONAL                        —
PCMOVCIAPPREENT             MOVBCICMSST    VARCHAR2(1)                                                  Modalidade de Base de Cálculo do ICMS ST            OPERACIONAL                        —
PCMOVCIAPPREENT                     NCM   VARCHAR2(15)                                                            Nomenclatura Comum do Mercosul            OPERACIONAL                        —
PCMOVCIAPPREENT                 NUMNOTA   NUMBER(10,0)                                                                    Número da Nota Fiscal.            OPERACIONAL                        —
PCMOVCIAPPREENT           NUMPATRIMONIO   VARCHAR2(20)                                                            Indica o número do patrimônio.            OPERACIONAL                        —
PCMOVCIAPPREENT                  NUMPED   NUMBER(10,0)                                                                          Número do pedido            OPERACIONAL                        —
PCMOVCIAPPREENT                  NUMSEQ   NUMBER(10,0)                                                                                 Sequência            OPERACIONAL                        —
PCMOVCIAPPREENT               NUMSEQPED   NUMBER(10,0)                                                                       Sequência do pedido            OPERACIONAL                        —
PCMOVCIAPPREENT           NUMTRANSVENDA   NUMBER(10,0)                                                      Indica o númerro transação de venda.            OPERACIONAL                        —
PCMOVCIAPPREENT                   PAUTA    NUMBER(8,4)                                                                           Valor de Pauta.            OPERACIONAL                        —
PCMOVCIAPPREENT             PERCBASERED    NUMBER(8,4)                                                            Percentual de Base de Redução.            OPERACIONAL                        —
PCMOVCIAPPREENT           PERCBASEREDST    NUMBER(8,4)                                                               Percentual de Redução do ST            OPERACIONAL                        —
PCMOVCIAPPREENT    PERCCREDICMPRESUMIDO   NUMBER(12,4)                                                                   Alíquota ICMS presumido            OPERACIONAL                        —
PCMOVCIAPPREENT                PERCDESC   NUMBER(12,4)                                                                    Percentual de desconto            OPERACIONAL                        —
PCMOVCIAPPREENT        PERCDESPDENTRONF   NUMBER(12,4)                                                               Alíquota de outras despesas            OPERACIONAL                        —
PCMOVCIAPPREENT               PERCFRETE   NUMBER(12,4)                                                                      Percentual do Frete.            OPERACIONAL                        —
PCMOVCIAPPREENT                 PERCICM   NUMBER(12,4)                                                                          Alíquota de ICMS            OPERACIONAL                        —
PCMOVCIAPPREENT              PERCICMRED   NUMBER(12,4)                                                                  Alíquota de redução ICMS            OPERACIONAL                        —
PCMOVCIAPPREENT      PERCICMSSIMPLESNAC    NUMBER(8,4)                                                       Percentual de ICMS Simples Nacional            OPERACIONAL                        —
PCMOVCIAPPREENT                 PERCIPI    NUMBER(8,4)                                                                         Percentual de IPI            OPERACIONAL                        —
PCMOVCIAPPREENT                 PERCIVA   NUMBER(12,4)                                                                           Alíquota de IVA            OPERACIONAL                        —
PCMOVCIAPPREENT               PERCOFINS   NUMBER(12,4)                                                                        Percentual Cofins.            OPERACIONAL                        —
PCMOVCIAPPREENT          PERCOUTRASDESP   NUMBER(12,4)                                                               Percentual Outras Despesas.            OPERACIONAL                        —
PCMOVCIAPPREENT             PERCREDICMS   NUMBER(12,4)                                                                    Alíquota de Créd. ICMS            OPERACIONAL                        —
PCMOVCIAPPREENT              PERCSEGURO   NUMBER(12,4)                                                                        Alíquota de seguro            OPERACIONAL                        —
PCMOVCIAPPREENT                  PERCST   NUMBER(12,4)                                                                          Percentual de ST            OPERACIONAL                        —
PCMOVCIAPPREENT             PERCSUFRAMA   NUMBER(12,4)                                                                       Percentual Suframa.            OPERACIONAL                        —
PCMOVCIAPPREENT                  PERPIS   NUMBER(12,4)                                                                           Percentual Pis.            OPERACIONAL                        —
PCMOVCIAPPREENT                PLIQUIDO   NUMBER(18,6)                                                                             Preço liquido            OPERACIONAL                        —
PCMOVCIAPPREENT                 PTABELA   NUMBER(18,6)                                                               Preço de tabela do produto.            OPERACIONAL                        —
PCMOVCIAPPREENT               PUNITCONT   NUMBER(18,6)                                                                 Indica o valor unitário.             OPERACIONAL                        —
PCMOVCIAPPREENT              QTBAIXADOS   NUMBER(18,6)                                         Quantidade de itens dos Bens Patrimoniais Baixada            OPERACIONAL                        —
PCMOVCIAPPREENT                  QTCONT   NUMBER(16,4)                                                                     Indica a quantidade.             OPERACIONAL                        —
PCMOVCIAPPREENT          QTDTRANSFERIDA   NUMBER(16,4)                                                            Quantidade transferida do bem.            OPERACIONAL                        —
PCMOVCIAPPREENT         QTMESESCREDCIAP    NUMBER(4,0)                                           Qtd. Meses para aproveitamento do crédito CIAP.            OPERACIONAL                        —
PCMOVCIAPPREENT          REDBASEALIQEXT   NUMBER(12,4)                                                               Redução da alíquota externa            OPERACIONAL                        —
PCMOVCIAPPREENT              REDBASEIVA   NUMBER(12,4)                                                                            Redução de IVA            OPERACIONAL                        —
PCMOVCIAPPREENT              ROTINALANC    NUMBER(4,0)                                                                           Rotina cadastro            OPERACIONAL                        —
PCMOVCIAPPREENT               SEQUENCIA   NUMBER(10,0)                                                             Sequencia de individualização            OPERACIONAL                        —
PCMOVCIAPPREENT               SITTRIBUT    VARCHAR2(3)                                                                      Situação tributária.            OPERACIONAL                        —
PCMOVCIAPPREENT                      ST   NUMBER(18,6)                                                                  Substituição Tributária.            OPERACIONAL                        —
PCMOVCIAPPREENT         TAXADEPRECIACAO   NUMBER(10,2)                                                             Indica a taxa de depreciação.            OPERACIONAL                        —
PCMOVCIAPPREENT               TIPOBAIXA    VARCHAR2(2)                                                                   Indica o tipo da baixa.            OPERACIONAL                        —
PCMOVCIAPPREENT                TIPOMERC    VARCHAR2(2)                                                                Tipo de mercadoria do CIAP            OPERACIONAL                        —
PCMOVCIAPPREENT              TIPOMOVBEM    VARCHAR2(2)                                                              Tipo de movimentação do bem.            OPERACIONAL                        —
PCMOVCIAPPREENT         VLADICIONALBCST   NUMBER(18,6)                                                             Valor adicional na base do ST            OPERACIONAL                        —
PCMOVCIAPPREENT               VLBASEIPI   NUMBER(16,6)                                                                        Valor base do IPI.            OPERACIONAL                        —
PCMOVCIAPPREENT         VLBASEPISCOFINS   NUMBER(22,6)                                                                    Valor base Pis/Cofins.            OPERACIONAL                        —
PCMOVCIAPPREENT                VLCOFINS   NUMBER(18,6)                                                                             Valor Cofins.            OPERACIONAL                        —
PCMOVCIAPPREENT            VLCREDCOFINS   NUMBER(18,6)                                                                              Valor Cofins            OPERACIONAL                        —
PCMOVCIAPPREENT              VLCREDICMS   NUMBER(18,6)                                                                       Valor de Créd. ICMS            OPERACIONAL                        —
PCMOVCIAPPREENT               VLCREDPIS   NUMBER(18,6)                                                                                 Valor Pis            OPERACIONAL                        —
PCMOVCIAPPREENT         VLCREDPRESUMIDO   NUMBER(18,6)                                                                      Valor ICMS presumido            OPERACIONAL                        —
PCMOVCIAPPREENT              VLDESCONTO   NUMBER(18,6)                                                      Indica o valor do desconto do item.             OPERACIONAL                        —
PCMOVCIAPPREENT          VLDESPDENTRONF   NUMBER(18,6)                                                                  Valor de outras despesas            OPERACIONAL                        —
PCMOVCIAPPREENT                 VLFRETE   NUMBER(18,6)                                                                           Valor do Frete.            OPERACIONAL                        —
PCMOVCIAPPREENT                  VLICMS   NUMBER(18,3)                                                                  Valor do ICMS do Produto            OPERACIONAL                        —
PCMOVCIAPPREENT                   VLIPI   NUMBER(16,6)                                                               Valor do IPI do patrimônio.            OPERACIONAL                        —
PCMOVCIAPPREENT            VLOUTRASDESP   NUMBER(18,6)                                                                    Valor Outras Despesas.            OPERACIONAL                        —
PCMOVCIAPPREENT             VLPAUTAICMS   NUMBER(18,6)                                                                             Pauta de ICMS            OPERACIONAL                        —
PCMOVCIAPPREENT              VLPAUTAIPI   NUMBER(18,6)                                                                              Pauta de IPI            OPERACIONAL                        —
PCMOVCIAPPREENT        VLPAUTAPISCOFINS   NUMBER(18,6)                                                                          Pauta Pis/Cofins            OPERACIONAL                        —
PCMOVCIAPPREENT                   VLPIS   NUMBER(18,6)                                                                                Valor Pis.            OPERACIONAL                        —
PCMOVCIAPPREENT             VLRATUALBEM   NUMBER(22,2)                                                              Indica o valor atual do bem.            OPERACIONAL                        —
PCMOVCIAPPREENT            VLRDEPRECIAR   NUMBER(22,2)                                                                  Valor a depreciar do bem            OPERACIONAL                        —
PCMOVCIAPPREENT                VLSEGURO   NUMBER(18,6)                                                               Valor seguro do item da NF.            OPERACIONAL                        —
PCMOVCIAPPREENT                    VLST   NUMBER(18,6)                                                      Valor de Substituição de Tributação.            OPERACIONAL                        —
PCMOVCIAPPREENT               VLSUFRAMA   NUMBER(18,6)                                                                            Valor Suframa.            OPERACIONAL                        —
PCMOVCIAPPREENT               DATABAIXA           DATE                                                                   Indica a data da baixa.            OPERACIONAL                        —
PCMOVCIAPPREENT                DTCANCEL           DATE                                                                      Data de cancelamento            OPERACIONAL                        —
PCMOVCIAPPREENT                   DTMOV           DATE                                                                      Data da movimentação            OPERACIONAL                        —
PCMOVCIAPPREENT       VLICMSDESONERACAO   NUMBER(18,6)                                                                  Valor do ICMS Desonerado            OPERACIONAL                        —
PCMOVCIAPPREENT       APLICPERCIVAPAUTA    VARCHAR2(1)                                                                      Aplica IVA sob pauta            OPERACIONAL                        —
PCMOVCIAPPREENT     APLICREDBASEIVAPLIQ    VARCHAR2(1)                                                           Aplica redução IVA sob pliquido            OPERACIONAL                        —
PCMOVCIAPPREENT                 LEASING    VARCHAR2(1)                                 Determina se o bem foi adiquirido via operação de leasing            OPERACIONAL                        —
PCMOVCIAPPREENT              TIPOCALCST    VARCHAR2(1)                                                                     Tipo do calculo do ST            OPERACIONAL                        —
PCMOVCIAPPREENT         PISCOFINSRETIDO    VARCHAR2(1)                                                                         Pis/Cofins retido            OPERACIONAL                        —
PCMOVCIAPPREENT               CODENQIPI    VARCHAR2(3)                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCIAPPREENT                 CODCEST    VARCHAR2(7)                                                                               Código CEST            OPERACIONAL                        —
PCMOVCIAPPREENT      PERACRESCIMOFUNCEP   NUMBER(12,4)                                             Percentual do Fundo de Combate a Pobreza ICMS            OPERACIONAL                        —
PCMOVCIAPPREENT       VLACRESCIMOFUNCEP   NUMBER(18,6)                                                  Valor do Fundo de Combate a Pobreza ICMS            OPERACIONAL                        —
PCMOVCIAPPREENT             VLBASEFCPST   NUMBER(18,6)                                 Valor de base de calculo do Fundo de Combate a Pobreza ST            OPERACIONAL                        —
PCMOVCIAPPREENT           VLBASEFCPICMS   NUMBER(18,6)                                    Valor da base de calculo do Fundo de Combate a Pobreza            OPERACIONAL                        —
PCMOVCIAPPREENT            ALIQICMSFECP   NUMBER(12,4)                                               Percentual do Fundo de Combate a Pobreza ST            OPERACIONAL                        —
PCMOVCIAPPREENT                  VLFECP   NUMBER(18,6)                                                    Valor do Fundo de Combate a Pobreza ST            OPERACIONAL                        —
PCMOVCIAPPREENT        BASEDIFALIQUOTAS   NUMBER(18,6)                                                   Base de calculo diferencial de aliquota            OPERACIONAL                        —
PCMOVCIAPPREENT        PERCDIFALIQUOTAS   NUMBER(12,4)                                                     Percentual do diferencial de aliquota            OPERACIONAL                        —
PCMOVCIAPPREENT          VLDIFALIQUOTAS   NUMBER(18,6)                                                          Valor do diferencial de aliquota            OPERACIONAL                        —
PCMOVCIAPPREENT            DESCRICAONFE  VARCHAR2(120)                                                             Descrição do produto no Danfe            OPERACIONAL                        —
PCMOVCIAPPREENT        UNIDADECOMERCIAL    VARCHAR2(6)                                                              Unidade comercial do produto            OPERACIONAL                        —
PCMOVCIAPPREENT               NUMSEQENT    NUMBER(5,0)                                                               Sequencial de itens da nota            OPERACIONAL                        —
PCMOVCIAPPREENT               XML_QTRIB   NUMBER(18,6)                                                     Quantidade tributada do item no Danfe            OPERACIONAL                        —
PCMOVCIAPPREENT                XML_QCOM   NUMBER(18,6)                                                     Quantidade comercial do item no Danfe            OPERACIONAL                        —
PCMOVCIAPPREENT                   UTRIB   VARCHAR2(12)                                                                        Unidade Tributável            OPERACIONAL                        —
PCMOVCIAPPREENT           BASECALCFCPST   NUMBER(18,6)                             Base. Calc. FCP ST (Valor da base de calculo em relação a ST)            OPERACIONAL                        —
PCMOVCIAPPREENT               PERCFCPST   NUMBER(18,6)                                               %FCP ST (percentual do FCP em relação a ST)            OPERACIONAL                        —
PCMOVCIAPPREENT                 VLFCPST   NUMBER(18,6) VL. FCP ST (valor do FCP em relação ao ST) - deverá calcular automático (Base x Alíquota)            OPERACIONAL                        —
PCMOVCIAPPREENT               PDIFIBSUF    NUMBER(7,4)                                                                 Percentual do diferimento            OPERACIONAL                        —
PCMOVCIAPPREENT               VDIFIBSUF  NUMBER(23,10)                                                                      Valor do Diferimento            OPERACIONAL                        —
PCMOVCIAPPREENT           PREDALIQIBSUF    NUMBER(7,4)                                                         Percentual da redução de alíquota            OPERACIONAL                        —
PCMOVCIAPPREENT          PALIQEFETIBSUF    NUMBER(7,4)         Alíquota Efetiva do IBS de competência das UF que será aplicada a Base de Cálculo            OPERACIONAL                        —
PCMOVCIAPPREENT                   CSTIS    VARCHAR2(3)                                       Código de Situação Tributária do Imposto Seletivo E            OPERACIONAL                        —
PCMOVCIAPPREENT            CCLASSTRIBIS    VARCHAR2(6)                                    Código de Classificação Tributária do Imposto Seletivo            OPERACIONAL                        —
PCMOVCIAPPREENT                VLBASEIS  NUMBER(23,10)                                              Valor da Base de Cálculo do Imposto Seletivo            OPERACIONAL                        —
PCMOVCIAPPREENT                  ALIQIS   NUMBER(10,4)                                                              Alíquota do Imposto Seletivo            OPERACIONAL                        —
PCMOVCIAPPREENT                    VLIS  NUMBER(23,10)                                                                 Valor do Imposto Seletivo            OPERACIONAL                        —
PCMOVCIAPPREENT        ALIQESPECIFICAIS   NUMBER(10,4)                                      Alíquota específica por unidade de medida apropriada            OPERACIONAL                        —
PCMOVCIAPPREENT              PDIFIBSMUN    NUMBER(7,4)                                                                 Percentual do diferimento            OPERACIONAL                        —
PCMOVCIAPPREENT              VDIFIBSMUN  NUMBER(23,10)                                                                      Valor do Diferimento            OPERACIONAL                        —
PCMOVCIAPPREENT          PREDALIQIBSMUN    NUMBER(7,4)                                                         Percentual da redução de alíquota            OPERACIONAL                        —
PCMOVCIAPPREENT         PALIQEFETIBSMUN    NUMBER(7,4)   Alíquota Efetiva do IBS de competência do Município que será aplicada a Base de Cálculo            OPERACIONAL                        —
PCMOVCIAPPREENT                 PDIFCBS    NUMBER(7,4)                                                                 Percentual do diferimento            OPERACIONAL                        —
PCMOVCIAPPREENT                 VDIFCBS  NUMBER(23,10)                                                                      Valor do Diferimento            OPERACIONAL                        —
PCMOVCIAPPREENT             PREDALIQCBS    NUMBER(7,4)                                                         Percentual da redução de alíquota            OPERACIONAL                        —
PCMOVCIAPPREENT            PALIQEFETCBS    NUMBER(7,4)                               Alíquota Efetiva da CBS que será aplicada a Base de Cálculo            OPERACIONAL                        —
PCMOVCIAPPREENT       PALIQEFETREGIBSUF    NUMBER(7,4)                                                            Valor da alíquota do IBS da UF            OPERACIONAL                        —
PCMOVCIAPPREENT           VTRIBREGIBSUF  NUMBER(23,10)                                                             Valor do Tributo do IBS da UF            OPERACIONAL                        —
PCMOVCIAPPREENT       ALIQEFETREGIBSMUN    NUMBER(7,4)                                                     Valor da alíquota do IBS do Município            OPERACIONAL                        —
PCMOVCIAPPREENT          VTRIBREGIBSMUN  NUMBER(23,10)                                                      Valor do Tributo do IBS do Município            OPERACIONAL                        —
PCMOVCIAPPREENT         PALIQEFETREGCBS    NUMBER(7,4)                                                                  Valor da alíquota da CBS            OPERACIONAL                        —
PCMOVCIAPPREENT             VTRIBREGCBS  NUMBER(23,10)                                                                   Valor do Tributo da CBS            OPERACIONAL                        —
PCMOVCIAPPREENT         PIBSUFCOMPRAGOV    NUMBER(7,4)                        Alíquota do IBS de competência do Estado para compra governamental            OPERACIONAL                        —
PCMOVCIAPPREENT         VIBSUFCOMPRAGOV  NUMBER(23,10)                        Valor do Tributo do IBS da UF calculado  para compra governamental            OPERACIONAL                        —
PCMOVCIAPPREENT        PIBSMUNCOMPRAGOV    NUMBER(7,4)                     Alíquota do IBS de competência do Município para compra governamental            OPERACIONAL                        —
PCMOVCIAPPREENT        VIBSMUNCOMPRAGOV  NUMBER(23,10)                  Valor do Tributo do IBS do Município calculado para compra governamental            OPERACIONAL                        —
PCMOVCIAPPREENT           PCBGCOMPRAGOV    NUMBER(7,4)                                                 Alíquota da CBS para compra governamental            OPERACIONAL                        —
PCMOVCIAPPREENT           VCBSCOMPRAGOV  NUMBER(23,10)                               Valor do Tributo da CBS calculado para compra governamental            OPERACIONAL                        —
PCMOVCIAPPREENT        CCLASSTRIBIBSCBS    VARCHAR2(6)                                                                      CClassTrib IBS e CBS            OPERACIONAL                        —
PCMOVCIAPPREENT                 ALIQCBS   NUMBER(10,4)                                                                              Alíquota CBS            OPERACIONAL                        —
PCMOVCIAPPREENT                   VLCBS  NUMBER(23,10)                                                                              Valor da CBS            OPERACIONAL                        —
PCMOVCIAPPREENT  CODIGOTRIBUTACAOCBSIBS   NUMBER(10,0)                                                Código da figura tributária na Rotina 4000            OPERACIONAL                        —
PCMOVCIAPPREENT               CSTIBSCBS    VARCHAR2(3)                                                                          CST de IBS e CBS            OPERACIONAL                        —
PCMOVCIAPPREENT            VLBASEIBSCBS  NUMBER(23,10)                                                              Base de cálculo para IBS CBS            OPERACIONAL                        —
PCMOVCIAPPREENT                   IBSUF    NUMBER(7,4)                                                     Alíquota do IBS de competência das UF            OPERACIONAL                        —
PCMOVCIAPPREENT      CODIGOTRIBUTACAOIS   NUMBER(10,0)                                                Código da figura tributária na Rotina 4000            OPERACIONAL                        —
PCMOVCIAPPREENT                  VIBSUF  NUMBER(23,10)                                                         Valor do IBS de competência da UF            OPERACIONAL                        —
PCMOVCIAPPREENT                 PIBSMUN    NUMBER(7,4)                                             Alíquota do IBS de competência dos municípios            OPERACIONAL                        —
PCMOVCIAPPREENT                 VIBSMUN  NUMBER(23,10)                                                  Valor do IBS de competência do Município            OPERACIONAL                        —
PCMOVCIAPPREENT              CSTTRIBREG    VARCHAR2(3)                                                Código de Situação Tributária do IBS e CBS            OPERACIONAL                        —
PCMOVCIAPPREENT           CCLASSTRIBREG    VARCHAR2(6)                                           Código de Classificação Tributária do IBS e CBS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*