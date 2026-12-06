# 📊 Tabela: PCLOGPKG_ESTOQUE

### Estrutura de Colunas e Restrições

          Tabela                    Coluna   Tipo/Tamanho                                                                                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGPKG_ESTOQUE                 DTGERACAO           DATE                                                                               Data e hora da criação do registro de LOG            OPERACIONAL                        —
PCLOGPKG_ESTOQUE             IDENTIFICADOR   VARCHAR2(15)                                                    Número identificador do registro que originou a alteração no estoque            OPERACIONAL                        —
PCLOGPKG_ESTOQUE               INFORMACOES VARCHAR2(2000)      Campo destindo a informações da função. Exemplo: O nome da função, parâmetro que não tenham campo específico, etc.            OPERACIONAL                        —
PCLOGPKG_ESTOQUE                 CODFILIAL    VARCHAR2(2)                                                                                                        Código da filial            OPERACIONAL                        —
PCLOGPKG_ESTOQUE                   CODPROD    NUMBER(6,0)                                                                                                       Código do produto            OPERACIONAL                        —
PCLOGPKG_ESTOQUE         TIPO_MOVIMENTACAO   VARCHAR2(15)               Identifica se a movimentação é referente ao processo de filial retira, virtual ou retira e virtual juntas            OPERACIONAL                        —
PCLOGPKG_ESTOQUE           MOVESTGERENCIAL    VARCHAR2(1)                                                                                     É para movimentar estoque gerencial            OPERACIONAL                        —
PCLOGPKG_ESTOQUE            MOVESTCONTABIL    VARCHAR2(1)                                                                                      É para movimentar estoque contábil            OPERACIONAL                        —
PCLOGPKG_ESTOQUE          POSICAO_ANTERIOR    VARCHAR2(2)                                                                    Posição do pedido anteriormente a chamada da função.            OPERACIONAL                        —
PCLOGPKG_ESTOQUE             QTDE_ANTERIOR   NUMBER(20,6)                                                                   Quantidade do item anteriormente a chamada da função.            OPERACIONAL                        —
PCLOGPKG_ESTOQUE                  PROGRAMA   VARCHAR2(80)                                                                                     Nome do prorama que chamou a função            OPERACIONAL                        —
PCLOGPKG_ESTOQUE                    NUMSEQ   NUMBER(20,0)                                                                                 Número de sequencia de inserção do item            OPERACIONAL                        —
PCLOGPKG_ESTOQUE             TIPO_OPERACAO    VARCHAR2(4) Tipo da operação que o programa está tentando fazer através da função. Mais utilizado nas funções de reserva de estoque            OPERACIONAL                        —
PCLOGPKG_ESTOQUE     APENAS_QTEST_QTESTGER    VARCHAR2(2)                Identifica se na chamada da função foi solicitado para alterar apenas os estoques gerenciais e contábeis            OPERACIONAL                        —
PCLOGPKG_ESTOQUE              CANCELAMENTO    VARCHAR2(2)                                      Identifica se na chamada da função foi informado que a operação é de cancelamento.            OPERACIONAL                        —
PCLOGPKG_ESTOQUE               MSG_RETORNO VARCHAR2(4000)                                                                                          Mensagem de retorno da função.            OPERACIONAL                        —
PCLOGPKG_ESTOQUE               QTESTGERANT   NUMBER(22,8)                                                                                           QUANTIDADE GERENCIAL ANTERIOR            OPERACIONAL                        —
PCLOGPKG_ESTOQUE                  QTESTGER   NUMBER(22,8)                                                                                                    QUANTIDADE GERENCIAL            OPERACIONAL                        —
PCLOGPKG_ESTOQUE                  QTESTANT   NUMBER(22,8)                                                                                            QUANTIDADE CONTABIL ANTERIOR            OPERACIONAL                        —
PCLOGPKG_ESTOQUE                     QTEST   NUMBER(22,8)                                                                                                     QUANTIDADE CONTABIL            OPERACIONAL                        —
PCLOGPKG_ESTOQUE               QTRESERVANT   NUMBER(22,8)                                                                                           QUANTIDADE RESERVADA ANTERIOR            OPERACIONAL                        —
PCLOGPKG_ESTOQUE                  QTRESERV   NUMBER(22,8)                                                                                                    QUANTIDADE RESERVADA            OPERACIONAL                        —
PCLOGPKG_ESTOQUE            QTBLOQUEADAANT   NUMBER(22,8)                                                                                           QUANTIDADE BLOQUEADA ANTERIOR            OPERACIONAL                        —
PCLOGPKG_ESTOQUE               QTBLOQUEADA   NUMBER(22,8)                                                                                                    QUANTIDADE BLOQUEADA            OPERACIONAL                        —
PCLOGPKG_ESTOQUE              QTINDENIZANT   NUMBER(22,8)                                                                                          QUANTIDADE INDENIZADA ANTERIOR            OPERACIONAL                        —
PCLOGPKG_ESTOQUE                 QTINDENIZ   NUMBER(22,8)                                                                                                   QUANTIDADE INDENIZADA            OPERACIONAL                        —
PCLOGPKG_ESTOQUE             QTPENDENTEANT   NUMBER(22,8)                                                                                            QUANTIDADE PENDENTE ANTERIOR            OPERACIONAL                        —
PCLOGPKG_ESTOQUE                QTPENDENTE   NUMBER(22,8)                                                                                                     QUANTIDADE PENDENTE            OPERACIONAL                        —
PCLOGPKG_ESTOQUE           QTFRENTELOJAANT   NUMBER(22,8)                                                                                         QUANTIDADE FRENTE LOJA ANTERIOR            OPERACIONAL                        —
PCLOGPKG_ESTOQUE              QTFRENTELOJA   NUMBER(22,6)                                                                                                  QUANTIDADE FRENTE LOJA            OPERACIONAL                        —
PCLOGPKG_ESTOQUE                QTTRANSITO   NUMBER(22,8)                                                                                                  QUANTIDADE EM TRANSITO            OPERACIONAL                        —
PCLOGPKG_ESTOQUE             QTTRANSITOANT   NUMBER(22,8)                                                                                         QUANTIDADE EM TRANSITO ANTERIOR            OPERACIONAL                        —
PCLOGPKG_ESTOQUE            QTTRANSITOTV13   NUMBER(22,8)                                                                                                         QUANTIDADE TV13            OPERACIONAL                        —
PCLOGPKG_ESTOQUE         QTTRANSITOTV13ANT   NUMBER(22,8)                                                                                                QUANTIDADE TV13 ANTERIOR            OPERACIONAL                        —
PCLOGPKG_ESTOQUE                   NUMLOTE   VARCHAR2(15)                                                                                 Número do lote utilizado como parâmetro            OPERACIONAL                        —
PCLOGPKG_ESTOQUE        SEQUENCIA_INSERCAO   NUMBER(20,0)                                     Sequência de inserção dos registros na tabela de log. Criado para ordenar os dados.            OPERACIONAL                        —
PCLOGPKG_ESTOQUE        QTPARAMETROENTRADA   NUMBER(30,6)     Quantidade recebida pela função através de um parâmetro de entrada destinado a quantiade bloqueada, reservada, etc.            OPERACIONAL                        —
PCLOGPKG_ESTOQUE QTPARAMETROENTRADA_AVARIA   NUMBER(30,6)                          Quantidade recebida pela função através de um parâmetro de entrada para a quantidade avariada.            OPERACIONAL                        —
PCLOGPKG_ESTOQUE               CODDEPOSITO   NUMBER(10,0)                                                                                          Código do depósito movimentado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*