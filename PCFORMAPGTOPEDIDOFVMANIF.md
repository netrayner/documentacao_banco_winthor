# 📊 Tabela: PCFORMAPGTOPEDIDOFVMANIF

### Estrutura de Colunas e Restrições

                  Tabela         Coluna Tipo/Tamanho                                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFORMAPGTOPEDIDOFVMANIF      NUMPEDRCA NUMBER(10,0)                                        Indica o número do pedido            OPERACIONAL                        —
PCFORMAPGTOPEDIDOFVMANIF        CODUSUR NUMBER(10,0)                                      Indica o código do vendedor            OPERACIONAL                        —
PCFORMAPGTOPEDIDOFVMANIF     DTINCLUSAO         DATE                                       Data de inclusão do pedido            OPERACIONAL                        —
PCFORMAPGTOPEDIDOFVMANIF         CODCOB  VARCHAR2(4)                                                Indica a cobrança            OPERACIONAL                        —
PCFORMAPGTOPEDIDOFVMANIF       CODPLPAG  NUMBER(4,0)            Indica o plano de pagamento para determinada cobrança            OPERACIONAL                        —
PCFORMAPGTOPEDIDOFVMANIF         DTVENC         DATE                                      Indica a data de vencimento            OPERACIONAL                        —
PCFORMAPGTOPEDIDOFVMANIF          VALOR NUMBER(18,6)                                   Indica o valor para a cobrança            OPERACIONAL                        —
PCFORMAPGTOPEDIDOFVMANIF TIPOINTEGRACAO  NUMBER(4,0)                                    Indica o número de integração            OPERACIONAL                        —
PCFORMAPGTOPEDIDOFVMANIF CNPJCREDCARTAO VARCHAR2(20)                  Indica o CNPJ da operadora do cartão de crédito            OPERACIONAL                        —
PCFORMAPGTOPEDIDOFVMANIF NUMAUTORIZACAO VARCHAR2(30) Indica o número de autorização da operadora do cartão de crédito            OPERACIONAL                        —
PCFORMAPGTOPEDIDOFVMANIF       VLRTROCO NUMBER(18,6)                          Indica o valor de troco para a cobrança            OPERACIONAL                        —
PCFORMAPGTOPEDIDOFVMANIF      VLENTRADA NUMBER(16,3)              Indica o valor da entrada para a forma de pagamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*