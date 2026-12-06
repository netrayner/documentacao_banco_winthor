# 📊 Tabela: PCMOVSALDORCA

### Estrutura de Colunas e Restrições

       Tabela           Coluna Tipo/Tamanho                                                                                                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVSALDORCA          CODUSUR  NUMBER(6,0)                                                                  Código do RCA. |Campo do tipo numérico, de tamanho 6, sem casas decimais.            OPERACIONAL                        —
PCMOVSALDORCA          VLSALDO NUMBER(12,6)                                                       Valor do saldo atual do RCA. |Campo do tipo numérico, de tamanho 12, com 6 decimais.            OPERACIONAL                        —
PCMOVSALDORCA       VLSALDOANT NUMBER(12,6)                                      Valor do saldo anterior a última atualização. |Campo do tipo numérico, de tamanho 12, com 6 decimais.            OPERACIONAL                        —
PCMOVSALDORCA             DATA         DATE                                                                                 Data e hora da movimentação do Saldo. |Campo do tipo data.            OPERACIONAL                        —
PCMOVSALDORCA          CODFUNC  NUMBER(6,0)                                    Código do funcionário que realizou a movimentação. |Campo do tipo numérico, de tamanho 6, sem decimais.            OPERACIONAL                        —
PCMOVSALDORCA           ROTINA  NUMBER(6,0)                                            Código da rotina que gerou a movimentação. |Campo do tipo numérico, de tamanho 6, sem decimais.            OPERACIONAL                        —
PCMOVSALDORCA             TIPO  VARCHAR2(1) Indica se é uma operação de Crédito (valor "D") ou de Débito (valor "C"). É assim mesmo, invertido. |Campo do tipo caracter, de tamanho 1.            OPERACIONAL                        —
PCMOVSALDORCA            VALOR NUMBER(12,6)                                                      Valor da movimentação gerada. |Campo do tipo numérico, de tamanho 12, com 6 decimais.            OPERACIONAL                        —
PCMOVSALDORCA        HISTORICO VARCHAR2(60)                                                          Histórico referente à alteração do Saldo. |Campo do tipo caracter, de tamanho 60.            OPERACIONAL                        —
PCMOVSALDORCA    NUMTRANSVENDA NUMBER(10,0)                                                                                    Número da transação de saída que gerou a movimentação.             OPERACIONAL                        —
PCMOVSALDORCA      NUMTRANSENT NUMBER(10,0)                                                                                  Número da transação de entrada que gerou a movimentação.             OPERACIONAL                        —
PCMOVSALDORCA           NUMPED NUMBER(10,0)                                                                                                                   Indica número do pedido.            OPERACIONAL                        —
PCMOVSALDORCA        VLRESERVA NUMBER(18,6)                                                                                                                          Valor da reserva.            OPERACIONAL                        —
PCMOVSALDORCA PERCSALDORESERVA  NUMBER(5,2)                                                                                                                  Percentual saldo reserva.            OPERACIONAL                        —
PCMOVSALDORCA       DTMXSALTER         DATE                                                                                                                                        Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*