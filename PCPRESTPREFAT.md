# 📊 Tabela: PCPRESTPREFAT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| AGRUPADO | VARCHAR2(1) | Indica se o título foi agrupado através da rotina 1515. | OPERACIONAL | — |
| ALINEA | NUMBER(2,0) | Qual a alinea do cheque | OPERACIONAL | — |
| ARQRETORNO | VARCHAR2(25) | Indica o nome do arquivo de retorno. | OPERACIONAL | — |
| BAIXACONCILIADA | VARCHAR2(1) | Indica se o título foi baixado com um lançamento DNI. | OPERACIONAL | — |
| BANDEIRACARTAO | NUMBER(3,0) | Bandeira do Cartão de Credito ou Debito | OPERACIONAL | — |
| BLOQDESDEMITENTEDIF | VARCHAR2(1) | Bloqueia desdobramento de emitentes diferentes. | OPERACIONAL | — |
| BOLETO | VARCHAR2(1) | Informa se já foi emitido boleto | OPERACIONAL | — |
| CARTORIO | VARCHAR2(1) | Indica se já foi enviado para cartório | OPERACIONAL | — |
| CGCCPFCH | VARCHAR2(18) | Identificação do CPF ou CPNJ do cheque | OPERACIONAL | — |
| CHEQUETERCEIRO | VARCHAR2(1) | Indica se e cheque de terceiro ou proprio. | OPERACIONAL | — |
| CNPJCISP | VARCHAR2(8) | CNPJ para CISP. | OPERACIONAL | — |
| CNPJCREDENCCARTAO | VARCHAR2(18) | CNPJ da operadora de cartão | OPERACIONAL | — |
| CODADMCARTAO | VARCHAR2(6) | Código da administradora que efetuou a transação. | OPERACIONAL | — |
| CODAGENTECOBRANCA | NUMBER(8,0) | Indica o código agente de cobrança. | OPERACIONAL | — |
| CODAUTORIZACAOTEF | NUMBER(30,0) | Código de autorização TEF | OPERACIONAL | — |
| CODBAIXA | NUMBER(8,0) | Campo para armazenar o código de autorização da venda TEF. | OPERACIONAL | — |
| CODBAIXACARTAOREDE | NUMBER(10,0) | Código de importação do arquivo de credito REDE | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Código do banco | OPERACIONAL | — |
| CODBANCOBAIXA | NUMBER(6,0) | Indica o código do banco o qual caixa foi acertado. | OPERACIONAL | — |
| CODBANCOCM | NUMBER(4,0) | Campo que informa o código do banco da cobrança magnética. | OPERACIONAL | — |
| CODBANCOCM2 | NUMBER(4,0) | Campo que informa o código do banco da cobrança magnética. | OPERACIONAL | — |
| CODBANCOCUSTODIA | NUMBER(4,0) | Código do banco no qual foi enviado para custódia | OPERACIONAL | — |
| CODBANCOVENDOR | NUMBER(4,0) | Código do banco VENDOR | OPERACIONAL | — |
| CODBANDEIRATEF | VARCHAR2(5) | Código da Bandeira do Cartão Tef. | OPERACIONAL | — |
| CODBARRA | VARCHAR2(44) | Campo que informa o código de barras do banco secundário. | OPERACIONAL | — |
| CODBARRA2 | VARCHAR2(44) | Indica o código do banco de custódia. | OPERACIONAL | — |
| CODBCOCUSTODIA | NUMBER(4,0) | Código do banco custódia | OPERACIONAL | — |
| CODBLOCO | NUMBER(7,0) | Código do bloco | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| CODCLICC | NUMBER(6,0) | Código cliente conta corrente. | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código da cobrança | OPERACIONAL | — |
| CODCOBBANCO | VARCHAR2(4) | Código da cobrança do banco | OPERACIONAL | — |
| CODCOBORIG | VARCHAR2(4) | Código da cobrança de origem | OPERACIONAL | — |
| CODCOBPOS | VARCHAR2(4) | Cobrança das parcelas a desdobrar, referente venda POS (Auto-Serviço). Informado na 409-Acerto Checkout. | OPERACIONAL | — |
| CODCOBRADOR | NUMBER(6,0) | Código do cobrador | OPERACIONAL | — |
| CODCOBSEFAZ | VARCHAR2(4) | Código de cobrança da SEFAZ | OPERACIONAL | — |
| CODCRED | NUMBER(10,0) | Código do Crédito utilizado no pagamento | OPERACIONAL | — |
| CODEDITAL | NUMBER(9,0) | Código Edital | OPERACIONAL | — |
| CODEMITENTEPEDIDO | NUMBER(8,0) | Código do emitente do pedido. | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do departamento | OPERACIONAL | — |
| CODESTABELECIMENTO | VARCHAR2(3) | Código do estabeleciomento | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Código da filial NF | OPERACIONAL | — |
| CODFILIALREC | VARCHAR2(2) | Código da filial de recebimento | OPERACIONAL | — |
| CODFUNCBORDERO | NUMBER(8,0) | Código funcionário que fez o borderô | OPERACIONAL | — |
| CODFUNCCHECKOUT | NUMBER(8,0) | Código do funcionário que fez o checkout | OPERACIONAL | — |
| CODFUNCCONCIL | NUMBER(8,0) | Campo para armazenar o código do funcionário que realizou a conciliação dos títulos. | OPERACIONAL | — |
| CODFUNCCONCILVENC | NUMBER(8,0) | Campo para armazenar o código do funcionário que realizou a conciliação de vencimento. | OPERACIONAL | — |
| CODFUNCCXMOT | NUMBER(8,0) | Código do funcionário que fez o acerto do caixa | OPERACIONAL | — |
| CODFUNCDESD | NUMBER(8,0) | Código do funcinonário que fez o desdobramento | OPERACIONAL | — |
| CODFUNCDESD1 | NUMBER(8,0) | Código do funcionário que fez o desdobramento | OPERACIONAL | — |
| CODFUNCDNICLI | NUMBER(10,0) | Código do funcionario que realizou a associação de DNI | OPERACIONAL | — |
| CODFUNCESTORNO | NUMBER(8,0) | Código do funcionário do estorno | OPERACIONAL | — |
| CODFUNCFECHA | NUMBER(8,0) | Código do funcionário que fechou o título | OPERACIONAL | — |
| CODFUNCINC | NUMBER(8,0) | Código do funcionário que fez a inclusão | OPERACIONAL | — |
| CODFUNCLIBERACAOENTREGA | NUMBER(8,0) | Código do funcionário que efetuou liberação de entrega do pedido na expedição. | OPERACIONAL | — |
| CODFUNCPRORROG | NUMBER(8,0) | Código do funcionário que prorrogou o título, na rotina 1231. | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código do funcionário que fez a ultima alteração | OPERACIONAL | — |
| CODFUNCVALE | NUMBER(8,0) | Código do funcionário do vale | OPERACIONAL | — |
| CODFUNCVEND | NUMBER(8,0) | Código do vendedor | OPERACIONAL | — |
| CODHISTVALE | NUMBER(4,0) | Código do histórico do vale | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Código do motorista | OPERACIONAL | — |
| CODOCORRBAIXA | NUMBER(4,0) | Código da ocorrência de baixa | OPERACIONAL | — |
| CODPORTADOR | NUMBER(8,0) | Código do portador | OPERACIONAL | — |
| CODPROFISSIONAL | NUMBER(6,0) | Indica o código profissional. | OPERACIONAL | — |
| CODSTATUSCOB | NUMBER(4,0) | indica a situação da cobrança do título | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(8,0) | Código do supervisor | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Indica o código do RCA | OPERACIONAL | — |
| CODUSUR2 | NUMBER(4,0) | Indica o código do primeiro profissional. | OPERACIONAL | — |
| CODUSUR3 | NUMBER(4,0) | Indica o código do segundo profissional. | OPERACIONAL | — |
| CODUSUR4 | NUMBER(6,0) | Indica o código do terceiro profissional. | OPERACIONAL | — |
| CODUSURANT | NUMBER(4,0) | Indica o código do RCA anterior. | OPERACIONAL | — |
| CODUSURPGCOMISSAO | NUMBER(8,0) | Usuário gerador da comissão definitiva na rotina 1248. | OPERACIONAL | — |
| COMPENSACAOBCO | NUMBER(3,0) | Compensação do banco | OPERACIONAL | — |
| CONTRATOVENDOR | NUMBER(10,0) | Contrato do Vendor | OPERACIONAL | — |
| CORRESPONDENTE | VARCHAR2(2) | Identifica de que forma fei realizada a transação de cartão TEF ou POS | OPERACIONAL | — |
| DADOSECF | VARCHAR2(1) | O valor [ M ] indica que os dados ECF foram informados manualmente. | OPERACIONAL | — |
| DATAHORAMINUTOBAIXA | DATE | Data, com hora e minuto, da baixa manual de títulos (1207). | OPERACIONAL | — |
| DIGITAO | VARCHAR2(1) | Digito verificador | OPERACIONAL | — |
| DTABERTURACONTA | DATE | Indica a data de abertura da conta. | OPERACIONAL | — |
| DTASSOCIADNICLI | DATE | Data de associação de DNI | OPERACIONAL | — |
| DTBAIXA | DATE | Data da baixa | OPERACIONAL | — |
| DTBAIXACRED | DATE | Indica a data e hora da baixa do crédito. | OPERACIONAL | — |
| DTBORDER | DATE | Data do borderô | OPERACIONAL | — |
| DTBORDERO | DATE | Data do borderô | OPERACIONAL | — |
| DTCANCEL | DATE | Data do cancelamento | OPERACIONAL | — |
| DTCONCIL | DATE | Campo para armazenar a data e hora de conciliação dos títulos. | OPERACIONAL | — |
| DTCONCILVENC | DATE | Campo para armazenar a data de conciliação do vencimento. | OPERACIONAL | — |
| DTCRIACAO | DATE | Indica a data de criação da parcela. | OPERACIONAL | — |
| DTCUSTODIA | DATE | Data que enviou para custódia | OPERACIONAL | — |
| DTCXMOT | DATE | Data do caixa de motorista | OPERACIONAL | — |
| DTCXMOTHHMMSS | DATE | Data/Hora/Min/Segundos do acerto do título. | OPERACIONAL | — |
| DTDEFAGENTE | DATE | Indica a data de transferência de agente. | OPERACIONAL | — |
| DTDESC | DATE | Indica a data em que o título recebeu um desconto | OPERACIONAL | — |
| DTDESCONTADO | DATE | Indica a data em que o cheque foi descontado. | OPERACIONAL | — |
| DTDESCONTOTITBCO | DATE | Indica data desconto do título do banco. | OPERACIONAL | — |
| DTDESD | DATE | Indica a data de desdobramento | OPERACIONAL | — |
| DTDEVOL | DATE | Data de devolução | OPERACIONAL | — |
| DTEMISSAO | DATE | Data de emissão | OPERACIONAL | — |
| DTEMISSAOORIG | DATE | Data de emissão de origem | OPERACIONAL | — |
| DTENVIOSERASA | DATE | Data de Envio para o Serasa. | OPERACIONAL | — |
| DTESTORNO | DATE | Data do estorno | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Data de exportação do servidor | OPERACIONAL | — |
| DTFECHA | DATE | Data do fechamento | OPERACIONAL | — |
| DTFECHAVENDOR | DATE | Data do fechamento Vendor | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Data  de importação do servidor principal | OPERACIONAL | — |
| DTIMPRESSAO | DATE | Data da impressão do boleto. | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão | OPERACIONAL | — |
| DTINCLUSAOMANUAL | DATE | Data da inclusão manual | OPERACIONAL | — |
| DTLANCCH | DATE | Data de lançamento do cheque | OPERACIONAL | — |
| DTLANCPRORROG | DATE | Data do lançamento de prorrogação | OPERACIONAL | — |
| DTLIBERACAOENTREGA | DATE | Data de liberação de entrega do pedido na expedição. | OPERACIONAL | — |
| DTLIBERACAOFECHAMENTO | DATE | Indica data de liberação do contas a receber no caixa varejo. | OPERACIONAL | — |
| DTMOVIMENTOCX | DATE | Data da movimentacao do caixa. | OPERACIONAL | — |
| DTPAG | DATE | Data do pagamento do título | OPERACIONAL | — |
| DTPAGCOMISSAO | DATE | Data de pagamento comisão do RCA. | OPERACIONAL | — |
| DTPAGCOMISSAO2 | DATE | Data de pagamento comisão do primeiro profissional. | OPERACIONAL | — |
| DTPAGCOMISSAO3 | DATE | Data de pagamento comisão do segundo profissional. | OPERACIONAL | — |
| DTPAGCOMISSAO4 | DATE | Data de pagamento comisão do terceiro profissional. | OPERACIONAL | — |
| DTPAGCOMISSAOPROF | DATE | Indica a data pagamento comissão profissional. | OPERACIONAL | — |
| DTPROCESSAMENTO | DATE | Indica a data de processamento do arquivo de remessa/retorno. | OPERACIONAL | — |
| DTRECEBIMENTOPREVISTO | DATE | Data de recebimento previsto. | OPERACIONAL | — |
| DTREGCARTEIRA | DATE | Data de registro da carteira | OPERACIONAL | — |
| DTREMVENDOR | DATE | Data de remessa do vendor | OPERACIONAL | — |
| DTRETIRADASERASA | DATE | Apresenta a data em que o lançamento foi enviado para exclusão ao serasa | OPERACIONAL | — |
| DTSAIDA | DATE | Data de saída | OPERACIONAL | — |
| DTTRANSACAOCC | DATE | Data de transação do cartão de crédito | OPERACIONAL | — |
| DTULTALTER | DATE | Data da ultima alteração | OPERACIONAL | — |
| DTULTESTORNO | DATE | Data do ultimo estorno | OPERACIONAL | — |
| DTVENC | DATE | Data de vencimento | OPERACIONAL | — |
| DTVENCANTERIOR | DATE | Indica data de vencimento (original) que foi prorrogada na 1231. | OPERACIONAL | — |
| DTVENCORIG | DATE | Data de vencimento original | OPERACIONAL | — |
| DTVENCVALE | DATE | Data do vencimento do vale, quando a cobrança do título é DEBM, DEBV ou DBFU. | OPERACIONAL | — |
| DTVENDOR | DATE | Data do vendor | OPERACIONAL | — |
| DUPLIC | NUMBER(10,0) | Número do título | OPERACIONAL | — |
| DVAGENCIA | NUMBER(1,0) | Digito verificador da agência | OPERACIONAL | — |
| DVCHEQUE | NUMBER(1,0) | Digito verificador do cheque | OPERACIONAL | — |
| DVCOB | NUMBER(1,0) | Digito verificador da cobrança | OPERACIONAL | — |
| DVCONTA | NUMBER(1,0) | Digito verificador da conta | OPERACIONAL | — |
| ENVIADOQIS | VARCHAR2(1) | Valores enviados para o sistema QIS | OPERACIONAL | — |
| EQUIPLANC | VARCHAR2(64) | Equipamento de lançamento que alterou o registro | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Exportado servidor | OPERACIONAL | — |
| FACTORING | VARCHAR2(1) | Indica se é do serviço de factoring | OPERACIONAL | — |
| FUNCLANC | VARCHAR2(30) | Funcionário logado que alterou o registro | OPERACIONAL | — |
| GERACAORAZAOAUXILIAR | VARCHAR2(1) | Indica que já foi importado na geração do Razão Auxiliar (rotina 1050). | OPERACIONAL | — |
| HASH | VARCHAR2(32) | Hash da validação dos campos do processo de cancelar desdobramento. | OPERACIONAL | — |
| HISTORIGDESDOBRAMENTO | VARCHAR2(1000) | Historico de origem do desdobramento do título. | OPERACIONAL | — |
| HOBPERCOMMOT | NUMBER(8,4) | Indica o percentual de comissão para motorista. | OPERACIONAL | — |
| HOBPERCOMSUP | NUMBER(8,4) | Indica o percentual de comissão para supervisor. | OPERACIONAL | — |
| HORADESD | NUMBER(2,0) | Hora de desdobramento | OPERACIONAL | — |
| HORAESTORNO | NUMBER(2,0) | Indica a hora do estorno. | OPERACIONAL | — |
| HORAFECHA | NUMBER(2,0) | Hora do fechamento | OPERACIONAL | — |
| IDCOB | NUMBER(6,0) | Recebe o identificador da cobrança. | OPERACIONAL | — |
| IDPAGAMENTO | NUMBER(10,0) | Código do ID do Pagamento Gerado | OPERACIONAL | — |
| IDPAGAMENTOLOCAL | NUMBER(10,0) | Código do ID do Pagamento Gerado quando não há intenet | OPERACIONAL | — |
| IDRESPFISCAL | NUMBER(10,0) | Código do ID da resposta fiscal gerada | OPERACIONAL | — |
| IDTITULO | NUMBER(6,0) | Recebe o identificador do título. | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Importado do servidor | OPERACIONAL | — |
| LINHADIG | VARCHAR2(65) | Linha digitavel | OPERACIONAL | — |
| LINHADIG2 | VARCHAR2(65) | Campo utilizado para informar a linha digitável do banco secundário. | OPERACIONAL | — |
| MINUTODESD | NUMBER(2,0) | Minuto de desdobramento | OPERACIONAL | — |
| MINUTOESTORNO | NUMBER(2,0) | Indica o minuto do estorno. | OPERACIONAL | — |
| MINUTOFECHA | NUMBER(2,0) | Minuto do fechamento | OPERACIONAL | — |
| NOMEARQUIVO | VARCHAR2(2000) | Indica o nome do arquivo + extensão do arquivo de remessa/retorno. | OPERACIONAL | — |
| NOSSONUMBCO | VARCHAR2(30) | Nosso número do banco | OPERACIONAL | — |
| NOSSONUMBCO2 | VARCHAR2(30) | Campo que informa o nossonumbanco do banco secundário. | OPERACIONAL | — |
| NSUHOST | VARCHAR2(15) | Número do NSUHOST transação de cartão | OPERACIONAL | — |
| NSUTEF | VARCHAR2(128) | Número de controle vinculado ao cartão (número de controle do TEF). Gravado na rotina 2075 ao emitir venda TEF DLL e em seguida exportado pela procedure do servidor. | OPERACIONAL | — |
| NUMAGENCIA | NUMBER(4,0) | Número da agência | OPERACIONAL | — |
| NUMASSOCDNI | NUMBER(10,0) | Número de associação de DNI com titulos | OPERACIONAL | — |
| NUMBANCO | NUMBER(4,0) | Número do banco | OPERACIONAL | — |
| NUMBORDERO | NUMBER(10,0) | Número do borderô | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Número da caixa fiscal | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do carregamento | OPERACIONAL | — |
| NUMCARANTERIOR | NUMBER(8,0) | Número do carregamento anterior | OPERACIONAL | — |
| NUMCARTAO | VARCHAR2(30) | Campo para armazenar o número do cartão. | OPERACIONAL | — |
| NUMCARTAOCRM | VARCHAR2(19) | Número do cartão CRM | OPERACIONAL | — |
| NUMCHECKOUT | NUMBER(8,0) | Número do checkout | OPERACIONAL | — |
| NUMCHEQUE | NUMBER(8,0) | Número cheque | OPERACIONAL | — |
| NUMCONTACORRENTE | NUMBER(10,0) | Número da conta corrente | OPERACIONAL | — |
| NUMCUSTODIA | NUMBER(10,0) | Número da custódia | OPERACIONAL | — |
| NUMDIASCARENCIA | NUMBER(4,0) | Número de dias de carência | OPERACIONAL | — |
| NUMDIASPRAZOPROTESTO | NUMBER(4,0) | Número d dias de prazo para protesto | OPERACIONAL | — |
| NUMECF | NUMBER(10,0) | Número ECF | OPERACIONAL | — |
| NUMFECHAMENTOMOVCX | NUMBER(10,0) | Numero do fechamento da movimentacao | OPERACIONAL | — |
| NUMLOTECARTAOTEF | VARCHAR2(40) | Campo para armazenar o número do lote gerado para conciliação de cartões. | OPERACIONAL | — |
| NUMLOTECUSTODIA | NUMBER(8,0) | Número do lote de custódia | OPERACIONAL | — |
| NUMNEGOCIACAO | NUMBER(12,0) | Número da negociação de compra referente a este contas a receber. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |
| NUMPROTOCOLOCHQ | VARCHAR2(50) | Numero protocolo da consulta Cheque | OPERACIONAL | — |
| NUMRECIBO | NUMBER(6,0) | Número do Recibo | OPERACIONAL | — |
| NUMREMESSA | NUMBER(7,0) | Indica o número da remessa enviada ao banco. | OPERACIONAL | — |
| NUMRESUMO | VARCHAR2(22) | Número do resumo operadora de cartão | OPERACIONAL | — |
| NUMSEQRETORNO | NUMBER(6,0) | Número do resumo operadora de cartão | OPERACIONAL | — |
| NUMTRANS | NUMBER(8,0) | Número de transação | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número de transação da nota fiscal de entrada. | OPERACIONAL | — |
| NUMTRANSENTDEVCLI | NUMBER(10,0) | Número de transação de entrada de devolução de cliente | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação de venda de títulos de ST. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSVENDAST | NUMBER(10,0) | Número de transação de venda | OPERACIONAL | — |
| NUMTRANSVENDOR | NUMBER(8,0) | Número de transação do vendor | OPERACIONAL | — |
| OBS | VARCHAR2(100) | Observação do título | OPERACIONAL | — |
| OBS2 | VARCHAR2(100) | Observação do título | OPERACIONAL | — |
| OBSCUSTODIA | VARCHAR2(100) | Indica a observação custodia. | OPERACIONAL | — |
| OBSFINANC | VARCHAR2(200) | Observação financeira | OPERACIONAL | — |
| OBSTITULO | VARCHAR2(1000) | Observação do título | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Operação | OPERACIONAL | — |
| ORIGEMBOLETO | VARCHAR2(2) | Campo para armazenar a origem da geração do boleto bancário. Padrão do campo será nulo. | OPERACIONAL | — |
| PARCELAMENTOTEF | VARCHAR2(1) | Indica se os títulos foram gravados de acordo com o parcelamento da transação TEF. | OPERACIONAL | — |
| PASTAARQUIVOBOLETO | VARCHAR2(2000) | Diretório (caminho completo do arquivo) onde será gerado o arquivo PDF do Boleto | OPERACIONAL | — |
| PDV | VARCHAR2(9) | Número do PDV operadora de cartão | OPERACIONAL | — |
| PERCOM | NUMBER(15,5) | Percentual de comissão | OPERACIONAL | — |
| PERCOM2 | NUMBER(8,5) | Percentual de comissão 2 | OPERACIONAL | — |
| PERCOM3 | NUMBER(8,5) | Percentual de comissão 3 | OPERACIONAL | — |
| PERCOM4 | NUMBER(8,5) | Indica a comissão do terceiro profissional. | OPERACIONAL | — |
| PERCOMSUP | NUMBER(8,4) | Percentual de comissão do supervisor | OPERACIONAL | — |
| PERDESC | NUMBER(6,2) | Percentual de desconto | OPERACIONAL | — |
| PERMITEESTORNO | VARCHAR2(1) | Indica se será permitido estornar o título. | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Número da parcela | CHAVE PRIMÁRIA (PK) | — |
| PRESTTEF | NUMBER(2,0) | Número da parcela original. | OPERACIONAL | — |
| PROTESTO | VARCHAR2(1) | Título em protesto. | OPERACIONAL | — |
| QTPARCELASPOS | NUMBER(3,0) | Quantidade de parcelas a desdobrar, referente venda POS (Auto-Serviço). Informado na 409-Acerto Checkout. | OPERACIONAL | — |
| RAZAOCREDENCCARTAO | VARCHAR2(60) | Razão Social da Credenciadora do Cartão | OPERACIONAL | — |
| RESPONSAVELPAG | VARCHAR2(1) | Responsável pelo pagamento | OPERACIONAL | — |
| ROTDESD | NUMBER(4,0) | Rotina desdobramento | OPERACIONAL | — |
| ROTINADESD | VARCHAR2(100) | Rotina que efetuou o desdobramento do título | OPERACIONAL | — |
| ROTINAFECHA | VARCHAR2(100) | Rotina que efetuou o fechamento do título | OPERACIONAL | — |
| ROTINAINSERT | VARCHAR2(100) | Rotina de inserção do registro | OPERACIONAL | — |
| ROTINALANC | NUMBER(4,0) | Indica a rotina de lançamento do título: 306 ou 2075. | OPERACIONAL | — |
| ROTINALANCULTALT | VARCHAR2(48) | Ultima rotina que alterou o registro | OPERACIONAL | — |
| ROTINAPAG | VARCHAR2(100) | Rotina que efetuou o pagamento do título | OPERACIONAL | — |
| SERIALPOS | VARCHAR2(20) | Código do Serial do Equipamento POS | OPERACIONAL | — |
| SOMATXBOLETO | VARCHAR2(1) | Somar tarifa ao valor do boleto. | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status credito do título. | OPERACIONAL | — |
| STATUSSCI | VARCHAR2(2) | Gravar Status do titulo referente a rotina 1271 | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo do título | OPERACIONAL | — |
| TIPOESTORNO | VARCHAR2(1) | Tipo de estorno | OPERACIONAL | — |
| TIPOOPERACAOTEF | VARCHAR2(4) | Tipo de Operação de Cartão Tef. | OPERACIONAL | — |
| TIPOPORTADOR | VARCHAR2(1) | Tipo de portador | OPERACIONAL | — |
| TIPOPRORROG | VARCHAR2(1) | Tipo de prorrogação | OPERACIONAL | — |
| TIPOVENDORDESC | VARCHAR2(1) | Tipo da negociação vendor ou desconto. Se o tipo da negociação é vendor(V) ou desconto(D) | OPERACIONAL | — |
| TXPERM | NUMBER(10,2) | Taxa de juros | OPERACIONAL | — |
| TXPERMPREVISTO | NUMBER(14,2) | Juros previsto. | OPERACIONAL | — |
| TXPERMPREVREAL | NUMBER(14,2) | Juros previsto que o cliente realmente deve. | OPERACIONAL | — |
| TXVENDORBCO | NUMBER(14,6) | Taxa de vendor do banco | OPERACIONAL | — |
| TXVENDORCLI | NUMBER(14,6) | Taxa do vendor cliente | OPERACIONAL | — |
| VALOR | NUMBER(10,2) | Valor do título | OPERACIONAL | — |
| VALORDESC | NUMBER(10,2) | Valor do desconto | OPERACIONAL | — |
| VALORDESCORIG | NUMBER(10,2) | Valor de desconto original do título. | OPERACIONAL | — |
| VALORESTORNO | NUMBER(18,6) | Valor Estornado do Título (será menor ou igual ao valor pago). | OPERACIONAL | — |
| VALORLIQCOM | NUMBER(14,2) | Valor liquido da comissão | OPERACIONAL | — |
| VALORLIQCOMSUP | NUMBER(18,6) | Valor liquido da comissão por suporvisor | OPERACIONAL | — |
| VALORMULTA | NUMBER(10,2) | Valor de multa do título | OPERACIONAL | — |
| VALORORIG | NUMBER(12,2) | Valor original | OPERACIONAL | — |
| VERSAOHASH | NUMBER(10,0) | Versão do algoritmo do campo HASH | OPERACIONAL | — |
| VLCONTRATOVENDOR | NUMBER(10,2) | Valor do contrato de vendor | OPERACIONAL | — |
| VLCUSTODOCVENDOR | NUMBER(10,2) | Valor do custo do documento vendor | OPERACIONAL | — |
| VLDEVOL | NUMBER(14,2) | Valor da devolução | OPERACIONAL | — |
| VLRCOFINSORGPUB | NUMBER(14,2) | Vlr. COFINS órgãos públicos. | OPERACIONAL | — |
| VLRCONTSOCIALORGPUB | NUMBER(14,2) | Vlr. CS órgãos públicos. | OPERACIONAL | — |
| VLRDESPBANCARIAS | NUMBER(14,2) | Vlr. Desp.Bancárias. | OPERACIONAL | — |
| VLRDESPCARTORAIS | NUMBER(14,2) | Vlr. Desp. Cartorais. | OPERACIONAL | — |
| VLRICMSRETORGPUB | NUMBER(14,2) | Vlr. ICMSRET órgãos públicos. | OPERACIONAL | — |
| VLRIMPRENDAORGPUB | NUMBER(14,2) | Vlr. IR órgãos públicos. | OPERACIONAL | — |
| VLROUTRASDEDUCOESORGPUB | NUMBER(14,2) | Vlr. Outras deduções órgãos públicos. | OPERACIONAL | — |
| VLROUTROSACRESC | NUMBER(14,2) | Valor outros acréscimos. | OPERACIONAL | — |
| VLRPISORGPUB | NUMBER(14,2) | Vlr. PIS órgãos públicos. | OPERACIONAL | — |
| VLRTOTDESPESASEJUROS | NUMBER(14,2) | Valor de outras despesas do título | OPERACIONAL | — |
| VLTROCO | NUMBER(18,6) | Indica o valor do troco para aquela cobrança. | OPERACIONAL | — |
| VLTXBOLETO | NUMBER(12,2) | Valor da taxa do boleto | OPERACIONAL | — |
| VLTXIOF | NUMBER(14,6) | Valor da taxa de IOF | OPERACIONAL | — |
| VLTXIOFCOMPLEMENTAR | NUMBER(12,4) | Valor taxa IOF complementar. | OPERACIONAL | — |
| VLTXVENDOR | NUMBER(14,6) | Valor da taxa do vendor | OPERACIONAL | — |
| VPAGO | NUMBER(10,2) | Valor pago | OPERACIONAL | — |
| NUMOS | NUMBER(20,0) | Número da ordem de serviço | OPERACIONAL | — |
| DATACONSOLIDACAOPREFAT | DATE | Data Consolidação Pré Faturamento | OPERACIONAL | — |
| CREDPAGCOMISSMED | VARCHAR2(1) | Se Crédito paga Comissão Medicamento | OPERACIONAL | — |
| TIPOOPEREDITAL | VARCHAR2(1) | Tipo de Operação do Edital | OPERACIONAL | — |
| PERCOMLIQ | NUMBER(8,5) | Indica o percentual de comissão líquido | OPERACIONAL | — |
| VALORENTFUT | NUMBER(10,2) | Valor utilizado para notas fiscais de entrega futuraTV7 no processo home center quando houver Nfce. | OPERACIONAL | — |
| NUMTRANSPAGDIGITAL | VARCHAR2(50) | Número identificador da transação do pagamento digital | OPERACIONAL | — |
| VALORCOMTROCO | NUMBER(16,3) | VALOR DESTINADO AO TROCO DA VENDA | OPERACIONAL | — |
| CNPJPAG | VARCHAR2(14) | CNPJ Pagador | OPERACIONAL | — |
| UFPAG | VARCHAR2(2) | UF Pagador | OPERACIONAL | — |
| CNPJRECEB | VARCHAR2(14) | CNPJ Recebedor | OPERACIONAL | — |
| IDTERMPAG | VARCHAR2(40) | ID terminal de pagamento | OPERACIONAL | — |
| NSUPAGDIGITAL | VARCHAR2(50) | NSUPAGDIGITAL | OPERACIONAL | — |
| HUBNUMCAIXAPADRAO | NUMBER(4,0) | Caixa padrão para Pagamento Digital | OPERACIONAL | — |
| TIPOCORBAN | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| PROCESSADORTRANSPAGDIGITAL | VARCHAR2(50) | ID de processamento da transação | OPERACIONAL | — |
| CARTEIRADIGITAL | VARCHAR2(1) | Carteira Digital | OPERACIONAL | — |
| NOMECARTEIRADIGITAL | VARCHAR2(50) | Nome da Carteira Digital | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(255) | Código MD-5 | OPERACIONAL | — |
| CARTAOCRM | VARCHAR2(19) | Número cartão CRM | OPERACIONAL | — |
| CODAUTORICREDTEF | VARCHAR2(15) | Código de autorização TEF | OPERACIONAL | — |
| CODAUTTEF | VARCHAR2(15) | Código de autorização TEF | OPERACIONAL | — |
| CODIGOCONTRAVALE | NUMBER(10,0) | Código do crédito gerado como contra-vale | OPERACIONAL | — |
| CODINSTDOACAOTEF | NUMBER(6,0) | Código da Instituição de Caridade, rotina 2070, para doação de troco via TEF | OPERACIONAL | — |
| CODPAGTONFCE | NUMBER(2,0) | Código da Forma de Pagamento. | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| NUMCCF | NUMBER(8,0) | Indica o número do CCF. | OPERACIONAL | — |
| NUMGIFTCARD | NUMBER(25,0) | Número do cartão giftcard. | OPERACIONAL | — |
| NUMGNF | NUMBER(10,0) | Geral de operação não fiscal | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
