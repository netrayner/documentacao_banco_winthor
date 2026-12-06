# 📊 Tabela: PCORCAVENDAICESTA

### Estrutura de Colunas e Restrições

           Tabela                 Coluna  Tipo/Tamanho                                                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCORCAVENDAICESTA                NUMORCA  NUMBER(10,0)                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCORCAVENDAICESTA                 NUMPED  NUMBER(10,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA                CODPROD   NUMBER(6,0)                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCORCAVENDAICESTA                 NUMSEQ  NUMBER(20,0)                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCORCAVENDAICESTA            CODAUXILIAR  NUMBER(16,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA              CODPRODMP   NUMBER(6,0)                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCORCAVENDAICESTA                   QTMP  NUMBER(20,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA                 PVENDA  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA                PTABELA  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA               PBASERCA  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA               BASEICST  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA                     ST  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA          STCLIENTEGNRE  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA                PERCIPI  NUMBER(12,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA                  VLIPI  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA                PERCISS   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA                  VLISS  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA          VLDESCSUFRAMA  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA             VLCUSTOFIN  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA            VLCUSTOREAL  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA             VLCUSTOREP  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA            VLCUSTOCONT  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA         VLDESCCUSTOCMV  NUMBER(12,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA                  CODST   NUMBER(4,0)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA                 PERCOM   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA             PERDESCTAB   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA                    IVA   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA              ALIQICMS1   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA              ALIQICMS2   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA                  PAUTA   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA            PERCBASERED   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA            CUSTOFINEST  NUMBER(18,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA     PERCBASEREDSTFONTE   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA          PERCBASEREDST   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA           PERDESCCUSTO   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA              CODICMTAB   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA                TXVENDA   NUMBER(8,6)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA            PERFRETECMV   NUMBER(8,4)                                                                                               Sem descrição            OPERACIONAL                        —
PCORCAVENDAICESTA         VLDIFALIQUOTAS  NUMBER(18,6)                                                                  Valor da diferença de aliquotas.            OPERACIONAL                        —
PCORCAVENDAICESTA       BASEDIFALIQUOTAS  NUMBER(18,6)                                                                Base da diferença entre alíquotas.            OPERACIONAL                        —
PCORCAVENDAICESTA       PERCDIFALIQUOTAS   NUMBER(8,4)                                                            Percentual de diferença de tributação.            OPERACIONAL                        —
PCORCAVENDAICESTA                PERCOM2   NUMBER(8,4)                                                       Indica a comissão do primeiro profissional.            OPERACIONAL                        —
PCORCAVENDAICESTA                PERCOM3   NUMBER(8,4)                                                        Indica a comissão do segundo profissional.            OPERACIONAL                        —
PCORCAVENDAICESTA                PERCOM4   NUMBER(8,4)                                                       Indica a comissão do terceiro profissional.            OPERACIONAL                        —
PCORCAVENDAICESTA         VLBASEPARTDEST  NUMBER(18,6)                                                         Valor da base de calculo na Uf de destino            OPERACIONAL                        —
PCORCAVENDAICESTA                ALIQFCP  NUMBER(18,6)                                                      Aliquota de FCP (fundo de combate a pobreza)            OPERACIONAL                        —
PCORCAVENDAICESTA        ALIQINTERNADEST  NUMBER(18,6)                                                         Aliquota de ICMS interna na UF de destino            OPERACIONAL                        —
PCORCAVENDAICESTA              VLFCPPART  NUMBER(18,6)                                                                                   Valor do FUNCEP            OPERACIONAL                        —
PCORCAVENDAICESTA         VLICMSPARTDEST  NUMBER(18,6)                                                     Valor do ICMS Interestadual para a UF Destino            OPERACIONAL                        —
PCORCAVENDAICESTA             VLICMSPART  NUMBER(18,6)       Valor de ICMS de partilha (valor que deverá ser utilizado para acrescer o valor do produto)            OPERACIONAL                        —
PCORCAVENDAICESTA        PERCBASEREDPART   NUMBER(5,2)                                                 Redução aplicada na base de Partilha no orçamento            OPERACIONAL                        —
PCORCAVENDAICESTA           PERCPROVPART   NUMBER(5,2)                                                         Percentual provisório de partilha de ICMS            OPERACIONAL                        —
PCORCAVENDAICESTA      VLICMSDIFALIQPART  NUMBER(22,6)                                      Valor de ICMS do diferencial de aliquota da partilha de ICMS            OPERACIONAL                        —
PCORCAVENDAICESTA          VLICMSPARTREM  NUMBER(18,6)                                                       Valor do ICMS de partilha para UF remetente            OPERACIONAL                        —
PCORCAVENDAICESTA      ALIQINTERORIGPART  NUMBER(18,6)                                                                     Valor de ICMS da UF de origem            OPERACIONAL                        —
PCORCAVENDAICESTA           VLIPIPTABELA  NUMBER(18,6)                                                          Valor de IPI relativo ao preço de tabela            OPERACIONAL                        —
PCORCAVENDAICESTA          VLIPIPBASERCA  NUMBER(18,6)                                                           Valor de IPI relativo ao preço base RCA            OPERACIONAL                        —
PCORCAVENDAICESTA              STPTABELA  NUMBER(18,6)                                                           Valor de ST relativo ao preço de tabela            OPERACIONAL                        —
PCORCAVENDAICESTA             STPBASERCA  NUMBER(18,6)                                                            Valor de ST relativo ao preço base RCA            OPERACIONAL                        —
PCORCAVENDAICESTA      VLICMSPARTPTABELA  NUMBER(18,6)                                                   Valor ICMS Partilha relativo ao preço de tabela            OPERACIONAL                        —
PCORCAVENDAICESTA     VLICMSPARTPBASERCA  NUMBER(18,6)                                                    Valor ICMS Partilha relativo ao preço base RCA            OPERACIONAL                        —
PCORCAVENDAICESTA              CODFISCAL   NUMBER(8,0)                                                        Define o CFOP do item no orçamento (Cesta)            OPERACIONAL                        —
PCORCAVENDAICESTA              SITTRIBUT   VARCHAR2(3)                                                         Define o CST do item no orçamento (Cesta)            OPERACIONAL                        —
PCORCAVENDAICESTA           CODPRODTINTA  VARCHAR2(40)                                                                           CÓDIGO DO PRODUTO TINTA            OPERACIONAL                        —
PCORCAVENDAICESTA          VLBASEFCPICMS  NUMBER(18,6)                                            Valor da base de calculo do Fundo de Combate a Pobreza            OPERACIONAL                        —
PCORCAVENDAICESTA            VLBASEFCPST  NUMBER(18,6)                                         Valor de base de calculo do Fundo de Combate a Pobreza ST            OPERACIONAL                        —
PCORCAVENDAICESTA           VLBCFCPSTRET  NUMBER(18,6)                                       Valor da base de calculo do FCP retido anteriormente por ST            OPERACIONAL                        —
PCORCAVENDAICESTA            PERFCPSTRET  NUMBER(12,4)                                Percentual do FCP retido anteriormente por Substituição Tributaria            OPERACIONAL                        —
PCORCAVENDAICESTA             VLFCPSTRET  NUMBER(18,6)                                                   Valor do FCP retido por Substituição Tributária            OPERACIONAL                        —
PCORCAVENDAICESTA               PERFCPSN  NUMBER(12,4)                                        Aliquota aplicável de cálculo do crédito(SIMPLES NACIONAL)            OPERACIONAL                        —
PCORCAVENDAICESTA        VLCREDFCPICMSSN  NUMBER(18,6) Valor crédito do ICMS que pode ser aproveitado nos termos do art. 23 da LC 123 (SIMPLES NACIONAL)            OPERACIONAL                        —
PCORCAVENDAICESTA                 VLFECP  NUMBER(18,6)                                                                                       Valor Fecp.            OPERACIONAL                        —
PCORCAVENDAICESTA      VLACRESCIMOFUNCEP  NUMBER(18,6)                                                                            Valor Acrescimo FUNCEP            OPERACIONAL                        —
PCORCAVENDAICESTA     PERACRESCIMOFUNCEP  NUMBER(12,4)                                                                       Percentual Acrescimo FUNCEP            OPERACIONAL                        —
PCORCAVENDAICESTA           ALIQICMSFECP  NUMBER(12,4)                                                                            Alíquota de ICMS Fecp.            OPERACIONAL                        —
PCORCAVENDAICESTA   UTILIZOUMOTORCALCULO   VARCHAR2(1)                                Indica se utilizou motor de calculo para calcular o preço de venda            OPERACIONAL                        —
PCORCAVENDAICESTA                ALIQCBS NUMBER(23,10)                                                                Aliquota para calculo do valor CBS            OPERACIONAL                        —
PCORCAVENDAICESTA                ALIQIBS NUMBER(23,10)                                                                Aliquota para calculo do valor IBS            OPERACIONAL                        —
PCORCAVENDAICESTA                 ALIQIS NUMBER(23,10)                                                                 Aliquota para calculo do valor IS            OPERACIONAL                        —
PCORCAVENDAICESTA                BASECBS NUMBER(23,10)                                                              Valor base para calculo do valor CBS            OPERACIONAL                        —
PCORCAVENDAICESTA                BASEIBS NUMBER(23,10)                                                              Valor base para calculo do valor IBS            OPERACIONAL                        —
PCORCAVENDAICESTA                 BASEIS NUMBER(23,10)                                                               Valor base para calculo do valor IS            OPERACIONAL                        —
PCORCAVENDAICESTA                  VLCBS NUMBER(23,10)                                                                              Valor do imposto CBS            OPERACIONAL                        —
PCORCAVENDAICESTA                  VLIBS NUMBER(23,10)                                                                              Valor do imposto IBS            OPERACIONAL                        —
PCORCAVENDAICESTA                   VLIS NUMBER(23,10)                                                                               Valor do imposto IS            OPERACIONAL                        —
PCORCAVENDAICESTA                 CODCBS  NUMBER(10,0)                                        Código da tributação do imposto CBS na tabela PCTRIBUTACAO            OPERACIONAL                        —
PCORCAVENDAICESTA                 CODIBS  NUMBER(10,0)                                        Código da tributação do imposto IBS na tabela PCTRIBUTACAO            OPERACIONAL                        —
PCORCAVENDAICESTA                  CODIS  NUMBER(10,0)                                         Código da tributação do imposto IS na tabela PCTRIBUTACAO            OPERACIONAL                        —
PCORCAVENDAICESTA CPFRESPTECNICOAGRICOLA  VARCHAR2(11)                                                                  CPF Responsável Técnico Agrícola            OPERACIONAL                        —
PCORCAVENDAICESTA NUMRECEITUARIOAGRICOLA  VARCHAR2(30)                                                                       Número Receituário Agrícola            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*