# 📊 Tabela: PCPREST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(9,0) | Descricao coluna CODCLI | OPERACIONAL | [PCCLIENT](../core/PCCLIENT.md) (lógica) |
| PREST | VARCHAR2(2) | Prestação | CHAVE PRIMÁRIA (PK) | — |
| DUPLIC | NUMBER(10,0) | Número da duplicata (parcela) | OPERACIONAL | — |
| VALOR | NUMBER(10,2) | Valor | OPERACIONAL | — |
| DTVENC | DATE | Data de vencimento | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código da cobrança | OPERACIONAL | [PCCOB](../core/PCCOB.md) (lógica) |
| VPAGO | NUMBER(10,2) | Valor pago | OPERACIONAL | — |
| TXPERM | NUMBER(10,2) | Taxa de permanência / juros | OPERACIONAL | — |
| DTPAG | DATE | Data de pagamento | OPERACIONAL | — |
| DTEMISSAO | DATE | Data de emissão | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Tipo de operação | OPERACIONAL | — |
| DTDESC | DATE | 25/05/2011 - v.16.0.5.22 - 133287 | OPERACIONAL | — |
| PERDESC | NUMBER(6,2) | Percentual de desconto | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| STATUS | VARCHAR2(1) | Status credito do título. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do RCA (vendedor) | OPERACIONAL | [PCUSUARI](../core/PCUSUARI.md) (lógica) |
| VALORDESC | NUMBER(10,2) | Valor do desconto | OPERACIONAL | — |
| DTULTALTER | DATE | Data da ultima alteração | OPERACIONAL | — |
| BOLETO | VARCHAR2(1) | Boleto bancário | OPERACIONAL | — |
| NUMBANCO | NUMBER(4,0) | Número do banco | OPERACIONAL | — |
| NUMAGENCIA | NUMBER(4,0) | Número da agência | OPERACIONAL | — |
| NUMCHEQUE | NUMBER(8,0) | Número do cheque | OPERACIONAL | — |
| DTLANCCH | DATE | Data de lançamento do cheque | OPERACIONAL | — |
| DTBAIXA | DATE | Data da baixa | OPERACIONAL | — |
| CODBAIXA | NUMBER(8,0) | Campo para armazenar o código de autorização da venda TEF. | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do carregamento | OPERACIONAL | [PCCARREG](../vendas/PCCARREG.md) (lógica) |
| DTDESD | DATE | Data de desdobramento do título (data) | OPERACIONAL | — |
| DTFECHA | DATE | Data de fechamento da carga. | OPERACIONAL | — |
| NOSSONUMBCO | VARCHAR2(30) | Nosso número do banco | OPERACIONAL | — |
| OBS | VARCHAR2(100) | Observação | OPERACIONAL | — |
| ALINEA | NUMBER(2,0) | Qual a alinea do cheque | OPERACIONAL | — |
| NUMTRANS | NUMBER(8,0) | Número da Transação | OPERACIONAL | — |
| VLDEVOL | NUMBER(14,2) | Valor de devolução da nota do título | OPERACIONAL | — |
| DTDEVOL | DATE | Data de devolução da nota do título (data) | OPERACIONAL | — |
| DTLANCPRORROG | DATE | Data do lançamento de prorrogação | OPERACIONAL | — |
| DTVENCORIG | DATE | Data de Venc Original | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(8,0) | Código do supervisor | OPERACIONAL | [PCSUPERV](../core/PCSUPERV.md) (lógica) |
| CODBANCO | NUMBER(4,0) | Código do banco | OPERACIONAL | [PCBANCO](../core/PCBANCO.md) (lógica) |
| CODCOBBANCO | VARCHAR2(4) | Código da cobrança do banco | OPERACIONAL | — |
| DTCXMOT | DATE | Data do caixa de motorista | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo | OPERACIONAL | — |
| LINHADIG | VARCHAR2(65) | Linha digitavel | OPERACIONAL | — |
| CODBARRA | VARCHAR2(44) | Código de barras | OPERACIONAL | — |
| DTBORDER | DATE | Data do borderô | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda | CHAVE PRIMÁRIA (PK) | [PCNFSAID](../vendas/PCNFSAID.md) (lógica) |
| CODFUNCCXMOT | NUMBER(8,0) | Código do funcionário que fez o acerto do caixa | OPERACIONAL | — |
| CODFUNCFECHA | NUMBER(8,0) | Código do funcionário do fechamento | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| VALORORIG | NUMBER(12,2) | Valor original | OPERACIONAL | — |
| CODCOBORIG | VARCHAR2(4) | Cod. Cobrança Original | OPERACIONAL | [PCCOB](../core/PCCOB.md) (lógica) |
| CODEPTO | NUMBER(6,0) | Código do departamento | OPERACIONAL | — |
| OBS2 | VARCHAR2(100) | Observação linha 2 | OPERACIONAL | — |
| NUMTRANSVENDOR | NUMBER(8,0) | Número de transação do vendor | OPERACIONAL | — |
| TXVENDORCLI | NUMBER(14,6) | Taxa do vendor cliente | OPERACIONAL | — |
| DTVENDOR | DATE | Data do vendor | OPERACIONAL | — |
| TXVENDORBCO | NUMBER(14,6) | Taxa de vendor do banco | OPERACIONAL | — |
| DTFECHAVENDOR | DATE | Data do fechamento Vendor | OPERACIONAL | — |
| PERCOM | NUMBER(15,5) | Descricao coluna PERCOM | OPERACIONAL | — |
| VALORLIQCOM | NUMBER(14,2) | Valor liquido da comissão | OPERACIONAL | — |
| VLTXBOLETO | NUMBER(12,2) | TAXA DO BOLETO DA FORMA DE PAGAMENTO DO PEDIDO. | OPERACIONAL | — |
| TIPOPRORROG | VARCHAR2(1) | Tipo de prorrogação | OPERACIONAL | — |
| DTSAIDA | DATE | Data de saída | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Filial Virtual | OPERACIONAL | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| NOSSONUMBCO2 | VARCHAR2(30) | Campo que informa o nossonumbanco do banco secundário. | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Código do motorista | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| CODFUNCVALE | NUMBER(8,0) | Código do funcionário do vale | OPERACIONAL | — |
| CODHISTVALE | NUMBER(4,0) | Código do histórico do vale | OPERACIONAL | — |
| TIPOESTORNO | VARCHAR2(1) | Tipo de estorno | OPERACIONAL | — |
| DTESTORNO | DATE | Data do estorno | OPERACIONAL | — |
| CODBANCOCUSTODIA | NUMBER(4,0) | Código do banco no qual foi enviado para custódia | OPERACIONAL | — |
| DTCUSTODIA | DATE | Data que enviou para custódia | OPERACIONAL | — |
| NUMCUSTODIA | NUMBER(10,0) | Número da custódia | OPERACIONAL | — |
| DTPAGCOMISSAO | DATE | Data de pagamento da comissão | OPERACIONAL | — |
| DVCOB | NUMBER(1,0) | Digito verificador da cobrança | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Codfuncultalter | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| DTREGCARTEIRA | DATE | Data de registro da carteira | OPERACIONAL | — |
| NUMTRANSENTDEVCLI | NUMBER(10,0) | Número de transação de entrada de devolução de cliente | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | [PCPEDC](../vendas/PCPEDC.md) (lógica) |
| DTINCLUSAO | DATE | Data de inclusão do registro | OPERACIONAL | — |
| CODFUNCINC | NUMBER(8,0) | Funcionário de Inclusão | OPERACIONAL | — |
| CODFUNCDESD | NUMBER(8,0) | Indica o código do usuário do desdobramento | OPERACIONAL | — |
| DTULTESTORNO | DATE | Data do ultimo estorno | OPERACIONAL | — |
| CODFUNCESTORNO | NUMBER(8,0) | Código do funcionário que estornou o bloqueio. | OPERACIONAL | — |
| CODFUNCDESD1 | NUMBER(8,0) | Código do funcionário que fez o desdobramento | OPERACIONAL | — |
| CONTRATOVENDOR | NUMBER(10,0) | Contrato do Vendor | OPERACIONAL | — |
| DTREMVENDOR | DATE | Data de remessa do vendor | OPERACIONAL | — |
| CODFUNCVEND | NUMBER(8,0) | Código do vendedor | OPERACIONAL | — |
| NUMCONTACORRENTE | NUMBER(10,0) | Numero da conta corrente | OPERACIONAL | — |
| HORADESD | NUMBER(2,0) | Hora de desdobramento | OPERACIONAL | — |
| MINUTODESD | NUMBER(2,0) | Minuto de desdobramento | OPERACIONAL | — |
| HORAFECHA | NUMBER(2,0) | Hora do fechamento | OPERACIONAL | — |
| MINUTOFECHA | NUMBER(2,0) | Minuto do fechamento | OPERACIONAL | — |
| CGCCPFCH | VARCHAR2(18) | CGC ou CPF do cheque | OPERACIONAL | — |
| CODUSUR2 | NUMBER(4,0) | Indica o código do primeiro profissional. | OPERACIONAL | [PCUSUARI](../core/PCUSUARI.md) (lógica) |
| NUMCHECKOUT | NUMBER(8,0) | Número do Caixa | OPERACIONAL | — |
| CODFUNCCHECKOUT | NUMBER(8,0) | Código do funcionário do Caixa | OPERACIONAL | — |
| COMPENSACAOBCO | NUMBER(3,0) | Compensação do banco | OPERACIONAL | — |
| NUMLOTECUSTODIA | NUMBER(8,0) | Número do lote de custódia | OPERACIONAL | — |
| DVAGENCIA | NUMBER(1,0) | Digito Verificador Agencia | OPERACIONAL | — |
| DVCONTA | NUMBER(1,0) | Digito verificador da conta | OPERACIONAL | — |
| DVCHEQUE | NUMBER(1,0) | Digito verificador do cheque | OPERACIONAL | — |
| CODUSUR3 | NUMBER(4,0) | Indica o código do segundo profissional. | OPERACIONAL | [PCUSUARI](../core/PCUSUARI.md) (lógica) |
| ROTDESD | NUMBER(4,0) | Rotina desdobramento | OPERACIONAL | — |
| PERCOM2 | NUMBER(8,5) | Indica a comissão do primeiro profissional. | OPERACIONAL | — |
| PERCOM3 | NUMBER(8,5) | Indica a comissão do segundo profissional. | OPERACIONAL | — |
| CODBANCOVENDOR | NUMBER(4,0) | Código do banco VENDOR | OPERACIONAL | — |
| TIPOPORTADOR | VARCHAR2(1) | Tipo de portador | OPERACIONAL | — |
| CODPORTADOR | NUMBER(8,0) | Código do portador | OPERACIONAL | — |
| CODOCORRBAIXA | NUMBER(4,0) | Código da ocorrência de baixa | OPERACIONAL | — |
| DIGITAO | VARCHAR2(1) | Digito verificador | OPERACIONAL | — |
| NUMBORDERO | NUMBER(10,0) | Número de borderô do título | OPERACIONAL | — |
| DTBORDERO | DATE | Data do borderô | OPERACIONAL | — |
| CODFUNCBORDERO | NUMBER(8,0) | Código funcionário que fez o borderô | OPERACIONAL | — |
| OBSFINANC | VARCHAR2(200) | Observação financeira | OPERACIONAL | — |
| VLTXVENDOR | NUMBER(14,6) | Valor da taxa do vendor | OPERACIONAL | — |
| VLTXIOF | NUMBER(14,6) | Valor da taxa de IOF | OPERACIONAL | — |
| NUMDIASCARENCIA | NUMBER(4,0) | Número de dias de carência | OPERACIONAL | — |
| NUMDIASPRAZOPROTESTO | NUMBER(4,0) | Número d dias de prazo para protesto | OPERACIONAL | — |
| CODBANCOCM | NUMBER(4,0) | Código do banco da CM. | OPERACIONAL | — |
| PERCOMSUP | NUMBER(8,4) | Percentual de comissão do supervisor | OPERACIONAL | — |
| VALORLIQCOMSUP | NUMBER(18,6) | Valor liquido da comissão por suporvisor | OPERACIONAL | — |
| VLCONTRATOVENDOR | NUMBER(10,2) | Valor do contrato de vendor | OPERACIONAL | — |
| VLCUSTODOCVENDOR | NUMBER(10,2) | Valor de custo do documento | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento | OPERACIONAL | — |
| CARTORIO | VARCHAR2(1) | Indica se já foi enviado para cartório | OPERACIONAL | — |
| CODBLOCO | NUMBER(7,0) | Código do bloco | OPERACIONAL | — |
| CODCOBRADOR | NUMBER(6,0) | Código do cobrador | OPERACIONAL | — |
| NUMRECIBO | NUMBER(6,0) | Número do Recibo | OPERACIONAL | — |
| CODESTABELECIMENTO | VARCHAR2(3) | Cod.Estabelecimento | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Número do caixa fiscal | OPERACIONAL | — |
| NUMNEGOCIACAO | NUMBER(12,0) | Número da negociação de compra referente a este contas a receber. | OPERACIONAL | — |
| VALORDESCORIG | NUMBER(10,2) | Valor de desconto original do título. | OPERACIONAL | — |
| NSUTEF | VARCHAR2(128) | Número de controle vinculado ao cartão (número de controle do TEF). Gravado na rotina 2075 ao emitir venda TEF DLL e em seguida exportado pela procedure do servidor. | OPERACIONAL | — |
| DTVENCVALE | DATE | Data do vencimento do vale, quando a cobrança do título é DEBM, DEBV ou DBFU. | OPERACIONAL | — |
| GERACAORAZAOAUXILIAR | VARCHAR2(1) | Indica que já foi importado na geração do Razão Auxiliar (rotina 1050). | OPERACIONAL | — |
| NUMECF | NUMBER(10,0) | Número ECF | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Data de exportação do servidor | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Exportado servidor | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Importado do servidor | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Data de importação do servidor principal. | OPERACIONAL | — |
| AGRUPADO | VARCHAR2(1) | Indica se o título foi agrupado através da rotina 1515. | OPERACIONAL | — |
| CODADMCARTAO | VARCHAR2(6) | Código da administradora que efetuou a transação. | OPERACIONAL | — |
| PRESTTEF | NUMBER(2,0) | Número da parcela original. | OPERACIONAL | — |
| PARCELAMENTOTEF | VARCHAR2(1) | Indica se os títulos foram gravados de acordo com o parcelamento da transação TEF. | OPERACIONAL | — |
| CODUSURPGCOMISSAO | NUMBER(8,0) | Usuário gerador da comissão definitiva na rotina 1248. | OPERACIONAL | — |
| DTEMISSAOORIG | DATE | Data de Emissão Original do Título, gravado no desdobramento do Acerto de Checkout (409). | OPERACIONAL | — |
| ORIGEMBOLETO | VARCHAR2(2) | Campo para armazenar a origem da geração do boleto bancário. Padrão do campo será nulo. | OPERACIONAL | — |
| TIPOOPERACAOTEF | VARCHAR2(4) | Tipo de Operação de Cartão Tef. | OPERACIONAL | — |
| CODBANDEIRATEF | VARCHAR2(5) | Código da Bandeira do Cartão Tef. | OPERACIONAL | — |
| BLOQDESDEMITENTEDIF | VARCHAR2(1) | Bloqueia desdobramento de emitentes diferentes. | OPERACIONAL | — |
| CODAUTORIZACAOTEF | NUMBER(30,0) | Campo para armazenar o código de autorização da venda TEF. | OPERACIONAL | — |
| NUMCARTAO | VARCHAR2(30) | Campo para armazenar o número do cartão. | OPERACIONAL | — |
| NUMLOTECARTAOTEF | VARCHAR2(40) | Campo para armazenar o número do lote gerado para conciliação de cartões. | OPERACIONAL | — |
| BAIXACONCILIADA | VARCHAR2(1) | Indica se o título foi baixado com um lançamento DNI. | OPERACIONAL | — |
| CODFUNCCONCIL | NUMBER(8,0) | Campo para armazenar o código do funcionário que realizou a conciliação dos títulos. | OPERACIONAL | — |
| DTCONCIL | DATE | Campo para armazenar a data e hora de conciliação dos títulos. | OPERACIONAL | — |
| DTCONCILVENC | DATE | Campo para armazenar a data de conciliação do vencimento. | OPERACIONAL | — |
| CODFUNCCONCILVENC | NUMBER(8,0) | Campo para armazenar o código do funcionário que realizou a conciliação de vencimento. | OPERACIONAL | — |
| SOMATXBOLETO | VARCHAR2(1) | Somar tarifa ao valor do boleto. | OPERACIONAL | — |
| PERMITEESTORNO | VARCHAR2(1) | Indica se será permitido estornar o título. | OPERACIONAL | — |
| VALORESTORNO | NUMBER(18,6) | Valor Estornado do Título (será menor ou igual ao valor pago). | OPERACIONAL | — |
| CODEMITENTEPEDIDO | NUMBER(8,0) | Código do emitente do pedido. | OPERACIONAL | — |
| DTDESCONTOTITBCO | DATE | Indica data desconto do título do banco. | OPERACIONAL | — |
| DATAHORAMINUTOBAIXA | DATE | Data, com hora e minuto, da baixa manual de títulos (1207). | OPERACIONAL | — |
| DTPAGCOMISSAOPROF | DATE | Indica a data pagamento comissão profissional. | OPERACIONAL | — |
| DTCRIACAO | DATE | Indica a data de criação da parcela. | OPERACIONAL | — |
| CHEQUETERCEIRO | VARCHAR2(1) | Indica se e cheque de terceiro ou proprio. | OPERACIONAL | — |
| HORAESTORNO | NUMBER(2,0) | Indica a hora do estorno. | OPERACIONAL | — |
| MINUTOESTORNO | NUMBER(2,0) | Indica o minuto do estorno. | OPERACIONAL | — |
| DTINCLUSAOMANUAL | DATE | Indica a data e hora da baixa do crédito. | OPERACIONAL | — |
| DTBAIXACRED | DATE | Indica a data e hora da baixa do crédito. | OPERACIONAL | — |
| QTPARCELASPOS | NUMBER(3,0) | Quantidade de parcelas a desdobrar, referente venda POS (Auto-Serviço). Informado na 409-Acerto Checkout. | OPERACIONAL | — |
| CODCOBPOS | VARCHAR2(4) | Cobrança das parcelas a desdobrar, referente venda POS (Auto-Serviço). Informado na 409-Acerto Checkout. | OPERACIONAL | — |
| DTLIBERACAOFECHAMENTO | DATE | Indica data de liberação do contas a receber no caixa varejo. | OPERACIONAL | — |
| CODBARRA2 | VARCHAR2(44) | Campo que informa o código de barras do banco secundário. | OPERACIONAL | — |
| CODBANCOCM2 | NUMBER(4,0) | Campo que informa o código do banco da cobrança magnética. | OPERACIONAL | — |
| LINHADIG2 | VARCHAR2(65) | Campo utilizado para informar a linha digitável do banco secundário. | OPERACIONAL | — |
| DTVENCANTERIOR | DATE | Indica data de vencimento (original) que foi prorrogada na 1231. | OPERACIONAL | — |
| CODAGENTECOBRANCA | NUMBER(8,0) | Indica o código agente de cobrança. | OPERACIONAL | — |
| DTDEFAGENTE | DATE | Indica a data de transferência de agente. | OPERACIONAL | — |
| DTPROCESSAMENTO | DATE | Indica a data de processamento do arquivo de remessa/retorno. | OPERACIONAL | — |
| NUMREMESSA | NUMBER(7,0) | Indica o número da remessa enviada ao banco. | OPERACIONAL | — |
| NOMEARQUIVO | VARCHAR2(2000) | Indica o nome do arquivo + extensão do arquivo de remessa/retorno. | OPERACIONAL | — |
| CODBCOCUSTODIA | NUMBER(4,0) | Indica o código do banco de custódia. | OPERACIONAL | — |
| OBSCUSTODIA | VARCHAR2(100) | Indica a observação custodia. | OPERACIONAL | — |
| DTDESCONTADO | DATE | Indica a data em que o cheque foi descontado. | OPERACIONAL | — |
| DTABERTURACONTA | DATE | Indica a data de abertura da conta. | OPERACIONAL | — |
| CODUSURANT | NUMBER(4,0) | Indica o código do RCA anterior. | OPERACIONAL | — |
| CODFUNCPRORROG | NUMBER(8,0) | Código do funcionário que prorrogou o título, na rotina 1231. | OPERACIONAL | — |
| HOBPERCOMSUP | NUMBER(8,4) | Indica o percentual de comissão para supervisor. | OPERACIONAL | — |
| HOBPERCOMMOT | NUMBER(8,4) | Indica o percentual de comissão para motorista. | OPERACIONAL | — |
| CODUSUR4 | NUMBER(6,0) | Indica o código do terceiro profissional. | OPERACIONAL | — |
| PERCOM4 | NUMBER(8,5) | Indica a comissão do terceiro profissional. | OPERACIONAL | — |
| DTPAGCOMISSAO2 | DATE | Data de pagamento comisão do primeiro profissional. | OPERACIONAL | — |
| DTPAGCOMISSAO3 | DATE | Data de pagamento comisão do segundo profissional. | OPERACIONAL | — |
| DTPAGCOMISSAO4 | DATE | Data de pagamento comisão do segundo profissional. | OPERACIONAL | — |
| CODBANCOBAIXA | NUMBER(6,0) | Indica o código do banco o qual caixa foi acertado. | OPERACIONAL | — |
| NUMCARANTERIOR | NUMBER(8,0) | Indica o numero do carregamento anterior. | OPERACIONAL | — |
| CODPROFISSIONAL | NUMBER(6,0) | Indica o código profissional. | OPERACIONAL | — |
| NUMSEQRETORNO | NUMBER(6,0) | Indica o número da posição do título no arquivo de retorno. | OPERACIONAL | — |
| ARQRETORNO | VARCHAR2(25) | Indica o nome do arquivo de retorno. | OPERACIONAL | — |
| IDTITULO | NUMBER(6,0) | Recebe o identificador do título. | OPERACIONAL | — |
| IDCOB | NUMBER(6,0) | Recebe o identificador da cobrança. | OPERACIONAL | — |
| DTENVIOSERASA | DATE | Data de Envio para o Serasa. | OPERACIONAL | — |
| DTLIBERACAOENTREGA | DATE | Data de liberação de entrega do pedido na expedição. | OPERACIONAL | — |
| CODFUNCLIBERACAOENTREGA | NUMBER(8,0) | Código do funcionário que efetuou liberação de entrega do pedido na expedição. | OPERACIONAL | — |
| DADOSECF | VARCHAR2(1) | O valor [ M ] indica que os dados ECF foram informados manualmente. | OPERACIONAL | — |
| ROTINALANC | NUMBER(4,0) | Indica a rotina de lançamento do título: 306 ou 2075. | OPERACIONAL | — |
| PROTESTO | VARCHAR2(1) | Título em protesto. | OPERACIONAL | — |
| DTCXMOTHHMMSS | DATE | Data/Hora/Min/Segundos do acerto do título. | OPERACIONAL | — |
| VLRDESPBANCARIAS | NUMBER(14,2) | Vlr. Desp.Bancárias. | OPERACIONAL | — |
| VLRDESPCARTORAIS | NUMBER(14,2) | Vlr. Desp. Cartorais. | OPERACIONAL | — |
| VLRIMPRENDAORGPUB | NUMBER(14,2) | Vlr. IR órgãos públicos. | OPERACIONAL | — |
| VLRCONTSOCIALORGPUB | NUMBER(14,2) | Vlr. CS órgãos públicos. | OPERACIONAL | — |
| VLRPISORGPUB | NUMBER(14,2) | Vlr. PIS órgãos públicos. | OPERACIONAL | — |
| VLRCOFINSORGPUB | NUMBER(14,2) | Vlr. COFINS órgãos públicos. | OPERACIONAL | — |
| VLRICMSRETORGPUB | NUMBER(14,2) | Vlr. ICMSRET órgãos públicos. | OPERACIONAL | — |
| VLROUTRASDEDUCOESORGPUB | NUMBER(14,2) | Vlr. Outras deduções órgãos públicos. | OPERACIONAL | — |
| VLTXIOFCOMPLEMENTAR | NUMBER(12,4) | Valor taxa IOF complementar. | OPERACIONAL | — |
| VLRTOTDESPESASEJUROS | NUMBER(14,2) | Valor de outras despesas do título | OPERACIONAL | — |
| CNPJCISP | VARCHAR2(8) | CNPJ para CISP. | OPERACIONAL | — |
| DTRETIRADASERASA | DATE | Apresenta a data em que o lançamento foi enviado para exclusão ao serasa | OPERACIONAL | — |
| NUMTRANSVENDAST | NUMBER(10,0) | Número de transação de venda de títulos de ST. | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número de transação da nota fiscal de entrada. | OPERACIONAL | [PCNFENT](../compras/PCNFENT.md) (lógica) |
| VLROUTROSACRESC | NUMBER(14,2) | Valor outros acréscimos. | OPERACIONAL | — |
| RESPONSAVELPAG | VARCHAR2(1) | Responsável pelo pagamento | OPERACIONAL | — |
| NUMASSOCDNI | NUMBER(10,0) | Número de associação de DNI com titulos | OPERACIONAL | — |
| DTASSOCIADNICLI | DATE | Data de associação de DNI | OPERACIONAL | — |
| CODFUNCDNICLI | NUMBER(10,0) | Código do funcionario que realizou a associação de DNI | OPERACIONAL | — |
| EQUIPLANC | VARCHAR2(64) | Equipamento de lançamento que alterou o registro | OPERACIONAL | — |
| ROTINALANCULTALT | VARCHAR2(48) | Ultima rotina que alterou o registro | OPERACIONAL | — |
| FUNCLANC | VARCHAR2(30) | Funcionário logado que alterou o registro | OPERACIONAL | — |
| STATUSSCI | VARCHAR2(2) | Gravar Status do titulo referente a rotina 1271 | OPERACIONAL | — |
| ENVIADOQIS | VARCHAR2(1) | Valores enviados para o sistema QIS | OPERACIONAL | — |
| CODSTATUSCOB | NUMBER(4,0) | indica a situação da cobrança do título | OPERACIONAL | — |
| TXPERMPREVISTO | NUMBER(14,2) | Juros previsto. | OPERACIONAL | — |
| DTRECEBIMENTOPREVISTO | DATE | Data de recebimento previsto. | OPERACIONAL | — |
| TXPERMPREVREAL | NUMBER(14,2) | Juros previsto que o cliente realmente deve. | OPERACIONAL | — |
| OBSTITULO | VARCHAR2(1000) | Observação do título | OPERACIONAL | — |
| HISTORIGDESDOBRAMENTO | VARCHAR2(1000) | Historico de origem do desdobramento do título. | OPERACIONAL | — |
| CODCRED | NUMBER(10,0) | Código do Crédito utilizado no pagamento | OPERACIONAL | — |
| NUMCARTAOCRM | VARCHAR2(19) | Número do cartão CRM | OPERACIONAL | — |
| NSUHOST | VARCHAR2(15) | Número do NSUHOST transação de cartão | OPERACIONAL | — |
| NUMFECHAMENTOMOVCX | NUMBER(10,0) | Numero do fechamento da movimentacao | OPERACIONAL | — |
| DTMOVIMENTOCX | DATE | Data da movimentacao do caixa. | OPERACIONAL | — |
| CODAUTORICREDTEF | VARCHAR2(15) | Código de autorização TEF | OPERACIONAL | — |
| NUMSERIESAT | VARCHAR2(13) | Número de série equipamento SAT | OPERACIONAL | — |
| DTTRANSACAOCC | DATE | Data de transação do cartão de crédito | OPERACIONAL | — |
| DTIMPRESSAO | DATE | Data da impressão do boleto. | OPERACIONAL | — |
| CODFILIALREC | VARCHAR2(2) | Código da filial de recebimento | OPERACIONAL | — |
| CODCLICC | NUMBER(6,0) | Código cliente conta corrente. | OPERACIONAL | — |
| TIPOVENDORDESC | VARCHAR2(1) | Tipo da negociação vendor ou desconto. Se o tipo da negociação é vendor(V) ou desconto(D) | OPERACIONAL | — |
| CORRESPONDENTE | VARCHAR2(2) | Identifica de que forma fei realizada a transação de cartão TEF ou POS | OPERACIONAL | — |
| ROTINAPAG | VARCHAR2(100) | Rotina que efetuou o pagamento do título | OPERACIONAL | — |
| ROTINAFECHA | VARCHAR2(100) | Rotina que efetuou o fechamento do título | OPERACIONAL | — |
| ROTINADESD | VARCHAR2(100) | Rotina que efetuou o desdobramento do título | OPERACIONAL | — |
| CNPJCREDENCCARTAO | VARCHAR2(18) | CNPJ da operadora de cartão | OPERACIONAL | — |
| NUMRESUMO | VARCHAR2(22) | Número do resumo operadora de cartão | OPERACIONAL | — |
| PDV | VARCHAR2(9) | Número do PDV operadora de cartão | OPERACIONAL | — |
| CODBAIXACARTAOREDE | NUMBER(10,0) | Código de importação do arquivo de credito REDE | OPERACIONAL | — |
| ROTINAINSERT | VARCHAR2(100) | Rotina de inserção do registro | OPERACIONAL | — |
| CODEDITAL | NUMBER(9,0) | Código Edital | OPERACIONAL | — |
| VALORMULTA | NUMBER(10,2) | Valor de multa do título | OPERACIONAL | — |
| NUMPROTOCOLOCHQ | VARCHAR2(50) | Numero protocolo da consulta Cheque | OPERACIONAL | — |
| HASH | VARCHAR2(32) | Hash da validação dos campos do processo de cancelar desdobramento. | OPERACIONAL | — |
| VERSAOHASH | NUMBER(10,0) | Versão do algoritmo do campo HASH | OPERACIONAL | — |
| CODCOBSEFAZ | VARCHAR2(4) | Código de cobrança da SEFAZ | OPERACIONAL | — |
| BANDEIRACARTAO | NUMBER(3,0) | Bandeira do Cartão de Credito ou Debito | OPERACIONAL | — |
| RAZAOCREDENCCARTAO | VARCHAR2(60) | Razão Social da Credenciadora do Cartão | OPERACIONAL | — |
| IDPAGAMENTO | NUMBER(10,0) | Código do ID do Pagamento Gerado | OPERACIONAL | — |
| IDPAGAMENTOLOCAL | NUMBER(10,0) | Código do ID do Pagamento Gerado quando não há intenet | OPERACIONAL | — |
| SERIALPOS | VARCHAR2(20) | Código do Serial do Equipamento POS | OPERACIONAL | — |
| IDRESPFISCAL | NUMBER(10,0) | Código do ID da resposta fiscal gerada | OPERACIONAL | — |
| VLTROCO | NUMBER(18,6) | Indica o valor do troco para aquela cobrança. | OPERACIONAL | — |
| PASTAARQUIVOBOLETO | VARCHAR2(2000) | Diretório (caminho completo do arquivo) onde será gerado o arquivo PDF do Boleto | OPERACIONAL | — |
| NUMOS | NUMBER(10,0) | Número da ordem de serviço | OPERACIONAL | — |
| PERCOMLIQ | NUMBER(8,5) | Percentual de comissão líquido | OPERACIONAL | — |
| CREDPAGCOMISSMED | VARCHAR2(1) | Se Crédito paga Comissão Medicamento | OPERACIONAL | — |
| TIPOOPEREDITAL | VARCHAR2(1) | Tipo de Operação do Edital | OPERACIONAL | — |
| DATACONSOLIDACAOPREFAT | DATE | Data consolidação Pré-Faturamento | OPERACIONAL | — |
| TIPOCORBAN | VARCHAR2(4) | Layout correspondente bancário | OPERACIONAL | — |
| VALORENTFUT | NUMBER(10,2) | Valor utilizado para notas fiscais de entrega futuraTV7 no processo home center quando houver Nfce. | OPERACIONAL | — |
| PROCESSADORTRANSPAGDIGITAL | VARCHAR2(50) | ID de processamento da transação | OPERACIONAL | — |
| NUMTRANSPAGDIGITAL | VARCHAR2(50) | Número identificador da transação | OPERACIONAL | — |
| NSUPAGDIGITAL | VARCHAR2(50) | NSU transação | OPERACIONAL | — |
| CARTEIRADIGITAL | VARCHAR2(1) | Carteira Digital | OPERACIONAL | — |
| NOMECARTEIRADIGITAL | VARCHAR2(50) | Nome da Carteira Digital | OPERACIONAL | — |
| ARQUIVOSERASA | VARCHAR2(4000) | Dados do arquivo SERASA gerado para o título. | OPERACIONAL | — |
| HUBNUMCAIXAPADRAO | NUMBER(4,0) | Caixa padrão para Pagamento Digital | OPERACIONAL | — |
| CODAUTTEF | VARCHAR2(15) | Código de autorização TEF | OPERACIONAL | — |
| DTRETIRADASERASASIMPLES | DATE | Apresenta a data em que o lançamento foi enviado pra exclusão ao serasa no arquivo SIMPLES | OPERACIONAL | — |
| DTENVIOSERASASIMPLES | DATE | Data de envio para o Serasa no arquivo SIMPLES | OPERACIONAL | — |
| IDANTECIPA | VARCHAR2(14) | Utilizado para armazenar o ERP ID do título origem relacionado com a integração do TOTVS Antecipa. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| TIPOPREST | VARCHAR2(1) | Campo para descrição do tipo do lançamento. (Tipo: C - Conta \| B - Caixa/Banco) | OPERACIONAL | — |
| CANCELDESD | VARCHAR2(1) | Cancelamento desdobramento | OPERACIONAL | — |
| CODINSTDOACAOTEF | NUMBER(6,0) | Código da Instituição de Caridade, rotina 2070, para doação de troco via TEF | OPERACIONAL | — |
| VALORCOMTROCO | NUMBER(16,3) | VALOR DESTINADO AO TROCO RELACIONADO A VENDA | OPERACIONAL | — |
| VLDOACAOINSTAJUDATEF | NUMBER(16,3) | Valor da doação troco TEF para a Instituição de Ajuda | OPERACIONAL | — |
| NUMTRANSBAIXA | NUMBER(8,0) | Id para controle de baixa | OPERACIONAL | — |
| CNPJPAG | VARCHAR2(14) | CNPJ Pagador | OPERACIONAL | — |
| UFPAG | VARCHAR2(2) | UF Pagador | OPERACIONAL | — |
| CNPJRECEB | VARCHAR2(14) | CNPJ Recebedor | OPERACIONAL | — |
| IDTERMPAG | VARCHAR2(40) | ID terminal de pagamento | OPERACIONAL | — |
| VLRDIFBAIXA | NUMBER(10,2) | Valor da diferença do valor calculado do titulo a receber e do valor pago para a API do bolepix | OPERACIONAL | — |
| CODAUTORIZACAOTEF1 | VARCHAR2(30) | Mesmo conteúdo da CODAUTORIZACAOTEF, só que do tipo VARCHAR, para guardar retornos de cód. autorização alfanumérica | OPERACIONAL | — |
| DESDINICIAL | NUMBER(10,0) | Desdobramento inicial(primeira desdobra) | OPERACIONAL | — |
| DATAINSERT | DATE | Data em que o título foi inserido no banco. | OPERACIONAL | — |
| PRESTORIG | VARCHAR2(2) | Prestação de Origem | OPERACIONAL | — |
| NUMTRANSVENDAORIG | NUMBER(10,0) | Número da transação de venda original | OPERACIONAL | — |
| COOTEF | NUMBER(9,0) | Campo preenchido pela integração com PDV Supermercados onde a informação do COO (Contador de Ordem de Operação) é transmitida para o SiTef ocupando o campo destinado ao número do cupom | OPERACIONAL | — |
| IDANTECIPACAO | NUMBER(10,0) | Lote de antecipação do Antecipa a que o título pertence. Corresponde a PCANTECIPALOTE.IDANTECIPACAO | OPERACIONAL | — |
| ANTECIPADO | VARCHAR2(1) | Indica se o título foi antecipado no Antecipa: S = sim, N ou nulo = não | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Relacionamentos principais:**
  - Cliente: `INNER JOIN PCCLIENT C ON P.CODCLI = C.CODCLI`
  - Cobrança: `CODCOB` → `PCCOB.CODCOB`
  - Vendedor: `CODUSUR` → `PCUSUARI.CODUSUR`
- **Títulos em aberto vs. liquidados:** `DTPAG IS NULL` (ou `NVL(VPAGO, 0) < NVL(VALOR, 0)`) indica saldo em aberto; `DTPAG IS NOT NULL` indica baixa/pagamento registrado.

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
