# 📊 Tabela: PCPEDCECF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| EXPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCCX | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXA | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| POSICAO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| PERCVENDA | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| NUMCUPOM | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| SERIEECF | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| CODEMITENTE | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTENTREGA | DATE | Sem descrição | OPERACIONAL | — |
| VLATEND | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| VLTOTAL | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| VLTABELA | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| VLDESCONTO | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| NUMITENS | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| HORA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| PRAZO1 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO2 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO3 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO4 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO5 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO6 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO7 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO8 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO9 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO10 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO11 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO12 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZOMEDIO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMVIASMAPASEP | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| TOTPESO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TOTVOLUME | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREP | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLCUSTOCONT | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DTFAT | DATE | Sem descrição | OPERACIONAL | — |
| HORAFAT | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOFAT | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| POSICAORETORNO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMORCA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMECF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| GERARDADOSNFPAULISTA | VARCHAR2(1) | Opção para identificar ou não o cliente que está realizando venda no processo da nota fiscal paulista. | OPERACIONAL | — |
| VENDAASSISTIDA | VARCHAR2(1) | Indica se o pedido é de venda assistida. | OPERACIONAL | — |
| VERSAOROTINA | VARCHAR2(40) | Indica a versão da rotina de venda corrente.\|Campo do tipo caracter, de tamanho 20. | OPERACIONAL | — |
| CUSTOFINEST | NUMBER(18,6) | Campo para registrar o custo financeiro original do produto. | OPERACIONAL | — |
| LOGERRO | VARCHAR2(2000) | Dados do log de erros. | OPERACIONAL | — |
| NUMEXECUCAO | NUMBER(20,0) | Gravação da seqëncia de execução integracaoautoservico. | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Data de cancelamento. | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data em que a exportação do BD local ocorreu. | OPERACIONAL | — |
| DTCANCEL | DATE | Sem descrição | OPERACIONAL | — |
| PERCICM | NUMBER(10,2) | Número da região. | OPERACIONAL | — |
| TOPPESO | NUMBER(18,6) | Número da região. | OPERACIONAL | — |
| NUMCCF | NUMBER(8,0) | Indica o número do CCF. | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(255) | Código MD-5 | OPERACIONAL | — |
| HORACUPOM | VARCHAR2(8) | Hora do Cupom | OPERACIONAL | — |
| CODPROFISSIONAL | NUMBER(6,0) | Código do Profissional | OPERACIONAL | — |
| ENTREGA | VARCHAR2(1) | Indica se o item será entregue ao invés de ser retirando em venda balcão. | OPERACIONAL | — |
| TAXAENTREGA | NUMBER(14,2) | Valor cobrado para realizar a entrega da compra. | OPERACIONAL | — |
| TIPOMOVCCRCA | VARCHAR2(2) | Tipo de movimentação do RCA. | OPERACIONAL | — |
| USADEBCREDRCA | VARCHAR2(1) | Indica se será é para aplicar crédito/débito para o RCA, relacionado a venda varejo. | OPERACIONAL | — |
| USACREDRCA | VARCHAR2(1) | Indica se será é para aplicar crédito para o RCA, relacionado a venda varejo. | OPERACIONAL | — |
| NUMLISTA | NUMBER(6,0) | Número da Lista de Presente | OPERACIONAL | — |
| CARTAOCRM | VARCHAR2(19) | Número cartão CRM | OPERACIONAL | — |
| FATURANOTASERVFAT | VARCHAR2(1) | Fatura nota pelo servidor de faturamento. | OPERACIONAL | — |
| PROTOCOLONFCE | VARCHAR2(20) | Protocolo de recebimento | OPERACIONAL | — |
| JUSTIFICATIVACONTIGENCIA | VARCHAR2(256) | Motivo da contingência | OPERACIONAL | — |
| DTAHORAENTRADACONTIGENCIA | DATE | Data e hora da contingência | OPERACIONAL | — |
| HORACONTINGENCIA | VARCHAR2(10) | Hora que ocorreu a contingência. | OPERACIONAL | — |
| XMLNFCE | CLOB | Sem descrição | OPERACIONAL | — |
| QRCODENFCE | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| NATUREZANFCE | VARCHAR2(60) | Descrição CFOP tabela PCCFO. | OPERACIONAL | — |
| DTHORAAUTORIZACAOSEFAZ | DATE | Data da aprovação da nota. | OPERACIONAL | — |
| TIPOEMISSAO | NUMBER(2,0) | Identificador da situação da nota na SEFAZ. | OPERACIONAL | — |
| CHAVENFCE | VARCHAR2(400) | Chave de acesso NFC-e. | OPERACIONAL | — |
| SITUACAONFCE | NUMBER(10,0) | Status da nota enviada a SEFAZ. | OPERACIONAL | — |
| VLTRIBUTOS | NUMBER(14,2) | Somatório do tributos dos itens. | OPERACIONAL | — |
| PERDESC | NUMBER(18,6) | Percentual de desconto | OPERACIONAL | — |
| NSUSOCIOTORCEDOR | VARCHAR2(15) | Número de Transação Sitef | OPERACIONAL | — |
| VLDESCSOCIOTORCEDOR | NUMBER(18,2) | Desconto Sócio Torcedor | OPERACIONAL | — |
| IDTIPOPRESENCA | VARCHAR2(2) | Indica o tipo de presença do comprador no estabelecimento no momento da operação | OPERACIONAL | — |
| VLSUBTOTAL | NUMBER(18,2) | Valor do subtotal dos itens | OPERACIONAL | — |
| NUMVOLUME | NUMBER(4,0) | Núm. De volumes do pedido de venda. | OPERACIONAL | — |
| AMBIENTENFCE | VARCHAR2(1) | Produção(P) Homologação(H) | OPERACIONAL | — |
| VERSAOFATURAMENTO | VARCHAR2(40) | Versão do servidor de faturamento autosserviço. | OPERACIONAL | — |
| DOCEMISSAO | VARCHAR2(2) | Tipo de documento de emissão da venda. | OPERACIONAL | — |
| NUMFECHAMENTOMOVCX | NUMBER(10,0) | Numero do fechamento da movimentacao | OPERACIONAL | — |
| DTMOVIMENTOCX | DATE | Data da movimentacao do caixa. | OPERACIONAL | — |
| IDENTIFICARCLIENTENFCE | VARCHAR2(1) | Indentificar cliente NFC-e | OPERACIONAL | — |
| MD5LISTAARQ | VARCHAR2(300) | MD5 da lista de arquivos PAF-ECF | OPERACIONAL | — |
| VENDANFSERIED | VARCHAR2(1) | Venda NF Serie D | OPERACIONAL | — |
| OBSNF1 | VARCHAR2(80) | Observação na venda Nota Fiscal | OPERACIONAL | — |
| OBSNF2 | VARCHAR2(300) | Observação na venda Nota Fiscal | OPERACIONAL | — |
| OBSNF3 | VARCHAR2(80) | Observação na venda Nota Fiscal | OPERACIONAL | — |
| NUMSERIESAT | VARCHAR2(13) | Número de serie do SAT | OPERACIONAL | — |
| MENSAGEMPISCOFINS | VARCHAR2(4000) | Mensagens da tributação PIS/COFINS | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Valor do PIS a ser lançado na Geração de Cupom Fiscal. | OPERACIONAL | — |
| VLCOFINS | NUMBER(18,6) | Indica o valor total de crédito de COFINS. | OPERACIONAL | — |
| DATAHORAEMISSAOSAT | DATE | Data Hora Aprovação da venda | OPERACIONAL | — |
| CHAVESAT | VARCHAR2(400) | Chave de acesso da venda | OPERACIONAL | — |
| QRCODESAT | VARCHAR2(4000) | Código Consulta venda | OPERACIONAL | — |
| NUMSESSAOSAT | NUMBER(10,0) | Número de sessão da venda | OPERACIONAL | — |
| CODSEFAZSAT | NUMBER(10,0) | Código retorno mensagens sefaz | OPERACIONAL | — |
| CODRETORNOSAT | NUMBER(10,0) | Codigo retorno envio venda | OPERACIONAL | — |
| VLTOTALCOMTROCO | NUMBER(16,3) | Valor total com troco | OPERACIONAL | — |
| VLFRETE | NUMBER(16,3) | Valor do frete informado na rotina 2075 para rateio nos itens | OPERACIONAL | — |
| FRETEDESPACHO | VARCHAR2(1) | Tipo de Frete CIF, FOB, GRATUITO OU TERCEIRO | OPERACIONAL | — |
| CODFORNECFRETE | NUMBER(6,0) | Código da transportadora | OPERACIONAL | — |
| MOTORISTAVEICULO | VARCHAR2(60) | Motorista do veiculo | OPERACIONAL | — |
| UFVEICULO | VARCHAR2(2) | UF do veiculos | OPERACIONAL | — |
| PLACAVEICULO | VARCHAR2(10) | Placa do veiculo | OPERACIONAL | — |
| TRANSPORTADORA | VARCHAR2(60) | Nome da transportadora | OPERACIONAL | — |
| CGCFRETE | VARCHAR2(18) | CNPJ da transportadora | OPERACIONAL | — |
| IEFRETE | VARCHAR2(15) | Inscrição estadual da transpostadora | OPERACIONAL | — |
| UFFRETE | VARCHAR2(2) | Estado da transportadora | OPERACIONAL | — |
| SITUACAOSAT | VARCHAR2(2) | Situação da Venda | OPERACIONAL | — |
| CODSTATUSSAT | NUMBER(10,0) | Status da venda | OPERACIONAL | — |
| UIDREGISTRO | NUMBER(10,0) | Uid de registro de assinatura. | OPERACIONAL | — |
| IDPARCEIRO | VARCHAR2(15) | Id parceiro registro assinatura PC. | OPERACIONAL | — |
| VERSAOMINFATURAMENTO | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| NOTADUPLIQUESVC | VARCHAR2(1) | Identificação de nota em duplicação SVC. | OPERACIONAL | — |
| VALIDADOESTACIONAMENTO | VARCHAR2(1) | Verifica-se e o pedido já foi utilizado na validação do estacionamento | OPERACIONAL | — |
| VLACRESRODAPE | NUMBER(18,6) | Valor de acrescimo no rodape do cupom | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| TIPODOCUMENTO | VARCHAR2(1) | Tipo de documento para emissão | OPERACIONAL | — |
| OBSNFCE | CLOB | Texto da informações complementares NFCe | OPERACIONAL | — |
| EMAILDEST | VARCHAR2(100) | Email envio xml | OPERACIONAL | — |
| OFERTATERCEIROSPROCESSADA | VARCHAR2(1) | Indica se a oferta foi processada ou não pelo motor | OPERACIONAL | — |
| INDICADORDESCONTO | VARCHAR2(1) | Indicador de desconto do PAFECF | OPERACIONAL | — |
| INDICADORACRESCIMO | VARCHAR2(1) | Indicador de acréscimo do PAFECF | OPERACIONAL | — |
| NUMPEDCANC | NUMBER(10,0) | Pedido a ser cancelado | OPERACIONAL | — |
| VLJUROSPARCELAMENTO | NUMBER(16,3) | Valor de juros referente ao parcelamento do pagamento | OPERACIONAL | — |
| NUMSERIEPLACAMAE | VARCHAR2(100) | Número de série da placa mãe da maquina | OPERACIONAL | — |
| DESCINTERMEDIADOR | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| CNPJINTERMEDIADOR | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| IDPREVENDA | VARCHAR2(50) | Define o identidicador do pedido Retira Imediata dentro do processo do PDVOmniShop | OPERACIONAL | — |
| MULTIPLOSPEDIDOS | VARCHAR2(1) | Define se no pedido PDVOmniShop existem múltiplos itens (RI, EF, EN, RP) | OPERACIONAL | — |
| CODUSUR2 | NUMBER(4,0) | Código do usuário profissional da venda realizada | OPERACIONAL | — |
| VLIBSUF | NUMBER(15,2) | Valor total do IBS de competência da UF | OPERACIONAL | — |
| VLIBSMUN | NUMBER(15,2) | Valor total do IBS de competência do município | OPERACIONAL | — |
| VLCBS | NUMBER(15,2) | Valor total da CBS | OPERACIONAL | — |
| VLTOTALIS | NUMBER(18,6) | Total do imposto seletivo | OPERACIONAL | — |
| CONTINGENCIASERVIDOR | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| FICHASIMPORTADAS | VARCHAR2(200) | Sem descrição | OPERACIONAL | — |
| EXISTESEFAZ | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
