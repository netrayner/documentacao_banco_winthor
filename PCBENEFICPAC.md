# 📊 Tabela: PCBENEFICPAC

### Estrutura de Colunas e Restrições

      Tabela                       Coluna  Tipo/Tamanho                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBENEFICPAC                       NUMPED  NUMBER(10,0)                       Número do pedido de produto acabado    CHAVE PRIMÁRIA (PK)                        —
PCBENEFICPAC                    CODFILIAL   VARCHAR2(2)                                          Código da filial CHAVE ESTRANGEIRA (FK)                   PCFILIAL
PCBENEFICPAC                    CODFORNEC  NUMBER(10,0)                                      Código do fornecedor CHAVE ESTRANGEIRA (FK)                   PCFORNEC
PCBENEFICPAC                   CODPARCELA   NUMBER(6,0)                                    Código do parcelamento CHAVE ESTRANGEIRA (FK)                PCPARCELASC
PCBENEFICPAC                   FINALIZADO   VARCHAR2(1)                      Indica se o pedido já foi finalizado            OPERACIONAL                        —
PCBENEFICPAC                     TIPOVENC   VARCHAR2(1)                               Indica o tipo de vencimento            OPERACIONAL                        —
PCBENEFICPAC                      DIABASE   NUMBER(2,0)                              Dia base para o parcelamento            OPERACIONAL                        —
PCBENEFICPAC                      DTFATUR          DATE                                       Data de faturamento            OPERACIONAL                        —
PCBENEFICPAC                    DTEMISSAO          DATE                                           Data de emissão            OPERACIONAL                        —
PCBENEFICPAC                   VLDESCONTO  NUMBER(18,6)                                   Valor total do desconto            OPERACIONAL                        —
PCBENEFICPAC                    VLSUFRAMA  NUMBER(18,6)                                    Valor total da suframa            OPERACIONAL                        —
PCBENEFICPAC                      VLFRETE  NUMBER(18,6)                                      Valor total do frete            OPERACIONAL                        —
PCBENEFICPAC                        VLIPI  NUMBER(18,6)                                        Valor total do ipi            OPERACIONAL                        —
PCBENEFICPAC                     VLSEGURO  NUMBER(18,6)                                     Valor total do seguro            OPERACIONAL                        —
PCBENEFICPAC               VLDESPDENTRONF  NUMBER(18,6)                     Valor total das despesas dentro da nf            OPERACIONAL                        —
PCBENEFICPAC                         VLST  NUMBER(18,6)                                         Valor total do ST            OPERACIONAL                        —
PCBENEFICPAC                      VLTOTAL  NUMBER(18,6)                                     Valor total do pedido            OPERACIONAL                        —
PCBENEFICPAC                   OBSERVACAO VARCHAR2(200)                   Observação do pedido de produto acabado            OPERACIONAL                        —
PCBENEFICPAC                   CODUSUARIO  NUMBER(10,0)                     Matricula do usuário que fez o pedido            OPERACIONAL                        —
PCBENEFICPAC    UTILIZAOUTDESPCALCSUFRAMA   VARCHAR2(1) Indica se utiliza outras despesas para calcular o suframa            OPERACIONAL                        —
PCBENEFICPAC     CALCSUFRAMASOBREPLIQUIDO   VARCHAR2(1)         Indica se calcula o suframa sobre o preço liquido            OPERACIONAL                        —
PCBENEFICPAC               CALCIPICOMDESC   VARCHAR2(1)            Indica se calcula o ipi com desconto comercial            OPERACIONAL                        —
PCBENEFICPAC            CALCIPICOMFRETENF   VARCHAR2(1)                         Indica se calcula o ipi com frete            OPERACIONAL                        —
PCBENEFICPAC     UTILIZAOUTRASDESPCALCIPI   VARCHAR2(1)                Indica se cacula o ipi com outras despesas            OPERACIONAL                        —
PCBENEFICPAC           CALCULARIPIPESOLIQ   VARCHAR2(1)             Indica se calcula o ipi sobre o preço liquido            OPERACIONAL                        —
PCBENEFICPAC           UTILIZAIPICALCICMS   VARCHAR2(1)                            Indica se calcula icms com ipi            OPERACIONAL                        —
PCBENEFICPAC          UTILIZADESCCALCICMS   VARCHAR2(1)             Indica se calcula icms com desconto comercial            OPERACIONAL                        —
PCBENEFICPAC         UTILIZAFRETECALCICMS   VARCHAR2(1)                          Indica se calcula icms com frete            OPERACIONAL                        —
PCBENEFICPAC    UTILIZAOUTRASDESPCALCICMS   VARCHAR2(1)                Indica se calcula icms com outros despesas            OPERACIONAL                        —
PCBENEFICPAC    DEDUZIRSUFRAMACALCCREDICM   VARCHAR2(1)                        Indica se calcula icms com suframa            OPERACIONAL                        —
PCBENEFICPAC       CONSIPICALCBASECREPRES   VARCHAR2(1)               Indica se calcula credito presumido com ipi            OPERACIONAL                        —
PCBENEFICPAC      DEDFRETECIFCREDPRESICMS   VARCHAR2(1)             Indica se calcula credito presumido com frete            OPERACIONAL                        —
PCBENEFICPAC       USAPERCICMSNAALIQEXTST   VARCHAR2(1)                Indica se calcula st2 com alíquota de icms            OPERACIONAL                        —
PCBENEFICPAC            UTILIZADESCCALCST   VARCHAR2(1)            Indica se calcula st nf com desconto comercial            OPERACIONAL                        —
PCBENEFICPAC      DEDUZIRSUFRAMABCSTALIQ1   VARCHAR2(1)                         Indica se calcula st1 com suframa            OPERACIONAL                        —
PCBENEFICPAC        DEDUZIRSUFRAMAALIQEXT   VARCHAR2(1)                         Indica se calcula st2 com suframa            OPERACIONAL                        —
PCBENEFICPAC            CONSIPICALCBASEST   VARCHAR2(1)                              Indica se calcula st com ipi            OPERACIONAL                        —
PCBENEFICPAC            CALCSTGUIAALIQEXT   VARCHAR2(1)            Indica se calcula st guia com alíquota externa            OPERACIONAL                        —
PCBENEFICPAC       UTILIZAOUTDESPNFBASEST   VARCHAR2(1)                  Indica se calcula st com outras despesas            OPERACIONAL                        —
PCBENEFICPAC                     ISENTOST   VARCHAR2(1)                     Indica se o fornecedor é isento de st            OPERACIONAL                        —
PCBENEFICPAC    DEDUZIRSUFRAMACALCCREDPIS   VARCHAR2(1)                  Indica se calcula pis/cofins com suframa            OPERACIONAL                        —
PCBENEFICPAC            CONSSTNFPISCOFINS   VARCHAR2(1)                    Indica se calcula pis/cofins com st nf            OPERACIONAL                        —
PCBENEFICPAC       CALCULAPISCOFINSCOMIPI   VARCHAR2(1)                      Indica se calcula pis/cofins com ipi            OPERACIONAL                        —
PCBENEFICPAC USAOUTRASDESPSEGUROPISCOFINS   VARCHAR2(1) Indica se calcula pis/cofins com seguro e outras despesas            OPERACIONAL                        —
PCBENEFICPAC     CALCCREDICMSBASEREDUZIDA   VARCHAR2(1)               Utiliza crédito de ICMS sobre base reduzida            OPERACIONAL                        —
PCBENEFICPAC     DEDUZIRICMSBASEPISCOFINS   VARCHAR2(1)    Deduzir valor do ICMS da base de cálculo do PIS/COFINS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*