# 📊 Tabela: PCNFBASEENT

### Estrutura de Colunas e Restrições

     Tabela                    Coluna  Tipo/Tamanho                                                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCNFBASEENT               CODFILIALNF   VARCHAR2(2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT               NUMTRANSENT  NUMBER(10,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                 DTENTRADA          DATE                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                 DTEMISSAO          DATE                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                   ESPECIE   VARCHAR2(2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                     SERIE   VARCHAR2(3)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                   NUMNOTA  NUMBER(10,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                 CODFORNEC   NUMBER(6,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                        UF   VARCHAR2(2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                   VLTOTAL  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                   CODCONT  VARCHAR2(10)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                 CODFISCAL   NUMBER(8,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                    VLBASE  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                    VLICMS  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                 VLISENTAS  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                  VLOUTRAS  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                       OBS VARCHAR2(500)                                                                                        Observação            OPERACIONAL                        —
PCNFBASEENT                      FLAG   VARCHAR2(1)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                   PERCICM  NUMBER(10,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT              VLDESDOBRADO  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT              TIPODESCARGA   VARCHAR2(1)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                    BASEST  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                      VLST  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                  ALIQUOTA   NUMBER(4,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                 VLBASEIPI  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                     VLIPI  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                   PERCIPI  NUMBER(10,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                   ALIQDIF   NUMBER(4,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                    DTGERA          DATE                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT                TIPOCOMPRA   VARCHAR2(2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT             BCIMPESTADUAL  NUMBER(12,2)      Armazena o valor de ajuste da Base de Calc. do ICMS Retido especifico no caso de UF = PI/MA.            OPERACIONAL                        —
PCNFBASEENT             VLIMPESTADUAL  NUMBER(12,2)                       Armazena o valor de ajuste do ICMS Retido especifico no caso de UF = PI/MA.            OPERACIONAL                        —
PCNFBASEENT              BASESTFORANF  NUMBER(12,2)                                            Base de cálculo Substituição Tributária fora da nota.             OPERACIONAL                        —
PCNFBASEENT                VLSTFORANF  NUMBER(12,2)                                                   Valor da Substituição Tributária fora da nota.             OPERACIONAL                        —
PCNFBASEENT              TIPOREGISTRO   VARCHAR2(2) Identifica o tipo do registro do livro fiscal (N - normal, D - Despesas Acessórias e F - Frete).             OPERACIONAL                        —
PCNFBASEENT            VLISENTAS_DAPI  NUMBER(12,2)                                               Valor de isentas para DAPI no campo de observação.             OPERACIONAL                        —
PCNFBASEENT            VLNAOTRIB_DAPI  NUMBER(12,2)                                        Valor de não tributados para DAPI no campo de observação.             OPERACIONAL                        —
PCNFBASEENT            VLBASERED_DAPI  NUMBER(12,2)                            Valor de redução de base de cálculo para DAPI no campo de observação.             OPERACIONAL                        —
PCNFBASEENT          VLSUSPENSAS_DAPI  NUMBER(12,2)                                             Valor de suspensas para DAPI no campo de observação.             OPERACIONAL                        —
PCNFBASEENT                 VLST_DAPI  NUMBER(12,2)                               Valor de substituição tributária para DAPI no campo de observação.             OPERACIONAL                        —
PCNFBASEENT             VLOUTRAS_DAPI  NUMBER(12,2)                                                Valor de outras para DAPI no campo de observação.             OPERACIONAL                        —
PCNFBASEENT                FORNECEDOR  VARCHAR2(60)                                                              Indica a razão social do fornecedor.            OPERACIONAL                        —
PCNFBASEENT                       CGC  VARCHAR2(18)                                                                         Indica o CNPJ do cliente.            OPERACIONAL                        —
PCNFBASEENT                        IE  VARCHAR2(15)                                                                Indica a insc. estadual do cliente            OPERACIONAL                        —
PCNFBASEENT              VLISENTASIPI  NUMBER(12,2)                                                                 Indica o valor de isenção do IPI.            OPERACIONAL                        —
PCNFBASEENT               VLOUTRASIPI  NUMBER(12,2)                                                                  indica o valor de outras do IPI.            OPERACIONAL                        —
PCNFBASEENT               VLBASEFRETE  NUMBER(12,2)                                                      Indica o valor Base do frete na nota fiscal.            OPERACIONAL                        —
PCNFBASEENT          VLBASEOUTRASDESP  NUMBER(12,2)                                           Indica o valor base despesas acessorias na nota fiscal.            OPERACIONAL                        —
PCNFBASEENT                   VLFRETE  NUMBER(12,2)                                                              Indica o valor frete na nota fiscal.            OPERACIONAL                        —
PCNFBASEENT              VLOUTRASDESP  NUMBER(12,2)                                                Indica o valor despesas acessorias na nota fiscal.            OPERACIONAL                        —
PCNFBASEENT             VLBASENAOTRIB  NUMBER(12,2)                                                                Indica o valor base não tributado.            OPERACIONAL                        —
PCNFBASEENT                   CODOPER   VARCHAR2(2)                                                                      Indica o código da operação.            OPERACIONAL                        —
PCNFBASEENT                  UFFILIAL   VARCHAR2(2)                                                                            Indica a UF da filial.            OPERACIONAL                        —
PCNFBASEENT                     VLPIS  NUMBER(16,2)                                                                            Indica o valor do PIS.            OPERACIONAL                        —
PCNFBASEENT                  VLCOFINS  NUMBER(16,2)                                                                         Indica o valor do COFINS.            OPERACIONAL                        —
PCNFBASEENT            VLBASE_REDUCAO  NUMBER(12,2)                                                        Indica o valor da redução de base de ICMS.            OPERACIONAL                        —
PCNFBASEENT           VLBASEOUTRASIPI  NUMBER(16,2)                                             Indica o valor base não tributada do IPI para outras.            OPERACIONAL                        —
PCNFBASEENT          VLBASEISENTASIPI  NUMBER(16,2)                                            Indica o valor base não tributada do IPI para isentas.            OPERACIONAL                        —
PCNFBASEENT                 SITTRIBUT   VARCHAR2(3)                                                                   Situação Tributária do registro            OPERACIONAL                        —
PCNFBASEENT            PERCICMNAOTRIB  NUMBER(10,2)                                                                  Percentual do ICMS não tributado            OPERACIONAL                        —
PCNFBASEENT             VLICMSNAOTRIB  NUMBER(12,2)                                                                       Valor do ICMS não tributado            OPERACIONAL                        —
PCNFBASEENT           VLCREDPRESUMIDO  NUMBER(20,2)                                                                       Valor do crédito presumido.            OPERACIONAL                        —
PCNFBASEENT                VLSISCOMEX  NUMBER(18,6)                                                           Valor referente a despesas com SISCOMEX            OPERACIONAL                        —
PCNFBASEENT              VLIMPORTACAO  NUMBER(18,6)                                                                    Valor do Imposto de Importação            OPERACIONAL                        —
PCNFBASEENT               VLCAPATAZIA  NUMBER(18,6)                                           Valor da capatazia rateado entre os itens de importação            OPERACIONAL                        —
PCNFBASEENT                   VLAFRMM  NUMBER(18,6)                                  Valor do Adicional de Frete para a Renovação da Marinha Mercante            OPERACIONAL                        —
PCNFBASEENT                  VLSEGURO  NUMBER(18,6)                                                                          Indica o valor do seguro            OPERACIONAL                        —
PCNFBASEENT               VLADUANEIRA  NUMBER(18,6)                                                                           Valor Despesa Aduaneira            OPERACIONAL                        —
PCNFBASEENT           VLOUTRASDESPIMP  NUMBER(18,6)                                                                  Valor Outras Despesas Importação            OPERACIONAL                        —
PCNFBASEENT             VLANTIDUMPING  NUMBER(18,6)                                                                                 Valor Antidumping            OPERACIONAL                        —
PCNFBASEENT               VLPISCALCDI  NUMBER(16,2)                                                 Valor Pis para cálculo do Documento de Importação            OPERACIONAL                        —
PCNFBASEENT            VLCOFINSCALCDI  NUMBER(16,2)                                              Valor Cofins para cálculo do Documento de Importação            OPERACIONAL                        —
PCNFBASEENT               VLFRETECONT  NUMBER(16,2)                                                                 Valor do Frete para contabilidade            OPERACIONAL                        —
PCNFBASEENT                     VLFCP  NUMBER(22,2)                                     Valor do fundo de combate a pobreza destinado a UF de Destino            OPERACIONAL                        —
PCNFBASEENT               VLICMSUFREM  NUMBER(22,2)                                                Valor do ICMS interestadual para a UF do Remetente            OPERACIONAL                        —
PCNFBASEENT              VLICMSUFDEST  NUMBER(22,2)                                                  Valor do ICMS Interestadual para a UF de Destino            OPERACIONAL                        —
PCNFBASEENT         VLICMSDIFALIQPART  NUMBER(22,2)                                                                                    valor do difal            OPERACIONAL                        —
PCNFBASEENT            VLBASEPARTDEST  NUMBER(22,2)                                                     valor da base da partilha para o destinatario            OPERACIONAL                        —
PCNFBASEENT             VLDIFALIQUOTA  NUMBER(16,2)                                                               Vl.total do diferêncial de alíquota            OPERACIONAL                        —
PCNFBASEENT            VLCREDITO_CIAP  NUMBER(16,2)                                                                          Vl.total do crédito CIAP            OPERACIONAL                        —
PCNFBASEENT      PERCIMPPRODUTORRURAL  NUMBER(16,2)                                                                              Vl.total do FUNRURAL            OPERACIONAL                        —
PCNFBASEENT       VLOUTROSCUSTOSCUSTO  NUMBER(22,2)                                                                            valor de outros custos            OPERACIONAL                        —
PCNFBASEENT          VLICMSANTECIPADO  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASEENT         VLIMPPRODUTORURAL  NUMBER(18,6)                                                                      Valor imposto Produtor Rural            OPERACIONAL                        —
PCNFBASEENT            VLOUTROSCUSTOS  NUMBER(18,6)                                                     Valor de outros custos do item de importação.            OPERACIONAL                        —
PCNFBASEENT                    VLFECP  NUMBER(18,6)                                                                                        Valor FECP            OPERACIONAL                        —
PCNFBASEENT         VLACRESCIMOFUNCEP  NUMBER(18,6)                                   Valor de Acréscimo do Fundo de Combate e Erradicação da Pobreza            OPERACIONAL                        —
PCNFBASEENT              VLDESPFORANF  NUMBER(18,6)                                                                 Valor Despesa fora da nota fiscal            OPERACIONAL                        —
PCNFBASEENT             VLFRETECONHEC  NUMBER(18,6)                                                                    Valor do Frete do Conhecimento            OPERACIONAL                        —
PCNFBASEENT        PERACRESCIMOFUNCEP   NUMBER(8,4)                                                                    Percentual de acrescimento FCP            OPERACIONAL                        —
PCNFBASEENT             VLBASEFCPICMS  NUMBER(18,6)                                                                       Base de Cálculo do FCP ICMS            OPERACIONAL                        —
PCNFBASEENT               VLBASEFCPST  NUMBER(18,6)                                                                         Base de Cálculo do FCP ST            OPERACIONAL                        —
PCNFBASEENT              ALIQICMSFECP   NUMBER(8,4)                                                                                Alíquota do FCP ST            OPERACIONAL                        —
PCNFBASEENT PERCREDBASEPISCOFINSFRETE  NUMBER(12,4)                                     Percentual de redução da base para o calculo pis/cofins Frete            OPERACIONAL                        —
PCNFBASEENT                 VLICMSBCR  NUMBER(18,6)                                                            Valor ICMS de Base Cálculo de Retenção            OPERACIONAL                        —
PCNFBASEENT                   VLSTBCR  NUMBER(18,6)                                                              Valor ST de Base Cálculo de Retenção            OPERACIONAL                        —
PCNFBASEENT                  VLICMSBR  NUMBER(18,6)                                                            Valor ICMS de Base Cálculo de Retenção            OPERACIONAL                        —
PCNFBASEENT              VLFECPSTGUIA  NUMBER(18,4)                                                                              Valor do fcp st Guia            OPERACIONAL                        —
PCNFBASEENT                 VLSUFRAMA  NUMBER(18,6)                                                                            Valor total do Suframa            OPERACIONAL                        —
PCNFBASEENT             VLBASESUFRAMA  NUMBER(18,6)                                                                            VLR DA BASE DO SUFRAMA            OPERACIONAL                        —
PCNFBASEENT                    NUMSQL   VARCHAR2(2)                                                                                     NUMERO DO SQL            OPERACIONAL                        —
PCNFBASEENT                 VLPRODUTO  NUMBER(18,6)                                                                                    VLR DO PRODUTO            OPERACIONAL                        —
PCNFBASEENT                VLDESCONTO  NUMBER(18,6)                                                                                 VALOR DO DESCONTO            OPERACIONAL                        —
PCNFBASEENT               VBASEIBSCBS  NUMBER(15,2)                                                               Valor da base de cálculo do IBS/CBS            OPERACIONAL                        —
PCNFBASEENT                     VLCBS  NUMBER(15,2)                                                                                      Valor do CBS            OPERACIONAL                        —
PCNFBASEENT                  VLIBSMUN  NUMBER(15,2)                                                                            Valor do IBS Municipal            OPERACIONAL                        —
PCNFBASEENT                   VLIBSUF  NUMBER(15,2)                                                                             Valor do IBS Estadual            OPERACIONAL                        —
PCNFBASEENT                   VBASEIS  NUMBER(15,2)                                                                             Base de cálculo do IS            OPERACIONAL                        —
PCNFBASEENT                      VLIS  NUMBER(15,2)                                                                                       Valor do IS            OPERACIONAL                        —
PCNFBASEENT                VLTOTALIBS  NUMBER(15,2)                                                                                Valor total de IBS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*