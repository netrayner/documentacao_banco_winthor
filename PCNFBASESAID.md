# 📊 Tabela: PCNFBASESAID

### Estrutura de Colunas e Restrições

      Tabela              Coluna  Tipo/Tamanho                                                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCNFBASESAID         CODFILIALNF   VARCHAR2(2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID       NUMTRANSVENDA  NUMBER(10,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID             ESPECIE   VARCHAR2(3)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID               SERIE   VARCHAR2(3)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID             NUMNOTA  NUMBER(10,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID             DTSAIDA          DATE                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID            DTCANCEL          DATE                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID              CODCLI   NUMBER(6,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID             PERCICM  NUMBER(10,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID                  UF   VARCHAR2(2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID             VLTOTAL  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID             CODCONT  VARCHAR2(10)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID           CODFISCAL   NUMBER(8,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID              VLBASE  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID              VLICMS  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID           VLISENTAS  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID            VLOUTRAS  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID                 OBS VARCHAR2(150)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID                FLAG   VARCHAR2(2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID        VLDESDOBRADO  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID           TIPOVENDA   VARCHAR2(2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID              BASEST  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID                VLST  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID           VLBASEIPI  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID               VLIPI  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID             PERCIPI  NUMBER(10,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID              DTGERA          DATE                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID       BCIMPESTADUAL  NUMBER(12,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID       VLIMPESTADUAL  NUMBER(12,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID              TIPOFJ   VARCHAR2(1)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID         VLPISRETIDO  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID           VLREPASSE  NUMBER(12,2)                                                                                               Sem descrição            OPERACIONAL                        —
PCNFBASESAID           VLBASEBCR  NUMBER(18,2)                                                                       Valor Base de cálculo BCR.             OPERACIONAL                        —
PCNFBASESAID             VLSTBCR  NUMBER(18,2)                                                                                    Valor de BCR.             OPERACIONAL                        —
PCNFBASESAID        TIPOREGISTRO   VARCHAR2(2) Identifica o tipo do registro do livro fiscal (N - normal, D - Despesas Acessórias e F - Frete).             OPERACIONAL                        —
PCNFBASESAID      VLISENTAS_DAPI  NUMBER(12,2)                                               Valor de isentas para DAPI no campo de observação.             OPERACIONAL                        —
PCNFBASESAID      VLNAOTRIB_DAPI  NUMBER(12,2)                                        Valor de não tributados para DAPI no campo de observação.             OPERACIONAL                        —
PCNFBASESAID      VLBASERED_DAPI  NUMBER(12,2)                            Valor de redução de base de cálculo para DAPI no campo de observação.             OPERACIONAL                        —
PCNFBASESAID    VLSUSPENSAS_DAPI  NUMBER(12,2)                                             Valor de suspensas para DAPI no campo de observação.             OPERACIONAL                        —
PCNFBASESAID           VLST_DAPI  NUMBER(12,2)                               Valor de substituição tributária para DAPI no campo de observação.             OPERACIONAL                        —
PCNFBASESAID       VLOUTRAS_DAPI  NUMBER(12,2)                                                Valor de outras para DAPI no campo de observação.             OPERACIONAL                        —
PCNFBASESAID             CLIENTE  VARCHAR2(60)                                                                 Indica a razão social do cliente.            OPERACIONAL                        —
PCNFBASESAID                 CGC  VARCHAR2(18)                                                                         Indica o CNPJ do cliente.            OPERACIONAL                        —
PCNFBASESAID                  IE  VARCHAR2(15)                                                                Indica a insc. estadual do cliente            OPERACIONAL                        —
PCNFBASESAID        VLISENTASIPI  NUMBER(12,2)                                                                 Indica o valor de isenção do IPI.            OPERACIONAL                        —
PCNFBASESAID         VLOUTRASIPI  NUMBER(12,2)                                                                  indica o valor de outras do IPI.            OPERACIONAL                        —
PCNFBASESAID         VLBASEFRETE  NUMBER(12,2)                                                      Indica o valor base do frete na nota fiscal.            OPERACIONAL                        —
PCNFBASESAID    VLBASEOUTRASDESP  NUMBER(12,2)                                           Indica o valor base despesas acessorias na nota fiscal.            OPERACIONAL                        —
PCNFBASESAID             VLFRETE  NUMBER(12,2)                                                           Indica o valor do frete na nota fiscal.            OPERACIONAL                        —
PCNFBASESAID        VLOUTRASDESP  NUMBER(12,2)                                                Indica o valor despesas acessorias na nota fiscal.            OPERACIONAL                        —
PCNFBASESAID            SUBSERIE   VARCHAR2(2)                                                                 Indica a subsérie da nota fiscal.            OPERACIONAL                        —
PCNFBASESAID       VLBASENAOTRIB  NUMBER(12,2)                                                                Indica o valor base não tributado.            OPERACIONAL                        —
PCNFBASESAID             CODOPER   VARCHAR2(2)                                                                      Indica o código da operação.            OPERACIONAL                        —
PCNFBASESAID            UFFILIAL   VARCHAR2(2)                                                                            Indica a UF da filial.            OPERACIONAL                        —
PCNFBASESAID               VLPIS  NUMBER(16,2)                                                                            Indica o valor do PIS.            OPERACIONAL                        —
PCNFBASESAID            VLCOFINS  NUMBER(16,2)                                                                         Indica o valor do COFINS.            OPERACIONAL                        —
PCNFBASESAID      VLBASE_REDUCAO  NUMBER(12,2)                                                        Indica o valor da redução de base de ICMS.            OPERACIONAL                        —
PCNFBASESAID        BASESTFORANF  NUMBER(16,2)                                                          Indica a base do ST fora da nota fiscal.            OPERACIONAL                        —
PCNFBASESAID          VLSTFORANF  NUMBER(16,2)                                                         Indica o valor de ST fora da nota fiscal.            OPERACIONAL                        —
PCNFBASESAID     VLBASEOUTRASIPI  NUMBER(16,2)                                             Indica o valor base não tributada do IPI para outras.            OPERACIONAL                        —
PCNFBASESAID    VLBASEISENTASIPI  NUMBER(16,2)                                            Indica o valor base não tributada do IPI para isentas.            OPERACIONAL                        —
PCNFBASESAID      VLICMSDIFERIDO  NUMBER(12,2)                                                                            Valor do ICMS Diferido            OPERACIONAL                        —
PCNFBASESAID           SITTRIBUT   VARCHAR2(3)                                                                   Situação Tributária do registro            OPERACIONAL                        —
PCNFBASESAID      PERCICMNAOTRIB  NUMBER(10,2)                                                                  Percentual do ICMS não tributado            OPERACIONAL                        —
PCNFBASESAID       VLICMSNAOTRIB  NUMBER(12,2)                                                                       Valor do ICMS não tributado            OPERACIONAL                        —
PCNFBASESAID    VLDESCREDUCAOPIS  NUMBER(24,6)                                                               Valor de Desconto da Redução do PIS            OPERACIONAL                        —
PCNFBASESAID VLDESCREDUCAOCOFINS  NUMBER(24,6)                                                            Valor de Desconto da Redução do COFINS            OPERACIONAL                        —
PCNFBASESAID     VLCREDPRESUMIDO  NUMBER(20,2)                                                                       Valor do crédito presumido.            OPERACIONAL                        —
PCNFBASESAID               VLFCP  NUMBER(22,2)                                     Valor do fundo de combate a pobreza destinado a UF de Destino            OPERACIONAL                        —
PCNFBASESAID         VLICMSUFREM  NUMBER(22,2)                                                Valor do ICMS interestadual para a UF do Remetente            OPERACIONAL                        —
PCNFBASESAID        VLICMSUFDEST  NUMBER(22,2)                                                  Valor do ICMS Interestadual para a UF de Destino            OPERACIONAL                        —
PCNFBASESAID   VLICMSDIFALIQPART  NUMBER(22,2)                                                                                    valor do difal            OPERACIONAL                        —
PCNFBASESAID      VLBASEPARTDEST  NUMBER(22,2)                                                     valor da base da partilha para o destinatario            OPERACIONAL                        —
PCNFBASESAID      VLIPIDEVFORNEC        NUMBER                                                                    Valor IPI Devolução fornecedor            OPERACIONAL                        —
PCNFBASESAID              VLFECP  NUMBER(18,6)                                                                                        Valor FECP            OPERACIONAL                        —
PCNFBASESAID   VLACRESCIMOFUNCEP  NUMBER(18,6)                                   Valor de Acréscimo do Fundo de Combate e Erradicação da Pobreza            OPERACIONAL                        —
PCNFBASESAID  PERACRESCIMOFUNCEP   NUMBER(8,4)                                                                    Percentual de acrescimento FCP            OPERACIONAL                        —
PCNFBASESAID       VLBASEFCPICMS  NUMBER(18,6)                                                                       Base de Cálculo do FCP ICMS            OPERACIONAL                        —
PCNFBASESAID         VLBASEFCPST  NUMBER(18,6)                                                                         Base de Cálculo do FCP ST            OPERACIONAL                        —
PCNFBASESAID        ALIQICMSFECP   NUMBER(8,4)                                                                                Alíquota do FCP ST            OPERACIONAL                        —
PCNFBASESAID           VLICMSBCR  NUMBER(18,6)                                                            Valor ICMS de Base Cálculo de Retenção            OPERACIONAL                        —
PCNFBASESAID            VLICMSBR  NUMBER(18,6)                                                            Valor ICMS de Base Cálculo de Retenção            OPERACIONAL                        —
PCNFBASESAID          VLDESCONTO  NUMBER(12,2)                                             Valor do Desconto conforme regra de cada tipo de nota            OPERACIONAL                        —
PCNFBASESAID           VLPRODUTO  NUMBER(12,2)                                            Valor dos produtos conforme cada regra de tipo de nota            OPERACIONAL                        —
PCNFBASESAID              NUMSQL   VARCHAR2(2)                                                                                     NUMERO DO SQL            OPERACIONAL                        —
PCNFBASESAID         VBASEIBSCBS  NUMBER(15,2)                                                               Valor da base de cálculo do IBS/CBS            OPERACIONAL                        —
PCNFBASESAID               VLCBS  NUMBER(15,2)                                                                                      Valor do CBS            OPERACIONAL                        —
PCNFBASESAID            VLIBSMUN  NUMBER(15,2)                                                                            Valor do IBS Municipal            OPERACIONAL                        —
PCNFBASESAID             VLIBSUF  NUMBER(15,2)                                                                             Valor do IBS Estadual            OPERACIONAL                        —
PCNFBASESAID             VBASEIS  NUMBER(15,2)                                                                             Base de cálculo do IS            OPERACIONAL                        —
PCNFBASESAID                VLIS  NUMBER(15,2)                                                                                       Valor do IS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*