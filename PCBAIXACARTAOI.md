# 📊 Tabela: PCBAIXACARTAOI

### Estrutura de Colunas e Restrições

        Tabela                  Coluna   Tipo/Tamanho                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBAIXACARTAOI            CODBAIXAITEM   NUMBER(10,0)                                             Código do item da baixa    CHAVE PRIMÁRIA (PK)                        —
PCBAIXACARTAOI          CODBAIXACARTAO   NUMBER(10,0)                                        Código do cabeçalho da baixa CHAVE ESTRANGEIRA (FK)             PCBAIXACARTAOC
PCBAIXACARTAOI                 PARCELA    NUMBER(2,0)                                                 Parcela da cobrança            OPERACIONAL                        —
PCBAIXACARTAOI               NUMCARTAO   VARCHAR2(30)                                         Número do cartão do cliente            OPERACIONAL                        —
PCBAIXACARTAOI            VALORPARCELA   NUMBER(12,6)                                              Valor da Parcela Bruta            OPERACIONAL                        —
PCBAIXACARTAOI     VALORPARCELALIQUIDO   NUMBER(18,6)                                            Valor da Parcela Líquida            OPERACIONAL                        —
PCBAIXACARTAOI                     NSU   VARCHAR2(15)                                                    Nsu da Transação            OPERACIONAL                        —
PCBAIXACARTAOI                 NSUHOST   VARCHAR2(15)                                               Nsu Host da Transação            OPERACIONAL                        —
PCBAIXACARTAOI                    DATA           DATE                                                  Data da importação            OPERACIONAL                        —
PCBAIXACARTAOI            CODOPERADORA   VARCHAR2(10)                                                 Código da operadora            OPERACIONAL                        —
PCBAIXACARTAOI                 NUMLOTE   VARCHAR2(20)                               Número do lote quando tem antecipação            OPERACIONAL                        —
PCBAIXACARTAOI                 CODREDE   VARCHAR2(10)                                                      Código da rede            OPERACIONAL                        —
PCBAIXACARTAOI             CODBANDEIRA   VARCHAR2(10)                                        Código da bandeira do cartão            OPERACIONAL                        —
PCBAIXACARTAOI          CODAUTORIZACAO   VARCHAR2(15)                                     Código da autorização do cartão            OPERACIONAL                        —
PCBAIXACARTAOI         DATAANTECIPACAO           DATE                                      Data da antecipação do crédito            OPERACIONAL                        —
PCBAIXACARTAOI             DATACREDITO           DATE                                                     Data do crédito            OPERACIONAL                        —
PCBAIXACARTAOI             TIPOPRODUTO    VARCHAR2(1)                                                     Tipo do produto            OPERACIONAL                        —
PCBAIXACARTAOI                    TAXA   NUMBER(12,6)                                                       Valor da taxa            OPERACIONAL                        —
PCBAIXACARTAOI                  DUPLIC   VARCHAR2(10)                                               Duplicata da cobrança            OPERACIONAL                        —
PCBAIXACARTAOI                CODBANCO    NUMBER(4,0)                                                      Banco da baixa            OPERACIONAL                        —
PCBAIXACARTAOI                SITUACAO   VARCHAR2(60)                                                   Situação da baixa            OPERACIONAL                        —
PCBAIXACARTAOI                  MOTIVO   VARCHAR2(60)                                                     Motivo da baixa            OPERACIONAL                        —
PCBAIXACARTAOI                  STATUS   VARCHAR2(30)                                                     Status da baixa            OPERACIONAL                        —
PCBAIXACARTAOI              VALORATUAL   NUMBER(10,0)                                                Valor atual do campo            OPERACIONAL                        —
PCBAIXACARTAOI           VALORANTERIOR   NUMBER(10,0)                                             Valor anterior do campo            OPERACIONAL                        —
PCBAIXACARTAOI                 DTBAIXA           DATE                                           Data da baixa dos títulos            OPERACIONAL                        —
PCBAIXACARTAOI           NUMTRANSVENDA   NUMBER(10,0)                                        Número da transação da venda            OPERACIONAL                        —
PCBAIXACARTAOI                  CODCLI    NUMBER(6,0)                                                   Código do cliente            OPERACIONAL                        —
PCBAIXACARTAOI                NUMTRANS   NUMBER(10,0)                         Número da transação do lançamento do título            OPERACIONAL                        —
PCBAIXACARTAOI               DTEMISSAO           DATE                                        Data da emissão da prestação            OPERACIONAL                        —
PCBAIXACARTAOI                  DTVENC           DATE                                     Data do vencimento da prestação            OPERACIONAL                        —
PCBAIXACARTAOI           CODBANCOPREST    VARCHAR2(4)                                     Banco que foi realizado a baixa            OPERACIONAL                        —
PCBAIXACARTAOI                  MARGEM    NUMBER(4,2) Campo indica o valor aceito na diferença durante a baixa automatica            OPERACIONAL                        —
PCBAIXACARTAOI                NUMCUPOM   NUMBER(10,0)                                     Indica o número do cupom fiscal            OPERACIONAL                        —
PCBAIXACARTAOI             IDTRANSACAO   VARCHAR2(30)                                                        Id Transação            OPERACIONAL                        —
PCBAIXACARTAOI      CODESTABELECIMENTO   VARCHAR2(15)                                                 Cod.Estabelecimento            OPERACIONAL                        —
PCBAIXACARTAOI              CODAGENCIA    VARCHAR2(6)                                                         Cod.Agencia            OPERACIONAL                        —
PCBAIXACARTAOI                NUMCONTA   VARCHAR2(20)                                                          Num.Conta             OPERACIONAL                        —
PCBAIXACARTAOI             VLRCOMISSAO   NUMBER(16,2)                                  Valor da Comissão da Adminstradora            OPERACIONAL                        —
PCBAIXACARTAOI          VLRTAXASERVICO   NUMBER(16,2)                                            Valor da taxa de serviço            OPERACIONAL                        —
PCBAIXACARTAOI            CODLOJASITEF    VARCHAR2(8)                                                Codigo da loja Sitef            OPERACIONAL                        —
PCBAIXACARTAOI               NUMRESUMO   VARCHAR2(22)                                       Numero do resumo de pagamento            OPERACIONAL                        —
PCBAIXACARTAOI          NUMCOMPROVANTE   VARCHAR2(12)                                               Número do Comprovante            OPERACIONAL                        —
PCBAIXACARTAOI         QTTOTALPARCELAS    NUMBER(3,0)                                               Qtd.total de parcelas            OPERACIONAL                        —
PCBAIXACARTAOI                 CAPTURA    VARCHAR2(1)                                                     Meio de Captura            OPERACIONAL                        —
PCBAIXACARTAOI          HORAVENDASITEF    VARCHAR2(6)                                                 Hora venda no Sitef            OPERACIONAL                        —
PCBAIXACARTAOI   VLRPARCELALIQUIDOORIG   NUMBER(16,2)                                   Valor original da parcela Liquida            OPERACIONAL                        —
PCBAIXACARTAOI         DTVENDAORIGINAL           DATE                                              Data original da venda            OPERACIONAL                        —
PCBAIXACARTAOI               HORAVENDA   VARCHAR2(10)                                                       Hora da venda            OPERACIONAL                        —
PCBAIXACARTAOI          NUMRESUMOUNICO   VARCHAR2(22)                                              Numero do resumo único            OPERACIONAL                        —
PCBAIXACARTAOI           INDARQUIVOREQ    VARCHAR2(1)                                        Indice do arquivo de retorno            OPERACIONAL                        —
PCBAIXACARTAOI      SEQREGISTROARQUIVO    VARCHAR2(6)                                             Seq.registro no arquivo            OPERACIONAL                        —
PCBAIXACARTAOI            TIPOREGISTRO    VARCHAR2(5)                                         Tipo de Registro do arquivo            OPERACIONAL                        —
PCBAIXACARTAOI     DATACREDITOORIGINAL           DATE                                            Data original do credito            OPERACIONAL                        —
PCBAIXACARTAOI       TIPOPROCESSAMENTO   VARCHAR2(40)                                                  Tipo processamento            OPERACIONAL                        —
PCBAIXACARTAOI                     PDV    VARCHAR2(9)                                                      Ponto de venda            OPERACIONAL                        —
PCBAIXACARTAOI    R_VLTAXAADMINTRADORA   NUMBER(16,2)                             Valor da taxa administradora do retorno            OPERACIONAL                        —
PCBAIXACARTAOI        R_VLRTAXASERVICO   NUMBER(16,2)                                   Valor da taxa seriviço do retorno            OPERACIONAL                        —
PCBAIXACARTAOI    R_VLTAXAADIANTAMENTO   NUMBER(16,2)                            Valor da taxa de adiantamento do retorno            OPERACIONAL                        —
PCBAIXACARTAOI    S_VLTAXAADMINTRADORA   NUMBER(16,2)                             Valor da taxa administradora do sistema            OPERACIONAL                        —
PCBAIXACARTAOI             S_VLPARCELA   NUMBER(16,2)                                        Valor da parcela considarada            OPERACIONAL                        —
PCBAIXACARTAOI                  FILLER    VARCHAR2(1)                                                              Filler            OPERACIONAL                        —
PCBAIXACARTAOI                   PLANO    VARCHAR2(2)                                                  Plano de pagamento            OPERACIONAL                        —
PCBAIXACARTAOI           TIPOTRANSACAO    NUMBER(2,0)                                                      Tipo Transação            OPERACIONAL                        —
PCBAIXACARTAOI            DTENVIOBANCO           DATE                                          Data de envio para o banco            OPERACIONAL                        —
PCBAIXACARTAOI            SINALVLBRUTO    VARCHAR2(1)                                                Sinal do Valor bruto            OPERACIONAL                        —
PCBAIXACARTAOI         SINALVLCOMISSAO    VARCHAR2(1)                                          Sinal do valor da comissão            OPERACIONAL                        —
PCBAIXACARTAOI        SINALVLREJEITADO    VARCHAR2(1)                                            sinal do valor rejeitado            OPERACIONAL                        —
PCBAIXACARTAOI             VLREJEITADO   NUMBER(16,2)                                                     valor rejeitado            OPERACIONAL                        —
PCBAIXACARTAOI          SINALVLLIQUIDO    VARCHAR2(1)                                              sinal do valor liquido            OPERACIONAL                        —
PCBAIXACARTAOI         STATUSPAGAMENTO    NUMBER(2,0)                                                 status do pagamento            OPERACIONAL                        —
PCBAIXACARTAOI          QTDECVSACEITOS    NUMBER(6,0)                            Quantidade de comprovantes vendas aceito            OPERACIONAL                        —
PCBAIXACARTAOI       QTDECVSREJEITADOS    NUMBER(6,0)                        Quantidade de comprovantes vendas rejeitados            OPERACIONAL                        —
PCBAIXACARTAOI               IDREVENDA    VARCHAR2(1)                                                       Id da revenda            OPERACIONAL                        —
PCBAIXACARTAOI       DTCAPTURATRASACAO           DATE                                        Data de captura da transação            OPERACIONAL                        —
PCBAIXACARTAOI            ORIGEMAJUSTE    VARCHAR2(3)                                                    Origem do Ajuste            OPERACIONAL                        —
PCBAIXACARTAOI          VLCOMPLEMENTAR   NUMBER(16,2)                                                  Valor complementar            OPERACIONAL                        —
PCBAIXACARTAOI     IDPRODUTOFINANCEIRO    VARCHAR2(1)                                            Id do produto financeiro            OPERACIONAL                        —
PCBAIXACARTAOI   NUMOPERACAOFINANCEIRA    NUMBER(9,0)                                     Número de operações financeiras            OPERACIONAL                        —
PCBAIXACARTAOI  SINALVLBRUTOANTECIPADO    VARCHAR2(1)                                     Sinal do valor bruto antecipado            OPERACIONAL                        —
PCBAIXACARTAOI       VLBRUTOANTECIPADO   NUMBER(16,2)                                              Valor bruto antecipado            OPERACIONAL                        —
PCBAIXACARTAOI                NUMUNICO   NUMBER(22,0)                                                        Número único            OPERACIONAL                        —
PCBAIXACARTAOI                  TARIFA    NUMBER(4,0)                                                              Tarifa            OPERACIONAL                        —
PCBAIXACARTAOI              TXGARANTIA    VARCHAR2(2)                                                    taxa de garantia            OPERACIONAL                        —
PCBAIXACARTAOI       NUMLOGICOTERMINAL    VARCHAR2(8)                                           Número logico do terminal            OPERACIONAL                        —
PCBAIXACARTAOI                USOCIELO   VARCHAR2(18)                                                        Uso da Cielo            OPERACIONAL                        —
PCBAIXACARTAOI                     TID   VARCHAR2(20)                                                                 TID            OPERACIONAL                        —
PCBAIXACARTAOI               DIGCARTAO    NUMBER(2,0)                                                    Digito do cartao            OPERACIONAL                        —
PCBAIXACARTAOI            VLTOTALVENDA   NUMBER(16,2)                                                Valor Total da venda            OPERACIONAL                        —
PCBAIXACARTAOI           VLPROXPARCELA   NUMBER(16,2)                                            Valor da próxima parcela            OPERACIONAL                        —
PCBAIXACARTAOI        IDCARTAOEXTERIOR    NUMBER(4,0)                                                  Id Cartão Exterior            OPERACIONAL                        —
PCBAIXACARTAOI IDTAXAEMBARQUEVLENTRADA    VARCHAR2(2)                                   Id taxa de embarque valor entrada            OPERACIONAL                        —
PCBAIXACARTAOI               CODPEDIDO   VARCHAR2(20)                                                    Código do pedido            OPERACIONAL                        —
PCBAIXACARTAOI       NUMUNICOTRANSACAO   VARCHAR2(29)                                           Número único da transação            OPERACIONAL                        —
PCBAIXACARTAOI         IDENTIFICADORPP    VARCHAR2(1)                                                    Identificador PP            OPERACIONAL                        —
PCBAIXACARTAOI                   PREST    VARCHAR2(4)                                                 Prestação do título            OPERACIONAL                        —
PCBAIXACARTAOI                   LINHA VARCHAR2(1000)                                      Linha do Arquivo de Importação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*