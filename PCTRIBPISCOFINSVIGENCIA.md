# 📊 Tabela: PCTRIBPISCOFINSVIGENCIA

### Estrutura de Colunas e Restrições

                 Tabela                        Coluna  Tipo/Tamanho                                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTRIBPISCOFINSVIGENCIA              CODTRIBPISCOFINS   NUMBER(4,0)                                             Código da figura tributúria    CHAVE PRIMÁRIA (PK)                        —
PCTRIBPISCOFINSVIGENCIA        DESCRICAOTRIBPISCOFINS  VARCHAR2(40)                                         Descrição Tributação PIS/COFINS            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                      DTINICIO          DATE                                              Data de inicio da vigência    CHAVE PRIMÁRIA (PK)                        —
PCTRIBPISCOFINSVIGENCIA                       DTFINAL          DATE                                               Data de final da vigência    CHAVE PRIMÁRIA (PK)                        —
PCTRIBPISCOFINSVIGENCIA            CONSIDERAVLFIXOLIT   VARCHAR2(1)                                         Considera Valor Fixo (Litragem)            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA   UTILIZAPERCPISCOFINSDIFCONS   VARCHAR2(1)         Utiliza percentuais diferentes de PIS/COFINS para venda consumo            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA            CONSIDERAPRECOMERC   VARCHAR2(1)                                                         Considera Preço            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                CONSIDERAPAUTA   VARCHAR2(1)                                                         Considera Pauta            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                    VLPAUTAPIS  NUMBER(18,6)                                                   Valor da Pauta do PIS            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                 VLPAUTACOFINS  NUMBER(18,6)                                                Valor da Pauta do COFINS            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                  CONSIDERAIPI   VARCHAR2(1)                                                           Considera IPI            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                   CONSIDERAST   VARCHAR2(1)                                                            Considera ST            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA           CONSIDERAOUTRASDESP   VARCHAR2(1)                                               Considera Outras despesas            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                CONSIDERAFRETE   VARCHAR2(1)                                  Considera Frete lançado na Nota Fiscal            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA              CONSIDERASUFRAMA   VARCHAR2(1)                                      Considera Deduzir valor do Suframa            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                RETERPISCOFINS   VARCHAR2(1)                    Valor a ser retido do preço da mercadoria (Deduzido)            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                       PERCPIS   NUMBER(8,4)                                                          Percentual PIS            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                    PERCCOFINS   NUMBER(8,4)                                                       Percentual COFINS            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                     SITTRIBUT   NUMBER(6,0)                                              Código Situação Tributúria            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                 PERCPISCALCDI   NUMBER(8,4)                                          Percentual PIS para Cálculo DI            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA              PERCCOFINSCALCDI   NUMBER(6,2)                                       Percentual COFINS para cálculo DI            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA              BASEPISCOFINSLIT  NUMBER(18,6)                                                Base PIS/COFINS Litragem            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                      VLPISLIT  NUMBER(18,6)                                                      Valor PIS Litragem            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                   VLCOFINSLIT  NUMBER(18,6)                                                   Valor COFINS Litragem            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                 MENSAGEMGERAL VARCHAR2(200)                                          Mensagem de Informações Gerais            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                PERCPISCONSUMO   NUMBER(8,4)                                             Percentual PIS para consumo            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA             PERCCOFINSCONSUMO   NUMBER(8,4)                                          Percentual COFINS para consumo            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA              SITTRIBUTCONSUMO   NUMBER(6,0)                                                 Código CST para consumo            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA               MENSAGEMCONSUMO VARCHAR2(200)                                                   Mensagem para consumo            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA          CONSIDERADIFALIQUOTA   VARCHAR2(1)                                                Considerar Dif. Alíquota            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                  SITTRIBUTDEV   NUMBER(3,0)                                   Cod. Situção Tributária do PIS/COFINS            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA           SITTRIBUTCONSUMODEV   NUMBER(3,0)                                                  CST PIS/COFINS Consumo            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA              CONSIDERADIFALIQ   VARCHAR2(1)                                          Considera Diferencial Alíquota            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA      GERABASEPISCOFINSSEMALIQ   VARCHAR2(1)                                  Gera a base do PIS/COFINS sem alíquota            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                ALIQREDUCAOPIS  NUMBER(12,4)                                         % de Redução de Alíquota de PIS            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA             ALIQREDUCAOCOFINS  NUMBER(12,4)                                         % de Redução Alíquota da COFINS            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA          CONSIDERAPAUTAMINIMA   VARCHAR2(1)                                                 Considerar Pauta Minima            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA             SITTRIBUTPAUTAMIN   NUMBER(3,0)                                      CST PIS/COFINS Saídas Pauta Mínima            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA          SITTRIBUTDEVPAUTAMIN   NUMBER(3,0)                                        CST PIS/COFINS Dev. Pauta Mínima            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                  ZERARBCCSTST   VARCHAR2(1)                                                                     Sem descrição            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA               PERCREDBASCALPC  NUMBER(12,4)                                Perc. de red. base de cálculo PIS/COFINS            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA           CODEXCTRIBPISCOFINS   NUMBER(4,0)                                         Código de exceção do PIS/COFINS            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA      EXCLUIRICMSBASEPISCOFINS   VARCHAR2(1)                            Exclui o valor do icms da base do pis/cofins            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA     EXCLUIRDIFALBASEPISCOFINS   VARCHAR2(1) Campo responsável por definir a exclusão do DIFAL da base do pis/cofins            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA EXCLUIRICMSSTBCRBASEPISCOFINS   VARCHAR2(1)                  Define a exclução do ICMS ST BCR da base do PIS/COFIN.            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA EXCLUIRVLICMSBCRBASEPISCOFINS   VARCHAR2(1)                    Excluir valor do ICMS BCR base cálculo do PIS/COFINS            OPERACIONAL                        —
PCTRIBPISCOFINSVIGENCIA                       LC22425   VARCHAR2(1)                                      Figura sujeita a Lei Compl. 224/25            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*