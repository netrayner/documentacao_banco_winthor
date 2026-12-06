# 📊 Tabela: PCTRIBPISCOFINS

### Estrutura de Colunas e Restrições

         Tabela                        Coluna  Tipo/Tamanho                                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTRIBPISCOFINS              CODTRIBPISCOFINS   NUMBER(4,0)                  Código da figura tributária para cálculo do PIS/COFINS    CHAVE PRIMÁRIA (PK)                        —
PCTRIBPISCOFINS        DESCRICAOTRIBPISCOFINS  VARCHAR2(40)                                         Descrição Tributação PIS/COFINS            OPERACIONAL                        —
PCTRIBPISCOFINS            CONSIDERAVLFIXOLIT   VARCHAR2(1)                                         Considera Valor Fixo (Litragem)            OPERACIONAL                        —
PCTRIBPISCOFINS   UTILIZAPERCPISCOFINSDIFCONS   VARCHAR2(1)         Utiliza percentuais diferentes de PIS/COFINS para venda consumo            OPERACIONAL                        —
PCTRIBPISCOFINS            CONSIDERAPRECOMERC   VARCHAR2(1)                                           Considera Preço da mercadoria            OPERACIONAL                        —
PCTRIBPISCOFINS                CONSIDERAPAUTA   VARCHAR2(1)                                                         Considera Pauta            OPERACIONAL                        —
PCTRIBPISCOFINS                    VLPAUTAPIS  NUMBER(18,6)                                                   Valor da Pauta do PIS            OPERACIONAL                        —
PCTRIBPISCOFINS                 VLPAUTACOFINS  NUMBER(18,6)                                                Valor da Pauta do COFINS            OPERACIONAL                        —
PCTRIBPISCOFINS                  CONSIDERAIPI   VARCHAR2(1)                                                           Considera IPI            OPERACIONAL                        —
PCTRIBPISCOFINS                   CONSIDERAST   VARCHAR2(1)                                                            Considera ST            OPERACIONAL                        —
PCTRIBPISCOFINS           CONSIDERAOUTRASDESP   VARCHAR2(1)                                               Considera Outras despesas            OPERACIONAL                        —
PCTRIBPISCOFINS                CONSIDERAFRETE   VARCHAR2(1)                                  Considera Frete lançado na Nota Fiscal            OPERACIONAL                        —
PCTRIBPISCOFINS              CONSIDERASUFRAMA   VARCHAR2(1)                                      Considera Deduzir valor do Suframa            OPERACIONAL                        —
PCTRIBPISCOFINS                RETERPISCOFINS   VARCHAR2(1)                    Valor a ser retido do preço da mercadoria (Deduzido)            OPERACIONAL                        —
PCTRIBPISCOFINS                       PERCPIS   NUMBER(8,4)                                                          Percentual PIS            OPERACIONAL                        —
PCTRIBPISCOFINS                    PERCCOFINS   NUMBER(8,4)                                                       Percentual COFINS            OPERACIONAL                        —
PCTRIBPISCOFINS                     SITTRIBUT   NUMBER(6,0)                                              Código Situação Tributária            OPERACIONAL                        —
PCTRIBPISCOFINS                 PERCPISCALCDI   NUMBER(8,4)                                          Percentual PIS para Cálculo DI            OPERACIONAL                        —
PCTRIBPISCOFINS              PERCCOFINSCALCDI   NUMBER(6,2)                                       Percentual COFINS para cálculo DI            OPERACIONAL                        —
PCTRIBPISCOFINS              BASEPISCOFINSLIT  NUMBER(18,6)                                                Base PIS/COFINS Litragem            OPERACIONAL                        —
PCTRIBPISCOFINS                      VLPISLIT  NUMBER(18,6)                                                      Valor PIS Litragem            OPERACIONAL                        —
PCTRIBPISCOFINS                   VLCOFINSLIT  NUMBER(18,6)                                                   Valor COFINS Litragem            OPERACIONAL                        —
PCTRIBPISCOFINS                 MENSAGEMGERAL VARCHAR2(200)                                          Mensagem de Informações Gerais            OPERACIONAL                        —
PCTRIBPISCOFINS                PERCPISCONSUMO   NUMBER(8,4)                                             Percentual PIS para consumo            OPERACIONAL                        —
PCTRIBPISCOFINS             PERCCOFINSCONSUMO   NUMBER(8,4)                                          Percentual COFINS para consumo            OPERACIONAL                        —
PCTRIBPISCOFINS              SITTRIBUTCONSUMO   NUMBER(6,0)                                                 Código CST para consumo            OPERACIONAL                        —
PCTRIBPISCOFINS               MENSAGEMCONSUMO VARCHAR2(200)                                                   Mensagem para consumo            OPERACIONAL                        —
PCTRIBPISCOFINS          CONSIDERADIFALIQUOTA   VARCHAR2(1)                                                Considerar Dif. Alíquota            OPERACIONAL                        —
PCTRIBPISCOFINS                  SITTRIBUTDEV   NUMBER(3,0)                                  Cod. Situação Tributária do PIS/COFINS            OPERACIONAL                        —
PCTRIBPISCOFINS           SITTRIBUTCONSUMODEV   NUMBER(3,0)                                                  CST PIS/COFINS Consumo            OPERACIONAL                        —
PCTRIBPISCOFINS              CONSIDERADIFALIQ   VARCHAR2(1)                                          Considera Diferencial Alíquota            OPERACIONAL                        —
PCTRIBPISCOFINS      GERABASEPISCOFINSSEMALIQ   VARCHAR2(1)                                  Gera a base do PIS/COFINS sem alíquota            OPERACIONAL                        —
PCTRIBPISCOFINS                ALIQREDUCAOPIS  NUMBER(12,4)                                         % de Redução de Alíquota de PIS            OPERACIONAL                        —
PCTRIBPISCOFINS             ALIQREDUCAOCOFINS  NUMBER(12,4)                                         % de Redução Alíquota da COFINS            OPERACIONAL                        —
PCTRIBPISCOFINS          CONSIDERAPAUTAMINIMA   VARCHAR2(1)                                                 Considerar Pauta Minima            OPERACIONAL                        —
PCTRIBPISCOFINS             SITTRIBUTPAUTAMIN   NUMBER(3,0)                                      CST PIS/COFINS Saídas Pauta Mínima            OPERACIONAL                        —
PCTRIBPISCOFINS          SITTRIBUTDEVPAUTAMIN   NUMBER(3,0)                                        CST PIS/COFINS Dev. Pauta Mínima            OPERACIONAL                        —
PCTRIBPISCOFINS               IDENTIFICARTRIB VARCHAR2(130)                                     Indentificação do arquivo importado            OPERACIONAL                        —
PCTRIBPISCOFINS                  ZERARBCCSTST   VARCHAR2(1)                                                                     Sem descrição            OPERACIONAL                        —
PCTRIBPISCOFINS               PERCREDBASCALPC  NUMBER(12,4)                                Perc. de red. base de cálculo PIS/COFINS            OPERACIONAL                        —
PCTRIBPISCOFINS           CODEXCTRIBPISCOFINS   NUMBER(4,0)                                         Código de exceção do PIS/COFINS            OPERACIONAL                        —
PCTRIBPISCOFINS      EXCLUIRICMSBASEPISCOFINS   VARCHAR2(1)                            Exclui o valor do icms da base do pis/cofins            OPERACIONAL                        —
PCTRIBPISCOFINS     EXCLUIRDIFALBASEPISCOFINS   VARCHAR2(1) Campo responsável por definir a exclusão do DIFAL da base do pis/cofins            OPERACIONAL                        —
PCTRIBPISCOFINS                    DTULTALTER          DATE                                                       Data de alteração            OPERACIONAL                        —
PCTRIBPISCOFINS                    DTCADASTRO          DATE                                                        Data de cadastro            OPERACIONAL                        —
PCTRIBPISCOFINS                     DTALTERC5  TIMESTAMP(6)                                                          Data alteração            OPERACIONAL                        —
PCTRIBPISCOFINS EXCLUIRICMSSTBCRBASEPISCOFINS   VARCHAR2(1)                 Define a exclução do ICMS ST BCR da base do PIS/COFIN.             OPERACIONAL                        —
PCTRIBPISCOFINS EXCLUIRVLICMSBCRBASEPISCOFINS   VARCHAR2(1)                    Excluir valor do ICMS BCR base cálculo do PIS/COFINS            OPERACIONAL                        —
PCTRIBPISCOFINS                       LC22425   VARCHAR2(1)                                      Figura sujeita a Lei Compl. 224/25            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*