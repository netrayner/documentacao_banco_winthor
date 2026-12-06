# 📊 Tabela: PCRECFATURAECF

### Estrutura de Colunas e Restrições

        Tabela             Coluna Tipo/Tamanho                                                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRECFATURAECF           NUMCUPOM NUMBER(10,0)                                                                   Número do cupom.    CHAVE PRIMÁRIA (PK)                        —
PCRECFATURAECF      NUMSERIEEQUIP VARCHAR2(30)                                                                   Número de série.    CHAVE PRIMÁRIA (PK)                        —
PCRECFATURAECF          CODFILIAL  VARCHAR2(2)                                                                  Código da filial.    CHAVE PRIMÁRIA (PK)                        —
PCRECFATURAECF               DATA         DATE                                                                              Data.    CHAVE PRIMÁRIA (PK)                        —
PCRECFATURAECF          CODFUNCCX NUMBER(10,0)                                                             Código do funcionário.    CHAVE PRIMÁRIA (PK)                        —
PCRECFATURAECF      NUMTRANSVENDA NUMBER(10,0)                                                      Número da transação de venda.            OPERACIONAL                        —
PCRECFATURAECF          NUMPEDECF NUMBER(10,0)                                                                  Número do Pedido.            OPERACIONAL                        —
PCRECFATURAECF           NUMCAIXA  NUMBER(4,0)                                                                   Número do Caixa.    CHAVE PRIMÁRIA (PK)                        —
PCRECFATURAECF                NSU VARCHAR2(20)                                                         Número de Sequência Único.            OPERACIONAL                        —
PCRECFATURAECF          NUMFATURA VARCHAR2(10)                                                                  Número da Fatura.            OPERACIONAL                        —
PCRECFATURAECF              VALOR NUMBER(12,2)                                                                   Valor da Fatura.            OPERACIONAL                        —
PCRECFATURAECF          EXPORTADO  VARCHAR2(1)                                                                         Exportado.            OPERACIONAL                        —
PCRECFATURAECF       DTEXPORTACAO         DATE                                                                Data de Exportação.            OPERACIONAL                        —
PCRECFATURAECF         VENCIMENTO         DATE                                                      Data de Vencimento da fatura.            OPERACIONAL                        —
PCRECFATURAECF        DTPAGAMENTO         DATE                                                       Data de pagamento da fatura.            OPERACIONAL                        —
PCRECFATURAECF           DESCONTO NUMBER(10,2)                                                                Desconto na fatura.            OPERACIONAL                        —
PCRECFATURAECF NUMFECHAMENTOMOVCX NUMBER(10,0)                                                               Numero de fechamento            OPERACIONAL                        —
PCRECFATURAECF      DTMOVIMENTOCX         DATE                                                                 Data de fechamento            OPERACIONAL                        —
PCRECFATURAECF         TIPOFATURA  VARCHAR2(1)                                Tipo da fatura ('ARRECADACAO', 'TITULO', 'TRIBUTO')            OPERACIONAL                        —
PCRECFATURAECF              BANCO  VARCHAR2(1)                                                     Nome do banco do correspodente            OPERACIONAL                        —
PCRECFATURAECF      VALORORIGINAL NUMBER(10,2)                                                           Valor original da fatura            OPERACIONAL                        —
PCRECFATURAECF     VALORACRESCIMO NUMBER(10,2)                                          Valor de acréscimo informado no pagamento            OPERACIONAL                        —
PCRECFATURAECF        CODIGOBARRA VARCHAR2(55)                                              Código de barras usado para pagamento            OPERACIONAL                        —
PCRECFATURAECF           NSUSITEF VARCHAR2(20)                                                      NSU da transação de pagamento            OPERACIONAL                        —
PCRECFATURAECF    NSUCANCELAMENTO VARCHAR2(20)                                                   NSU da transação de cancelamento            OPERACIONAL                        —
PCRECFATURAECF  NSUCBCANCELAMENTO VARCHAR2(20)                                     NSU do correspondente bancário de cancelamento            OPERACIONAL                        —
PCRECFATURAECF       ORIGEMFATURA  VARCHAR2(1)                                      Origem da fatura ('WINTHOR','CORRESPONDENTE')            OPERACIONAL                        —
PCRECFATURAECF             STATUS  VARCHAR2(1)                                                              Efetuada ou cancelada            OPERACIONAL                        —
PCRECFATURAECF        CODIGOAUTCB VARCHAR2(40) Código impresso no rodapé do comprovante e utilizado pra reimpressão/cancelamento;            OPERACIONAL                        —
PCRECFATURAECF       VALORORGINAL NUMBER(10,2)                                                                                Sem descrição            OPERACIONAL                        —
PCRECFATURAECF  CODOPERRECARGACEL  NUMBER(5,0)                                                                                Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*