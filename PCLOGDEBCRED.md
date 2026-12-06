# 📊 Tabela: PCLOGDEBCRED

### Estrutura de Colunas e Restrições

      Tabela                         Coluna  Tipo/Tamanho                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGDEBCRED                           DATA          DATE                                                   Data o lançamento            OPERACIONAL                        —
PCLOGDEBCRED                     DTBLOQUEIO          DATE                                                    Data do bloqueio            OPERACIONAL                        —
PCLOGDEBCRED                    DTBLOQCOMIS          DATE                                           Data bloqueio da comissão            OPERACIONAL                        —
PCLOGDEBCRED                        CODFUNC   NUMBER(8,0)                          Codigo do funcionário que fez o lançamento            OPERACIONAL                        —
PCLOGDEBCRED                         CODIGO   NUMBER(8,0)                                     Código do gerente ou supervisor            OPERACIONAL                        —
PCLOGDEBCRED                         ROTINA   NUMBER(6,0)                                                    Código da rotina            OPERACIONAL                        —
PCLOGDEBCRED                     VLCORRENTE  NUMBER(22,6)                                             Valor do conta corrente            OPERACIONAL                        —
PCLOGDEBCRED                      VLLIMCRED  NUMBER(22,6)                                          Valor do limite de crédito            OPERACIONAL                        —
PCLOGDEBCRED                  VLCORRENTEANT  NUMBER(22,6)                                    Valor do conta corrente anterior            OPERACIONAL                        —
PCLOGDEBCRED                   VLLIMCREDANT  NUMBER(22,6)                                 Valor do limite de crédito anterior            OPERACIONAL                        —
PCLOGDEBCRED                      HISTORICO VARCHAR2(300)                                             Histórico do lançamento            OPERACIONAL                        —
PCLOGDEBCRED                         NUMPED  NUMBER(10,0)                                           Número do pedido de venda            OPERACIONAL                        —
PCLOGDEBCRED                        POSICAO   VARCHAR2(1)                                          Posição do pedido de venda            OPERACIONAL                        —
PCLOGDEBCRED                  NUMTRANSVENDA  NUMBER(10,0)                                        Número da transação de venda            OPERACIONAL                        —
PCLOGDEBCRED                    NUMTRANSENT  NUMBER(10,0)                                      Número de transação de entrada            OPERACIONAL                        —
PCLOGDEBCRED                        CODPROD   NUMBER(6,0)                                                   Código do produto            OPERACIONAL                        —
PCLOGDEBCRED                         NUMSEQ  NUMBER(20,0)                                      Número de sequeência no pedido            OPERACIONAL                        —
PCLOGDEBCRED                     HISTORICO2 VARCHAR2(300)                                     Histório do motivo da lateração            OPERACIONAL                        —
PCLOGDEBCRED                    VLDIFERENCA  NUMBER(22,6)                   Valor da diferença entre o valor atual e anterior            OPERACIONAL                        —
PCLOGDEBCRED                      VLRESERVA  NUMBER(22,6)                                                    Valor da reserva            OPERACIONAL                        —
PCLOGDEBCRED               PERCSALDORESERVA  NUMBER(22,6)                                      Percentual do saldo da reserva            OPERACIONAL                        —
PCLOGDEBCRED                      CODFILIAL   VARCHAR2(2)                                                    Código da filial            OPERACIONAL                        —
PCLOGDEBCRED                         PVENDA  NUMBER(22,6)                                                      Preço de venda            OPERACIONAL                        —
PCLOGDEBCRED                             ST  NUMBER(22,6)                                                         Valor do ST            OPERACIONAL                        —
PCLOGDEBCRED                       PBASERCA  NUMBER(22,6)               Preço do PBASE rca, usando para comparação com pVENDA            OPERACIONAL                        —
PCLOGDEBCRED                     STPBASERCA  NUMBER(22,6)                                             ST do preço base do RCA            OPERACIONAL                        —
PCLOGDEBCRED                        PTABELA  NUMBER(22,6)                                                        Preço tabela            OPERACIONAL                        —
PCLOGDEBCRED                      STPTABELA  NUMBER(22,6)                                               ST do preço de tabela            OPERACIONAL                        —
PCLOGDEBCRED                         BONIFC  NUMBER(22,6)                                       Indica se o item o bonificado            OPERACIONAL                        —
PCLOGDEBCRED                             QT  NUMBER(22,6)                                               Quantidade do prdouto            OPERACIONAL                        —
PCLOGDEBCRED               USADEBCREDBRINDE   VARCHAR2(1)                                         Usa débito e crédito brinde            OPERACIONAL                        —
PCLOGDEBCRED      MOVIMENTACAOCONTACORRENTE   VARCHAR2(1)                                            Movimenta conta corrente            OPERACIONAL                        —
PCLOGDEBCRED        AUTORIZEDICAOITEMPEDMED   VARCHAR2(1)                   Autoriza edição no item do pedido do medicamentos            OPERACIONAL                        —
PCLOGDEBCRED  MOTIVOAUTORIZEDICAOITEMPEDMED VARCHAR2(200)       Movito da autorização da edição do item de pedido medicamento            OPERACIONAL                        —
PCLOGDEBCRED CODFUNCAUTORIZEDICAOITEMPEDMED   NUMBER(8,0)       Codigo do funcionário que editou o item do pedido medicamento            OPERACIONAL                        —
PCLOGDEBCRED              TIPOCONTACORRENTE   VARCHAR2(1) Tipo de conta corrente a ser movimentado: RCA,Gerente ou Supervisor            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*