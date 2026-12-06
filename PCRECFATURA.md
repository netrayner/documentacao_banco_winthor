# 📊 Tabela: PCRECFATURA

### Estrutura de Colunas e Restrições

     Tabela             Coluna Tipo/Tamanho                                                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRECFATURA               DATA         DATE                                                                    Data de Fatura.            OPERACIONAL                        —
PCRECFATURA          CODFUNCCX  NUMBER(8,0)                                                              Funcionário Checkout.            OPERACIONAL                        —
PCRECFATURA           NUMCAIXA  NUMBER(4,0)                                                                   Número do Caixa.            OPERACIONAL                        —
PCRECFATURA      NUMSERIEEQUIP VARCHAR2(30)                                                              Série do Equipamento.            OPERACIONAL                        —
PCRECFATURA          NUMPEDECF NUMBER(10,0)                                                              Número do Pedido ECF.            OPERACIONAL                        —
PCRECFATURA          NUMCARTAO VARCHAR2(20)                                                                  Número do Cartão.            OPERACIONAL                        —
PCRECFATURA              VALOR NUMBER(12,2)                                                                   Valor da Fatura.            OPERACIONAL                        —
PCRECFATURA             CODCLI  NUMBER(6,0)                                                       Código do Cliente da fatura.            OPERACIONAL                        —
PCRECFATURA          CODFILIAL  VARCHAR2(2)                                                        Código da Filial da Fatura.            OPERACIONAL                        —
PCRECFATURA           NUMCUPOM  NUMBER(6,0)                                                            Número do Cupom Fiscal.            OPERACIONAL                        —
PCRECFATURA                NSU VARCHAR2(20)                                                                        NSU fatura.            OPERACIONAL                        —
PCRECFATURA          NUMFATURA VARCHAR2(10)                                                                  Número da Fatura.            OPERACIONAL                        —
PCRECFATURA      NUMTRANSVENDA NUMBER(10,0)                                                               Número da transação.            OPERACIONAL                        —
PCRECFATURA          EXPORTADO  VARCHAR2(1)                                                                  Dados exportados.            OPERACIONAL                        —
PCRECFATURA       DTEXPORTACAO         DATE                                                                Data da Exportação.            OPERACIONAL                        —
PCRECFATURA         VENCIMENTO         DATE                                                                Data de Vencimento.            OPERACIONAL                        —
PCRECFATURA        DTPAGAMENTO         DATE                                                                 Data de Pagamento.            OPERACIONAL                        —
PCRECFATURA        CONSOLIDADO  VARCHAR2(1)                                                                       Consolidado.            OPERACIONAL                        —
PCRECFATURA           DESCONTO NUMBER(10,2)                                                                     Valor desconto            OPERACIONAL                        —
PCRECFATURA NUMFECHAMENTOMOVCX NUMBER(10,0)                                                               Numero de fechamento            OPERACIONAL                        —
PCRECFATURA      DTMOVIMENTOCX         DATE                                                                 Data de fechamento            OPERACIONAL                        —
PCRECFATURA         TIPOFATURA  VARCHAR2(1)                                Tipo da fatura ('ARRECADACAO', 'TITULO', 'TRIBUTO')            OPERACIONAL                        —
PCRECFATURA              BANCO  VARCHAR2(1)                                                     Nome do banco do correspodente            OPERACIONAL                        —
PCRECFATURA      VALORORIGINAL NUMBER(10,2)                                                           Valor original da fatura            OPERACIONAL                        —
PCRECFATURA     VALORACRESCIMO NUMBER(10,2)                                          Valor de acréscimo informado no pagamento            OPERACIONAL                        —
PCRECFATURA        CODIGOBARRA VARCHAR2(55)                                              Código de barras usado para pagamento            OPERACIONAL                        —
PCRECFATURA           NSUSITEF VARCHAR2(20)                                                      NSU da transação de pagamento            OPERACIONAL                        —
PCRECFATURA    NSUCANCELAMENTO VARCHAR2(20)                                                   NSU da transação de cancelamento            OPERACIONAL                        —
PCRECFATURA  NSUCBCANCELAMENTO VARCHAR2(20)                                     NSU do correspondente bancário de cancelamento            OPERACIONAL                        —
PCRECFATURA       ORIGEMFATURA  VARCHAR2(1)                                      Origem da fatura ('WINTHOR','CORRESPONDENTE')            OPERACIONAL                        —
PCRECFATURA             STATUS  VARCHAR2(1)                                                              Efetuada ou cancelada            OPERACIONAL                        —
PCRECFATURA        CODIGOAUTCB VARCHAR2(40) Código impresso no rodapé do comprovante e utilizado pra reimpressão/cancelamento;            OPERACIONAL                        —
PCRECFATURA       VALORORGINAL NUMBER(10,2)                                                                                Sem descrição            OPERACIONAL                        —
PCRECFATURA  CODOPERRECARGACEL  NUMBER(5,0)                                                                                Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*