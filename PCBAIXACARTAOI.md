# 📊 Tabela: PCBAIXACARTAOI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBAIXAITEM | NUMBER(10,0) | Código do item da baixa | CHAVE PRIMÁRIA (PK) | — |
| CODBAIXACARTAO | NUMBER(10,0) | Código do cabeçalho da baixa | CHAVE ESTRANGEIRA (FK) | [PCBAIXACARTAOC](PCBAIXACARTAOC.md) |
| PARCELA | NUMBER(2,0) | Parcela da cobrança | OPERACIONAL | — |
| NUMCARTAO | VARCHAR2(30) | Número do cartão do cliente | OPERACIONAL | — |
| VALORPARCELA | NUMBER(12,6) | Valor da Parcela Bruta | OPERACIONAL | — |
| VALORPARCELALIQUIDO | NUMBER(18,6) | Valor da Parcela Líquida | OPERACIONAL | — |
| NSU | VARCHAR2(128) | Nsu da Transação | OPERACIONAL | — |
| NSUHOST | VARCHAR2(128) | Nsu Host da Transação | OPERACIONAL | — |
| DATA | DATE | Data da importação | OPERACIONAL | — |
| CODOPERADORA | VARCHAR2(10) | Código da operadora | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(20) | Número do lote quando tem antecipação | OPERACIONAL | — |
| CODREDE | VARCHAR2(10) | Código da rede | OPERACIONAL | — |
| CODBANDEIRA | VARCHAR2(10) | Código da bandeira do cartão | OPERACIONAL | — |
| CODAUTORIZACAO | VARCHAR2(15) | Código da autorização do cartão | OPERACIONAL | — |
| DATAANTECIPACAO | DATE | Data da antecipação do crédito | OPERACIONAL | — |
| DATACREDITO | DATE | Data do crédito | OPERACIONAL | — |
| TIPOPRODUTO | VARCHAR2(1) | Tipo do produto | OPERACIONAL | — |
| TAXA | NUMBER(12,6) | Valor da taxa | OPERACIONAL | — |
| DUPLIC | VARCHAR2(10) | Duplicata da cobrança | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Banco da baixa | OPERACIONAL | — |
| SITUACAO | VARCHAR2(60) | Situação da baixa | OPERACIONAL | — |
| MOTIVO | VARCHAR2(60) | Motivo da baixa | OPERACIONAL | — |
| STATUS | VARCHAR2(30) | Status da baixa | OPERACIONAL | — |
| VALORATUAL | NUMBER(10,0) | Valor atual do campo | OPERACIONAL | — |
| VALORANTERIOR | NUMBER(10,0) | Valor anterior do campo | OPERACIONAL | — |
| DTBAIXA | DATE | Data da baixa dos títulos | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação da venda | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| NUMTRANS | NUMBER(10,0) | Número da transação do lançamento do título | OPERACIONAL | — |
| DTEMISSAO | DATE | Data da emissão da prestação | OPERACIONAL | — |
| DTVENC | DATE | Data do vencimento da prestação | OPERACIONAL | — |
| CODBANCOPREST | VARCHAR2(4) | Banco que foi realizado a baixa | OPERACIONAL | — |
| MARGEM | NUMBER(4,2) | Campo indica o valor aceito na diferença durante a baixa automatica | OPERACIONAL | — |
| NUMCUPOM | NUMBER(15,0) | Indica o número do cupom fiscal | OPERACIONAL | — |
| IDTRANSACAO | VARCHAR2(30) | Id Transação | OPERACIONAL | — |
| CODESTABELECIMENTO | VARCHAR2(15) | Cod.Estabelecimento | OPERACIONAL | — |
| CODAGENCIA | VARCHAR2(6) | Cod.Agencia | OPERACIONAL | — |
| NUMCONTA | VARCHAR2(20) | Num.Conta | OPERACIONAL | — |
| VLRCOMISSAO | NUMBER(16,2) | Valor da Comissão da Adminstradora | OPERACIONAL | — |
| VLRTAXASERVICO | NUMBER(16,2) | Valor da taxa de serviço | OPERACIONAL | — |
| CODLOJASITEF | VARCHAR2(8) | Codigo da loja Sitef | OPERACIONAL | — |
| NUMRESUMO | VARCHAR2(22) | Numero do resumo de pagamento | OPERACIONAL | — |
| NUMCOMPROVANTE | VARCHAR2(12) | Número do Comprovante | OPERACIONAL | — |
| QTTOTALPARCELAS | NUMBER(3,0) | Qtd.total de parcelas | OPERACIONAL | — |
| CAPTURA | VARCHAR2(1) | Meio de Captura | OPERACIONAL | — |
| HORAVENDASITEF | VARCHAR2(6) | Hora venda no Sitef | OPERACIONAL | — |
| VLRPARCELALIQUIDOORIG | NUMBER(16,2) | Valor original da parcela Liquida | OPERACIONAL | — |
| DTVENDAORIGINAL | DATE | Data original da venda | OPERACIONAL | — |
| HORAVENDA | VARCHAR2(10) | Hora da venda | OPERACIONAL | — |
| NUMRESUMOUNICO | VARCHAR2(22) | Numero do resumo único | OPERACIONAL | — |
| INDARQUIVOREQ | VARCHAR2(1) | Indice do arquivo de retorno | OPERACIONAL | — |
| SEQREGISTROARQUIVO | VARCHAR2(6) | Seq.registro no arquivo | OPERACIONAL | — |
| TIPOREGISTRO | VARCHAR2(5) | Tipo de Registro do arquivo | OPERACIONAL | — |
| DATACREDITOORIGINAL | DATE | Data original do credito | OPERACIONAL | — |
| TIPOPROCESSAMENTO | VARCHAR2(40) | Tipo processamento | OPERACIONAL | — |
| PDV | VARCHAR2(9) | Ponto de venda | OPERACIONAL | — |
| R_VLTAXAADMINTRADORA | NUMBER(16,2) | Valor da taxa administradora do retorno | OPERACIONAL | — |
| R_VLRTAXASERVICO | NUMBER(16,2) | Valor da taxa seriviço do retorno | OPERACIONAL | — |
| R_VLTAXAADIANTAMENTO | NUMBER(16,2) | Valor da taxa de adiantamento do retorno | OPERACIONAL | — |
| S_VLTAXAADMINTRADORA | NUMBER(16,2) | Valor da taxa administradora do sistema | OPERACIONAL | — |
| S_VLPARCELA | NUMBER(16,2) | Valor da parcela considarada | OPERACIONAL | — |
| FILLER | VARCHAR2(1) | Filler | OPERACIONAL | — |
| PLANO | VARCHAR2(2) | Plano de pagamento | OPERACIONAL | — |
| TIPOTRANSACAO | NUMBER(2,0) | Tipo Transação | OPERACIONAL | — |
| DTENVIOBANCO | DATE | Data de envio para o banco | OPERACIONAL | — |
| SINALVLBRUTO | VARCHAR2(1) | Sinal do Valor bruto | OPERACIONAL | — |
| SINALVLCOMISSAO | VARCHAR2(1) | Sinal do valor da comissão | OPERACIONAL | — |
| SINALVLREJEITADO | VARCHAR2(1) | sinal do valor rejeitado | OPERACIONAL | — |
| VLREJEITADO | NUMBER(16,2) | valor rejeitado | OPERACIONAL | — |
| SINALVLLIQUIDO | VARCHAR2(1) | sinal do valor liquido | OPERACIONAL | — |
| STATUSPAGAMENTO | NUMBER(2,0) | status do pagamento | OPERACIONAL | — |
| QTDECVSACEITOS | NUMBER(6,0) | Quantidade de comprovantes vendas aceito | OPERACIONAL | — |
| QTDECVSREJEITADOS | NUMBER(6,0) | Quantidade de comprovantes vendas rejeitados | OPERACIONAL | — |
| IDREVENDA | VARCHAR2(1) | Id da revenda | OPERACIONAL | — |
| DTCAPTURATRASACAO | DATE | Data de captura da transação | OPERACIONAL | — |
| ORIGEMAJUSTE | VARCHAR2(3) | Origem do Ajuste | OPERACIONAL | — |
| VLCOMPLEMENTAR | NUMBER(16,2) | Valor complementar | OPERACIONAL | — |
| IDPRODUTOFINANCEIRO | VARCHAR2(1) | Id do produto financeiro | OPERACIONAL | — |
| NUMOPERACAOFINANCEIRA | NUMBER(9,0) | Número de operações financeiras | OPERACIONAL | — |
| SINALVLBRUTOANTECIPADO | VARCHAR2(1) | Sinal do valor bruto antecipado | OPERACIONAL | — |
| VLBRUTOANTECIPADO | NUMBER(16,2) | Valor bruto antecipado | OPERACIONAL | — |
| NUMUNICO | NUMBER(22,0) | Número único | OPERACIONAL | — |
| TARIFA | NUMBER(4,0) | Tarifa | OPERACIONAL | — |
| TXGARANTIA | VARCHAR2(2) | taxa de garantia | OPERACIONAL | — |
| NUMLOGICOTERMINAL | VARCHAR2(8) | Número logico do terminal | OPERACIONAL | — |
| USOCIELO | VARCHAR2(18) | Uso da Cielo | OPERACIONAL | — |
| TID | VARCHAR2(20) | TID | OPERACIONAL | — |
| DIGCARTAO | NUMBER(2,0) | Digito do cartao | OPERACIONAL | — |
| VLTOTALVENDA | NUMBER(16,2) | Valor Total da venda | OPERACIONAL | — |
| VLPROXPARCELA | NUMBER(16,2) | Valor da próxima parcela | OPERACIONAL | — |
| IDCARTAOEXTERIOR | NUMBER(4,0) | Id Cartão Exterior | OPERACIONAL | — |
| IDTAXAEMBARQUEVLENTRADA | VARCHAR2(2) | Id taxa de embarque valor entrada | OPERACIONAL | — |
| CODPEDIDO | VARCHAR2(20) | Código do pedido | OPERACIONAL | — |
| NUMUNICOTRANSACAO | VARCHAR2(29) | Número único da transação | OPERACIONAL | — |
| IDENTIFICADORPP | VARCHAR2(1) | Identificador PP | OPERACIONAL | — |
| PREST | VARCHAR2(4) | Prestação do título | OPERACIONAL | — |
| LINHA | VARCHAR2(1000) | Linha do Arquivo de Importação | OPERACIONAL | — |
| NUMCOO | NUMBER(9,0) | Número do Contador de Ordem de Operação (COO) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
