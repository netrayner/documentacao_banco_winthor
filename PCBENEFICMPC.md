# 📊 Tabela: PCBENEFICMPC

### Estrutura de Colunas e Restrições

      Tabela                       Coluna  Tipo/Tamanho                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBENEFICMPC                       NUMPED  NUMBER(10,0)                         Número do pedido de materia prima    CHAVE PRIMÁRIA (PK)                        —
PCBENEFICMPC                    CODFILIAL   VARCHAR2(2)                                          Código da filial CHAVE ESTRANGEIRA (FK)                   PCFILIAL
PCBENEFICMPC                    CODFORNEC  NUMBER(10,0)                                      Código do fornecedor CHAVE ESTRANGEIRA (FK)                   PCFORNEC
PCBENEFICMPC                   CODPARCELA   NUMBER(6,0)                                    Código do parcelamento CHAVE ESTRANGEIRA (FK)                PCPARCELASC
PCBENEFICMPC                     CODCONTA  NUMBER(10,0)                                  Código da conta contábil CHAVE ESTRANGEIRA (FK)                    PCCONTA
PCBENEFICMPC                     TIPOVENC   VARCHAR2(1)                               Indica o tipo de vencimento            OPERACIONAL                        —
PCBENEFICMPC                      DIABASE   NUMBER(2,0)                              Dia base para o parcelamento            OPERACIONAL                        —
PCBENEFICMPC                      DTFATUR          DATE                                       Data de faturamento            OPERACIONAL                        —
PCBENEFICMPC                    DTEMISSAO          DATE                                           Data de emissão            OPERACIONAL                        —
PCBENEFICMPC                   VLDESCONTO  NUMBER(18,6)                                   Valor total do desconto            OPERACIONAL                        —
PCBENEFICMPC                    VLSUFRAMA  NUMBER(18,6)                                    Valor total da suframa            OPERACIONAL                        —
PCBENEFICMPC                      VLFRETE  NUMBER(18,6)                                      Valor total do frete            OPERACIONAL                        —
PCBENEFICMPC                        VLIPI  NUMBER(18,6)                                        Valor total do ipi            OPERACIONAL                        —
PCBENEFICMPC                     VLSEGURO  NUMBER(18,6)                                     Valor total do seguro            OPERACIONAL                        —
PCBENEFICMPC               VLDESPDENTRONF  NUMBER(18,6)                     Valor total das despesas dentro da nf            OPERACIONAL                        —
PCBENEFICMPC                         VLST  NUMBER(18,6)                                         Valor total do ST            OPERACIONAL                        —
PCBENEFICMPC                      VLTOTAL  NUMBER(18,6)                                     Valor total do pedido            OPERACIONAL                        —
PCBENEFICMPC                   OBSERVACAO VARCHAR2(200)                                                       Sem descrição            OPERACIONAL                        —
PCBENEFICMPC                   CODUSUARIO  NUMBER(10,0)                     Matricula do usuário que fez o pedido            OPERACIONAL                        —
PCBENEFICMPC               PEDIDOFATURADO   VARCHAR2(1)                        Indica se o pedido já foi faturado            OPERACIONAL                        —
PCBENEFICMPC           CODUSUARIOFATURADO  NUMBER(10,0)                 Matricula do usuário que faturou o pedido            OPERACIONAL                        —
PCBENEFICMPC                NUMTRANSVENDA  NUMBER(10,0)                     Transação de saída do pedido faturado            OPERACIONAL                        —
PCBENEFICMPC    UTILIZAOUTDESPCALCSUFRAMA   VARCHAR2(1) Indica se utiliza outras despesas para calcular o suframa            OPERACIONAL                        —
PCBENEFICMPC     CALCSUFRAMASOBREPLIQUIDO   VARCHAR2(1)         Indica se calcula o suframa sobre o preço liquido            OPERACIONAL                        —
PCBENEFICMPC               CALCIPICOMDESC   VARCHAR2(1)            Indica se calcula o ipi com desconto comercial            OPERACIONAL                        —
PCBENEFICMPC            CALCIPICOMFRETENF   VARCHAR2(1)                         Indica se calcula o ipi com frete            OPERACIONAL                        —
PCBENEFICMPC     UTILIZAOUTRASDESPCALCIPI   VARCHAR2(1)                Indica se cacula o ipi com outras despesas            OPERACIONAL                        —
PCBENEFICMPC           CALCULARIPIPESOLIQ   VARCHAR2(1)             Indica se calcula o ipi sobre o preço liquido            OPERACIONAL                        —
PCBENEFICMPC           UTILIZAIPICALCICMS   VARCHAR2(1)                            Indica se calcula icms com ipi            OPERACIONAL                        —
PCBENEFICMPC          UTILIZADESCCALCICMS   VARCHAR2(1)             Indica se calcula icms com desconto comercial            OPERACIONAL                        —
PCBENEFICMPC         UTILIZAFRETECALCICMS   VARCHAR2(1)                          Indica se calcula icms com frete            OPERACIONAL                        —
PCBENEFICMPC    UTILIZAOUTRASDESPCALCICMS   VARCHAR2(1)                Indica se calcula icms com outros despesas            OPERACIONAL                        —
PCBENEFICMPC    DEDUZIRSUFRAMACALCCREDICM   VARCHAR2(1)                        Indica se calcula icms com suframa            OPERACIONAL                        —
PCBENEFICMPC       CONSIPICALCBASECREPRES   VARCHAR2(1)               Indica se calcula credito presumido com ipi            OPERACIONAL                        —
PCBENEFICMPC      DEDFRETECIFCREDPRESICMS   VARCHAR2(1)             Indica se calcula credito presumido com frete            OPERACIONAL                        —
PCBENEFICMPC       USAPERCICMSNAALIQEXTST   VARCHAR2(1)                Indica se calcula st2 com alíquota de icms            OPERACIONAL                        —
PCBENEFICMPC            UTILIZADESCCALCST   VARCHAR2(1)            Indica se calcula st nf com desconto comercial            OPERACIONAL                        —
PCBENEFICMPC      DEDUZIRSUFRAMABCSTALIQ1   VARCHAR2(1)                         Indica se calcula st1 com suframa            OPERACIONAL                        —
PCBENEFICMPC        DEDUZIRSUFRAMAALIQEXT   VARCHAR2(1)                         Indica se calcula st2 com suframa            OPERACIONAL                        —
PCBENEFICMPC            CONSIPICALCBASEST   VARCHAR2(1)                              Indica se calcula st com ipi            OPERACIONAL                        —
PCBENEFICMPC            CALCSTGUIAALIQEXT   VARCHAR2(1)            Indica se calcula st guia com alíquota externa            OPERACIONAL                        —
PCBENEFICMPC       UTILIZAOUTDESPNFBASEST   VARCHAR2(1)                  Indica se calcula st com outras despesas            OPERACIONAL                        —
PCBENEFICMPC                     ISENTOST   VARCHAR2(1)                     Indica se o fornecedor é isento de st            OPERACIONAL                        —
PCBENEFICMPC    DEDUZIRSUFRAMACALCCREDPIS   VARCHAR2(1)                  Indica se calcula pis/cofins com suframa            OPERACIONAL                        —
PCBENEFICMPC            CONSSTNFPISCOFINS   VARCHAR2(1)                    Indica se calcula pis/cofins com st nf            OPERACIONAL                        —
PCBENEFICMPC       CALCULAPISCOFINSCOMIPI   VARCHAR2(1)                      Indica se calcula pis/cofins com ipi            OPERACIONAL                        —
PCBENEFICMPC USAOUTRASDESPSEGUROPISCOFINS   VARCHAR2(1) Indica se calcula pis/cofins com seguro e outras despesas            OPERACIONAL                        —
PCBENEFICMPC     CALCCREDICMSBASEREDUZIDA   VARCHAR2(1)               Utiliza crédito de ICMS sobre base reduzida            OPERACIONAL                        —
PCBENEFICMPC     DEDUZIRICMSBASEPISCOFINS   VARCHAR2(1)    Deduzir valor do ICMS da base de cálculo do PIS/COFINS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*