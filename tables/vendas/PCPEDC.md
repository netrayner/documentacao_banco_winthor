# 📊 Tabela: PCPEDC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data do registro/movimento | OPERACIONAL | — |
| VLTOTAL | NUMBER(16,3) | Valor total | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | [PCCLIENT](../core/PCCLIENT.md) (lógica) |
| CODUSUR | NUMBER(4,0) | Código do RCA (vendedor) | OPERACIONAL | [PCUSUARI](../core/PCUSUARI.md) (lógica) |
| DTENTREGA | DATE | Data de entrega | OPERACIONAL | — |
| VLTABELA | NUMBER(16,3) | Valor de preço de tabela | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| VLDESCONTO | NUMBER(16,3) | Valor Desconto | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(2) | Tipo de venda | OPERACIONAL | — |
| OBS | VARCHAR2(25) | Observação | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(14,2) | Valor do custo real | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(14,2) | Valor do custo financeiro | OPERACIONAL | — |
| VLFRETE | NUMBER(16,3) | Valor do frete | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(16,3) | Acréscimos no item | OPERACIONAL | — |
| TOTPESO | NUMBER(18,6) | Total de peso | OPERACIONAL | — |
| TOTVOLUME | NUMBER(18,6) | Descricao coluna TOTVOLUME | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Código da praça | OPERACIONAL | [PCPRACA](../core/PCPRACA.md) (lógica) |
| NUMITENS | NUMBER(4,0) | Número de itens | OPERACIONAL | — |
| CODEMITENTE | NUMBER(8,0) | Código do emitente | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| DTCANCEL | DATE | Data de cancelamento | OPERACIONAL | — |
| POSICAO | VARCHAR2(2) | Posição / status do registro | OPERACIONAL | — |
| VLATEND | NUMBER(16,3) | Valor atendido do pedido. | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Tipo de operação | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do carregamento | OPERACIONAL | [PCCARREG](PCCARREG.md) (lógica) |
| CODCOB | VARCHAR2(4) | Código da cobrança | OPERACIONAL | [PCCOB](../core/PCCOB.md) (lógica) |
| HORA | NUMBER(2,0) | Hora do registro/movimento | OPERACIONAL | — |
| MINUTO | NUMBER(2,0) | Minuto do registro/movimento | OPERACIONAL | — |
| NUMSEQENTREGA | NUMBER(20,0) | Sequência de entrega da carga | OPERACIONAL | — |
| CUSTOENTREGA | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Código do supervisor | OPERACIONAL | [PCSUPERV](../core/PCSUPERV.md) (lógica) |
| CAMPANHA | VARCHAR2(2) | Campanha(excluido) | OPERACIONAL | — |
| NUMPEDCLI | VARCHAR2(15) | Número do pedido do cliente | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Indica a condição de venda. | OPERACIONAL | — |
| PERCVENDA | NUMBER(5,2) | Indica o percentual do pedido atendido. | OPERACIONAL | — |
| OBS1 | VARCHAR2(50) | Observação linha 1 | OPERACIONAL | — |
| OBS2 | VARCHAR2(50) | Observação linha 2 | OPERACIONAL | — |
| PERDESC | NUMBER(18,6) | Indica o percentual desconto negociado na venda. | OPERACIONAL | — |
| NEGOCIADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagamento | OPERACIONAL | [PCPLPAG](../core/PCPLPAG.md) (lógica) |
| CODFUNCCANCEL | NUMBER(8,0) | Usuário cancelamento | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda | OPERACIONAL | [PCNFSAID](PCNFSAID.md) (lógica) |
| MONTANDO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMPEDRCA | NUMBER(10,0) | Número do pedido do palm | OPERACIONAL | — |
| FRETEDESPACHO | VARCHAR2(1) | Frete despacho. | OPERACIONAL | — |
| FRETEREDESPACHO | VARCHAR2(1) | Frete de despacho. | OPERACIONAL | — |
| CODFORNECFRETE | NUMBER(6,0) | Indica o código da transportadora. | OPERACIONAL | — |
| TIPOCARGA | VARCHAR2(1) | TIPOCARGA | OPERACIONAL | — |
| PRAZO1 | NUMBER(4,0) | Prazo de pagamento em dias da primeira parcela. | OPERACIONAL | — |
| PRAZO2 | NUMBER(4,0) | Prazo de pagamento em dias da segunda parcela. | OPERACIONAL | — |
| PRAZO3 | NUMBER(4,0) | Prazo de pagamento em dias da terceira parcela. | OPERACIONAL | — |
| PRAZO4 | NUMBER(4,0) | Prazo de pagamento em dias da quarta parcela. | OPERACIONAL | — |
| PRAZO5 | NUMBER(4,0) | Prazo de pagamento em dias da quinta parcela. | OPERACIONAL | — |
| PRAZO6 | NUMBER(4,0) | Prazo de pagamento em dias da sexta parcela. | OPERACIONAL | — |
| PRAZO7 | NUMBER(4,0) | Prazo de pagamento em dias da sétima parcela. | OPERACIONAL | — |
| PRAZO8 | NUMBER(4,0) | Prazo de pagamento em dias da oitava parcela. | OPERACIONAL | — |
| PRAZO9 | NUMBER(4,0) | Prazo de pagamento em dias da nona parcela. | OPERACIONAL | — |
| PRAZO10 | NUMBER(4,0) | Prazo de pagamento em dias da décima parcela. | OPERACIONAL | — |
| PRAZO11 | NUMBER(4,0) | Prazo de pagamento em dias da décima primeira parcela. | OPERACIONAL | — |
| PRAZO12 | NUMBER(4,0) | Prazo de pagamento em dias da décima segunda parcela. | OPERACIONAL | — |
| PRAZOMEDIO | NUMBER(4,0) | Prazo médio | OPERACIONAL | — |
| OBSENTREGA1 | VARCHAR2(75) | Observações | OPERACIONAL | — |
| OBSENTREGA2 | VARCHAR2(75) | Observações | OPERACIONAL | — |
| OBSENTREGA3 | VARCHAR2(75) | Observações | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do departamento | OPERACIONAL | — |
| TIPOEMBALAGEM | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTLIBERA | DATE | Data liberação do pedido | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Código do motorista | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| CODFILIALNF | VARCHAR2(2) | Filial Virtual | OPERACIONAL | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| DTNFTRANSF | DATE | Sem descrição | OPERACIONAL | — |
| NUMNFTRANSF | NUMBER(10,0) | Número Nota Fiscal Transferência | OPERACIONAL | — |
| NUMCUPOM | NUMBER(10,0) | Número do cupom. | OPERACIONAL | — |
| SERIEECF | VARCHAR2(2) | Série ECF. | OPERACIONAL | — |
| CODMOTBLOQUEIO | NUMBER(8,0) | Código do bloqueio | OPERACIONAL | — |
| CODMOTCANCEL | NUMBER(6,0) | Sem descrição | OPERACIONAL | [PCMOTCANCPED](PCMOTCANCPED.md) (lógica) |
| TIPOOPER | VARCHAR2(1) | Tipo Oper. — Ajuda para o campo | OPERACIONAL | — |
| CODDISTRIB | VARCHAR2(4) | Código | OPERACIONAL | — |
| NUMVIASMAPASEP | NUMBER(2,0) | NUMERO DE VIAS DE EMISSÃO DO MAPA DO PEDIDO | OPERACIONAL | — |
| NUMVOLUME | NUMBER(8,0) | Número do volume | OPERACIONAL | — |
| NUMSEQENTR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCCX | NUMBER(8,0) | Código do funcionario caixa(Check-out). | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do caixa (check-out). | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota fiscal | OPERACIONAL | — |
| VLCUSTOREP | NUMBER(14,2) | Valor do custo de reposição | OPERACIONAL | — |
| VLCUSTOCONT | NUMBER(14,2) | Valor do custo contábil | OPERACIONAL | — |
| VLDESCNEG | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| PERCDESCCANAL | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| PERCDESCABC | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| PERCDESCCLI | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| PERCDESCNEG | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| NUMNOTAMANIF | NUMBER(10,0) | Número da nota de manifesto | OPERACIONAL | — |
| SERIEMANIF | VARCHAR2(3) | Série NF manifesto. | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Origem do pedido | OPERACIONAL | — |
| CODFORNECVDIRETO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCEXPARQOL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DATAEXPARQOL | DATE | Sem descrição | OPERACIONAL | — |
| NUMSEQMONTAGEM | NUMBER(4,0) | Sequência de montagem da carga | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Flag se a exportação ocorreu. | OPERACIONAL | — |
| ESPECIEMANIF | VARCHAR2(2) | Espécie da NF manifesto. | OPERACIONAL | — |
| EANENTREGA | NUMBER(14,0) | Código EAN para entrega | OPERACIONAL | — |
| EANCOBRANCA | NUMBER(14,0) | Código EAN para cobrança | OPERACIONAL | — |
| CODFUNCCONF | NUMBER(8,0) | Indica o código do funcionário que realizou a conferência. | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| CODCONTRATO | NUMBER(6,0) | Código do contrato. | OPERACIONAL | — |
| NUMPEDENTFUT | NUMBER(10,0) | Número pedido entrega futura. | OPERACIONAL | — |
| DTFAT | DATE | Data de faturamento | OPERACIONAL | — |
| CODFUNCLIBERA | NUMBER(8,0) | Código usuário liberação do pedido | OPERACIONAL | — |
| NUMVIASPEDIDO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| HORAFAT | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOFAT | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| NUMPEDTV3 | NUMBER(10,0) | Número do pedido de venda broker terceirizado. | OPERACIONAL | — |
| NUMPEDORIGEM | NUMBER(10,0) | Numero do pedido TV1 que gerou o brinde | OPERACIONAL | — |
| CODFUNCEMBALADOR | NUMBER(8,0) | CODFUNCEMBALADOR | OPERACIONAL | — |
| NUMNOTACONSIG | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| PEDIDOEMBALADO | VARCHAR2(8) | Sem descrição | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Número de série do equipamento | OPERACIONAL | — |
| NUMORCA | NUMBER(10,0) | NÚMERO DO ORÇAMENTO | OPERACIONAL | [PCORCAVENDAC](PCORCAVENDAC.md) (lógica) |
| NUMCARMANIF | NUMBER(8,0) | Número do carregamento manifesto | OPERACIONAL | — |
| CODUSUR2 | NUMBER(6,0) | Indica o código do primeiro profissional. | OPERACIONAL | [PCUSUARI](../core/PCUSUARI.md) (lógica) |
| CODUSUR3 | NUMBER(6,0) | Indica o código do segundo profissional. | OPERACIONAL | [PCUSUARI](../core/PCUSUARI.md) (lógica) |
| HORAINICIALSEP | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOINICIALSEP | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| HORAFINALSEP | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOFINALSEP | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| DTWMS | DATE | Data de gravação do WMS. | OPERACIONAL | — |
| DTVENC1 | DATE | Data fixa 1 | OPERACIONAL | — |
| DTVENC2 | DATE | Data fixa 2 | OPERACIONAL | — |
| DTVENC3 | DATE | Data fixa 3 | OPERACIONAL | — |
| NUMEMPENHO | VARCHAR2(20) | Número de empenho do Órgão Púbico. | OPERACIONAL | — |
| NUMPROCESSO | VARCHAR2(20) | Número do processo | OPERACIONAL | — |
| NUMFONTERECURSO | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| CODFUNCCALCFRETE | NUMBER(8,0) | Indica o funcionário que calculou o frete. | OPERACIONAL | — |
| DTCALCFRETE | DATE | Indica a data do cálculo do frete. | OPERACIONAL | — |
| VLFRETENF | NUMBER(12,2) | Valor nota fiscal | OPERACIONAL | — |
| PRAZOADICIONAL | NUMBER(4,0) | Prazo adicional | OPERACIONAL | — |
| HORALIBERA | NUMBER(2,0) | Hora da liberacao do pedido utilizado na rotina 215. | OPERACIONAL | — |
| MINUTOLIBERA | NUMBER(2,0) | Minuto da liberacao utilizado na rotina 215. | OPERACIONAL | — |
| CODCLICONSIGNACAO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| BAIXAESTCLI | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODSUPERVISOR2 | NUMBER(4,0) | Código do supervisor 2 | OPERACIONAL | [PCSUPERV](../core/PCSUPERV.md) (lógica) |
| CODSUPERVISOR3 | NUMBER(4,0) | Código do supervisor 3 | OPERACIONAL | [PCSUPERV](../core/PCSUPERV.md) (lógica) |
| NUMTRANSWMS | NUMBER(10,0) | Numero de transação gerada no WMS. | OPERACIONAL | — |
| TIPOCFOPTV4 | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| PRAZOPONDERADO | VARCHAR2(1) | Prazo ponderado | OPERACIONAL | — |
| DTEMISSAOMAPA | DATE | Sem descrição | OPERACIONAL | — |
| HORAEMISSAOMAPA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOEMISSAOMAPA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| DATAPROTOCOLO | DATE | Data do protocolo do Tgi | OPERACIONAL | — |
| HORAPROTOCOLO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOPROTOCOLO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCPROTOCOLO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMSEQCORREIO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMCONTRATOCORREIO | NUMBER(8,0) | Nº contrato correio | OPERACIONAL | — |
| VLBONIFIC | NUMBER(16,3) | Valor de bonificação | OPERACIONAL | — |
| NUMORDEMCARGA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| OBSFRETENF1 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| OBSFRETENF2 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| OBSFRETENF3 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| ALIQICMSFRETENF | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| BASEICMSFRETENF | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLICMSFRETENF | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| DTINICIALCHECKOUT | DATE | Sem descrição | OPERACIONAL | — |
| DTFINALCHECKOUT | DATE | Data. De finalizacao da conf. | OPERACIONAL | — |
| CODFUNCEMISSAOMAPA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade do lote | OPERACIONAL | — |
| CODCLINF | NUMBER(6,0) | Código do cliente para o endereço de entraga da NF. | OPERACIONAL | [PCCLIENT](../core/PCCLIENT.md) (lógica) |
| NUMPEDVALE | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DATAPEDCLI | DATE | Data do pedido do cliente. | OPERACIONAL | — |
| DTABERTURAPEDPALM | DATE | Data completa do pedido no palm | OPERACIONAL | — |
| DTFECHAMENTOPEDPALM | DATE | Data Fechamento do Pedido | OPERACIONAL | — |
| NUMCARAUX | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMNOTATRANSFDEP | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODCONDICAOVENDA | NUMBER(6,0) | Código da condição de venda | OPERACIONAL | — |
| TOTVLDESCFIN | NUMBER(18,6) | Total do valor de desconto financeiro. | OPERACIONAL | — |
| TOTVLDESCCOM | NUMBER(18,6) | Total Valor Desconto | OPERACIONAL | — |
| TOTVLBONIFIC | NUMBER(18,6) | Total do valor de bonificação | OPERACIONAL | — |
| TOTVLDESCFLEX | NUMBER(18,6) | Total do valor de desconto flexível | OPERACIONAL | — |
| TOTVLREDCOMISS | NUMBER(18,6) | Total do valor de redução de comissão. | OPERACIONAL | — |
| IMPORTACUPOM | NUMBER(1,0) | Sem descrição | OPERACIONAL | — |
| DTAGENDAENTREGA | DATE | Data agendada de entrega. | OPERACIONAL | — |
| EANCOMPRADOR | NUMBER(14,0) | Sem descrição | OPERACIONAL | — |
| EANLOCALENTREGA | NUMBER(14,0) | Sem descrição | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Numerador ECF | OPERACIONAL | — |
| NUMPEDBNF | NUMBER(10,0) | Número do pedido bonificação. | OPERACIONAL | — |
| TOTVLREDCOMISSSUP | NUMBER(18,6) | Total do valor de redução de comissão de supervisor. | OPERACIONAL | — |
| CONFERINDOPEDIDO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODATENDIMENTO | NUMBER(7,0) | Sem descrição | OPERACIONAL | — |
| TRIBUTAPORREGIAOFILIAL | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| RESTRICAOTRANSP | VARCHAR2(1) | Pedido com restrição de transporte. | OPERACIONAL | — |
| NUMSEQROTA | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Indica se o produto é Importado. | OPERACIONAL | — |
| DTEXPORTADO | DATE | Sem descrição | OPERACIONAL | — |
| DTIMPORTADO | DATE | Sem descrição | OPERACIONAL | — |
| NUMCARFAB | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMTABELA | VARCHAR2(20) | Número da tabela broker. | OPERACIONAL | — |
| CODESTABELECIMENTO | VARCHAR2(3) | Cod.Estabelecimento | OPERACIONAL | — |
| BROKER | VARCHAR2(1) | Broker | OPERACIONAL | — |
| PRONTAENTREGA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| MOTIVOPOSICAO | VARCHAR2(60) | Indica o motivo da posição do pedido. | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Número do caixa fiscal | OPERACIONAL | — |
| CONCILIAIMPORTACAO | VARCHAR2(1) | Concilia importacao. | OPERACIONAL | — |
| PAGTOANTECIPADO | VARCHAR2(1) | SE O PAGAMENTO É OU NÃO ANTECIPADO | OPERACIONAL | — |
| PERDESCFIN | NUMBER(12,6) | Percentual de desconto financeiro informado no pedido, somente será preenchido, caso o parâmetro "Utiliza Saldo C.Corrente como Desc.Fin." | OPERACIONAL | — |
| CODCLIRECEBEDOR | NUMBER(6,0) | Indica o cliente recebedor da mercadoria em pedidos feitos para redes de clientes. Pedido, NF e CR ficarão no nome do cliente do pedido PCPEDC.CODCLI. | OPERACIONAL | [PCCLIENT](../core/PCCLIENT.md) (lógica) |
| NUMREGIAO | NUMBER(4,0) | Região de preço usada no pedido. | OPERACIONAL | [PCREGIAO](../core/PCREGIAO.md) (lógica) |
| CODPROFISSIONAL | NUMBER(6,0) | Indica o código profissional. | OPERACIONAL | — |
| NUMORCAFILIAL | NUMBER(10,0) | Número Orçamento da Filial. | OPERACIONAL | — |
| TIPOFORMULARIONF | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMPEDWEB | NUMBER(15,0) | Número do pedido web | OPERACIONAL | — |
| RESERVARITENSTV7 | VARCHAR2(1) | Reservar itens TV7 | OPERACIONAL | — |
| NUMPREVENDA | NUMBER(10,0) | Número da prevenda. | OPERACIONAL | — |
| CODVEICULO | VARCHAR2(12) | Código do Veículo. Usado no WMS, na integração WinThor X ALCIS. | OPERACIONAL | [PCVEICUL](../core/PCVEICUL.md) (lógica) |
| NUMECF | NUMBER(10,0) | Código do Veículo. Usado no WMS, na integração WinThor X ALCIS. \|Campo do tipo caracter, de tamanho 12. | OPERACIONAL | — |
| GERACP | VARCHAR2(1) | Indica se o pedido de transferencia de mercadoria gera contas a pagar. | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Indica se pedido TV10 irá gerar Contas a Pagar. \|Campo do tipo caracter, de tamanho 1, com valor padrão "N | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Data de importação do servidor principal. | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Data de exportação do servidor | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Exportado servidor | OPERACIONAL | — |
| NOMEARQUIVOFV | VARCHAR2(100) | Usado para auxiliar na busca de pedidos referentes ao arquivo. | OPERACIONAL | — |
| PERCCOMPROFISSIONAL | NUMBER(8,4) | Indica o percentual de comissao do profissional cadastrado na rotina 340. | OPERACIONAL | — |
| DTINICIALSEP | DATE | Data/hora inicial para controle de produtividade de separação de pedidos. | OPERACIONAL | — |
| DTFINALSEP | DATE | Data/hora final para controle de produtividade de separação de pedidos. | OPERACIONAL | — |
| TIPORETIRADA | VARCHAR2(1) | Indica o Tipo de Retirada deste Orçamento/Pedida, Retira, Entrega. | OPERACIONAL | — |
| GEONUMLICITACAO | VARCHAR2(7) | Indica o Tipo de Retirada deste Orçamento/Pedida, Retira, Entrega. \|Campo do tipo caracter, de tamanho 1. | OPERACIONAL | — |
| NUMORCAPRINC | NUMBER(10,0) | Indica o número de orçamento principal. | OPERACIONAL | — |
| CODENDENT | NUMBER(6,0) | Indica o código endereço de entrega. | OPERACIONAL | — |
| USACFOPVENDANATV10 | VARCHAR2(1) | Utiliza CFOP de venda na transferência | OPERACIONAL | — |
| GERARDADOSNFPAULISTA | VARCHAR2(1) | Opção para identificar ou não o cliente que está realizando venda no processo da nota fiscal paulista. | OPERACIONAL | — |
| CODMOTIVO | NUMBER(6,0) | Indica o código do motivo do bloqueio do pedido. | OPERACIONAL | — |
| BLOQUEIOEDICAO | VARCHAR2(1) | Campo para controlar status de edição do pedido, se bloqueado ("S") ele não poderá ser alterado. | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Campo para gravar a data, hora e minutos que o pedido de venda foi exportado. | OPERACIONAL | — |
| NUMSEQENVIO | NUMBER(8,0) | Campo para gravar o número de seqüência dos arquivos enviado.. | OPERACIONAL | — |
| NUMSEQRETORNO1 | NUMBER(6,0) | Campo para indicar que o pedido foi processado e gravado o numero de retornado do WMS de integração. | OPERACIONAL | — |
| NUMSEQRETORNO2 | NUMBER(6,0) | Campo para indicar que o pedido foi processado e gravado o numero de retornado do WMS de integração. | OPERACIONAL | — |
| USAINTEGRACAOWMS | VARCHAR2(1) | Campo para indicar se a filial do pedido trabalha com integração WMS, se sim ele será marcado para tratamento diferenciado. | OPERACIONAL | — |
| CODFUNCEXPINTWMS | NUMBER(8,0) | Campo para indicar código do funcionário que exportou arquivos para a Integração WMS. | OPERACIONAL | — |
| CODFUNCIMPINTWMS | NUMBER(8,0) | Campo para indicar código do funcionário que importou arquivos para a Integração WMS. | OPERACIONAL | — |
| DTIMPORTACAO | DATE | Campo para gravar a data, hora e minutos que foi importado e processado os arquivos de retorno dos pedidos de venda. | OPERACIONAL | — |
| CODFORNECREDESPACHO | NUMBER(6,0) | Indica o código transportadora de redespacho. | OPERACIONAL | — |
| NUMLOTEINTWMS | NUMBER(9,0) | Campo para gravar o código do lote de retorno da integração WMS. | OPERACIONAL | — |
| RESTRICAOTRANSPORTE | VARCHAR2(1) | Indica o pedido de venda com restrição de transporte. | OPERACIONAL | — |
| DTCHEGADACLIENTE | DATE | Data/hora chegada do cliente | OPERACIONAL | — |
| VENDAASSISTIDA | VARCHAR2(1) | Data/hora chegada do cliente\|Campo do tipo data. | OPERACIONAL | — |
| DTINICIALPEND | DATE | Indica a data de inicio da pendência do carregamento. | OPERACIONAL | — |
| DTFINALPEND | DATE | Indica a data de fim da pendência do carregamento. | OPERACIONAL | — |
| TOTPESOLIQ | NUMBER(18,6) | Indica o peso total líquido de um pedido de venda. | OPERACIONAL | — |
| VENDAASSISTIVA | VARCHAR2(1) | Indica o pedido é de venda assistida. | OPERACIONAL | — |
| VERSAOROTINA | VARCHAR2(40) | Indica a versão da rotina de venda corrente.\|Campo do tipo caracter, de tamanho 40. | OPERACIONAL | — |
| PEDDUPLICADO | VARCHAR2(1) | Indica se o pedido foi duplicado. | OPERACIONAL | — |
| TIPOPRIORIDADEENTREGA | VARCHAR2(1) | Indica a prioridade de entrega. | OPERACIONAL | — |
| TOTPESOLIQAGRUPADO | NUMBER(18,6) | Indica o peso total liquido agrupado. | OPERACIONAL | — |
| TOTPESOAGRUPADO | NUMBER(18,6) | Campo receberá o somatório dos pesos (TOTPESO) dos pedidos selecionados na rotina 1406. | OPERACIONAL | — |
| TOTVOLUMEAGRUPADO | NUMBER(18,6) | Indica o total do volume agrupado. | OPERACIONAL | — |
| NUMPEDORIGEMFRETE | NUMBER(10,0) | Indica o numero origem do pedido de frete. | OPERACIONAL | — |
| LOCALIZACAOPEDIDO | VARCHAR2(100) | Indica a localização do pedido. | OPERACIONAL | — |
| SUBSERIE | VARCHAR2(2) | Indica a subserie da nota fiscal. | OPERACIONAL | — |
| PERCFRETE | NUMBER(8,4) | Indica o percentual de frete do pedido. | OPERACIONAL | — |
| BRINDE | VARCHAR2(1) | Indica se pedido bonificado é de brindes. | OPERACIONAL | — |
| USACREDRCA | VARCHAR2(1) | Log de PCCONSUM. USACREDRCA. | OPERACIONAL | — |
| USADEBCREDRCA | VARCHAR2(1) | Log de PCUSUARI.USADEBCREDRCA. | OPERACIONAL | — |
| BONIFICALTDEBCREDRCA | VARCHAR2(1) | Log de PCCONSUM.BONIFICALTDEBCREDRCA. | OPERACIONAL | — |
| TROCAALTDEBCREDRCA | VARCHAR2(1) | Log de PCCONSUM.TROCAALTDEBCREDRCA. | OPERACIONAL | — |
| BROKERALTDEBCREDRCA | VARCHAR2(1) | Log de PCCONSUM.BROKERALTDEBCREDRCA | OPERACIONAL | — |
| CRMALTDEBCREDRCA | VARCHAR2(1) | Log de PCCONSUM.CRMALTDEBCREDRCA. | OPERACIONAL | — |
| TIPOMOVCCRCA | VARCHAR2(2) | Tipo de movimentação de contacorrente de RCA. | OPERACIONAL | — |
| NUMVOLUMEAGRUPADO | NUMBER(4,0) | Campo receberá o somatório do número do volumes (NUMVOLUME) dos pedidos selecionados na rotina 1406. | OPERACIONAL | — |
| ESPECIEVOLUME | VARCHAR2(100) | Indica a especie dos volumes da nota fiscal. | OPERACIONAL | — |
| MARCAVOLUME | VARCHAR2(100) | Indica a marca dos produtos da nota fiscal. | OPERACIONAL | — |
| DTCONFGARANTIA | DATE | Indica a data conferência para garantia. | OPERACIONAL | — |
| CODFUNCCONFGARANTIA | NUMBER(8,0) | Indica o código do funcionário conferência do pedido para termo de garantia. | OPERACIONAL | — |
| NUMPEDTV1 | NUMBER(10,0) | Indica o número do pedido que originou a bonificação. | OPERACIONAL | — |
| RECARGA | VARCHAR2(1) | Indica pedido de recarga. | OPERACIONAL | — |
| CODAUTORIZACAOTEF | NUMBER(6,0) | Indica o código da autorização TEF. | OPERACIONAL | — |
| NSUTEF | VARCHAR2(15) | Indica o número de transação no TEF. | OPERACIONAL | — |
| CODADMCARTAO | VARCHAR2(6) | CÓD. ADM. CARTÃO | OPERACIONAL | — |
| CODTRANSP | NUMBER(6,0) | Indica o código da transportadora. | OPERACIONAL | — |
| CODIGOSAZONALIDADE | NUMBER(6,0) | Indica o código da sazonalidade. | OPERACIONAL | — |
| ROTINA | VARCHAR2(40) | Indica o nome da rotina. | OPERACIONAL | — |
| CODUSUR4 | NUMBER(6,0) | Indica o código do terceiro profissional. | OPERACIONAL | — |
| CODPRACADESTINO | NUMBER(4,0) | Indica o código da praça do local da entrega. | OPERACIONAL | — |
| GERARCONTROLEDEENTREGA | VARCHAR2(1) | Gera controle de entrega. | OPERACIONAL | — |
| NUMCARANTERIOR | NUMBER(8,0) | Indica o numero do carregamento anterior. | OPERACIONAL | — |
| USASALDOCONTACORRENTEDESCFIN | VARCHAR2(1) | Usa saldo de conta corrente associado ao desconto financeiro. | OPERACIONAL | — |
| BLOQUEIOSALDOCCDESCFIN | VARCHAR2(1) | Bloqueio por saldo insuficiente na conta corrente do RCA. | OPERACIONAL | — |
| CODFUNCSEP | NUMBER(8,0) | Indica o código funcionário separador do pedido. | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| NUMPESO | NUMBER(18,6) | Indica o peso total da carga informado pelo usuário. | OPERACIONAL | — |
| PROTOCOLONFP | VARCHAR2(20) | Indica o número do protocolo de recebimento. | OPERACIONAL | — |
| CODMOTIVO2 | NUMBER(6,0) | Código de motivo de bloqueio. | OPERACIONAL | — |
| BLOQFINANCEIRO | VARCHAR2(1) | Bloqueio financeiro. | OPERACIONAL | — |
| BLOQCOMERCIAL | VARCHAR2(1) | Bloqueio comercial. | OPERACIONAL | — |
| VLENTRADA | NUMBER(16,3) | Valor da entrada. | OPERACIONAL | — |
| NUMVIASETIQUETA | NUMBER(2,0) | Numero de vias da emissão etiquetas do pedido. | OPERACIONAL | — |
| VENDATRIANGULAR | VARCHAR2(1) | Venda Triangular. | OPERACIONAL | — |
| CODVISITA | NUMBER(10,0) | Código da visita. | OPERACIONAL | — |
| INTEGRADORA | NUMBER(6,0) | Recebe o código da integradora de dados. | OPERACIONAL | — |
| VALORDESCFIN | NUMBER(18,3) | Valor do desconto financeiro. | OPERACIONAL | — |
| TIPODOCUMENTO | VARCHAR2(1) | Tipo do documento para impressão da NF. | OPERACIONAL | — |
| VLFRETERETIDO | NUMBER(14,2) | Valor de frete retido. | OPERACIONAL | — |
| VLSTFRETERETIDO | NUMBER(14,2) | Valor ST de frete retido. | OPERACIONAL | — |
| PERCFRETERETIDO | NUMBER(8,4) | Percentual de frete retido. | OPERACIONAL | — |
| PERCSTFRETERETIDO | NUMBER(8,4) | Percentual de ST do frete retido. | OPERACIONAL | — |
| PRAZOMEDIOPLPAG | NUMBER(4,0) | Percentual de ST do frete retido. | OPERACIONAL | — |
| DTLIBERA2 | DATE | Data de liberação pedido ref. segundo motivo do pedido bloqueio. | OPERACIONAL | — |
| CODFUNCLIBERA2 | NUMBER(8,0) | Código funcionário liberou pedido ref. segundo motivo pedido bloqueado. | OPERACIONAL | — |
| UFDESEMBARACO | VARCHAR2(2) | Unidade da federação de embarque. | OPERACIONAL | — |
| LOCALDESEMBARACO | VARCHAR2(30) | Observação de embarque. | OPERACIONAL | — |
| CUSTOBONIFICACAO | VARCHAR2(1) | Custo da bonificação TV5. | OPERACIONAL | — |
| CODFORNECBONIFIC | NUMBER(6,0) | Código do Fornecedor da Bonificação TV5. | OPERACIONAL | — |
| CODBNF | NUMBER(4,0) | Código do tipo de bonificação TV5. | OPERACIONAL | — |
| OBSENTREGA4 | VARCHAR2(75) | Número do lançamento do SoftMóvel. | OPERACIONAL | — |
| PERCSALDORESERVARCA | NUMBER(5,2) | Percentual de Reserva da Conta-Corrente do RCA. | OPERACIONAL | — |
| PLACAVEICULO | VARCHAR2(10) | Placa do Veiculo Transporte. | OPERACIONAL | — |
| SOFTNUMLANC | VARCHAR2(20) | Número do lançamento do SoftMóvel. | OPERACIONAL | — |
| CFOPBNFDEGUSTA | NUMBER(8,0) | CFOP de bonificação degustação. | OPERACIONAL | — |
| FORNECENTREGA | VARCHAR2(1) | Campo que grava o pedido do cliente como venda com entrega pelo fornecedor. | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | Rotina que gravou o registro | OPERACIONAL | — |
| ROTINALANCULTALT | VARCHAR2(48) | Rotina que gravou o registro | OPERACIONAL | — |
| RESERVAESTOQUETV7 | VARCHAR2(1) | Reserva estoque na venda tipo 7 | OPERACIONAL | — |
| DTEXPORTACAOWMS | DATE | Data  e hora de exportação | OPERACIONAL | — |
| DTIMPORTACAOWMS | DATE | Data  e hora de importação | OPERACIONAL | — |
| CODFUNCLIBDESC | NUMBER(8,0) | Cód.Liberação Desc. | OPERACIONAL | — |
| PERDESCLIB | NUMBER(18,6) | Perc. Desc. Liberado | OPERACIONAL | — |
| DTLIMITEFAT | DATE | Data Limite para Faturamento. | OPERACIONAL | — |
| NUMTRANSACAOTRANSF | NUMBER(10,0) | Número de transação de transferência. | OPERACIONAL | — |
| NUMCCF | NUMBER(8,0) | Contador de Cupom Fiscal. | OPERACIONAL | — |
| DATAEMPENHO | DATE | Data de Empenho. | OPERACIONAL | — |
| CODUNIDADEEXECUTORA | VARCHAR2(20) | Código da unidade executora. | OPERACIONAL | — |
| CONTAORDEM | VARCHAR2(1) | Indica que a venda TV7 é do tipo conta e ordem. | OPERACIONAL | — |
| LOG | VARCHAR2(4000) | Log do Bloqueio do Pedido. | OPERACIONAL | — |
| LOG1 | VARCHAR2(4000) | Complemento do Log do Bloqueio do Pedido. | OPERACIONAL | — |
| LOG2 | VARCHAR2(4000) | Complemento do Log do Bloqueio do Pedido. | OPERACIONAL | — |
| LOG3 | VARCHAR2(4000) | Complemento do Log do Bloqueio do Pedido. | OPERACIONAL | — |
| LOG4 | VARCHAR2(4000) | Complemento do Log do Bloqueio do Pedido. | OPERACIONAL | — |
| CODPOSTAGEM | VARCHAR2(15) | Código de postagem de correspondências. | OPERACIONAL | — |
| DTINICIODIGITACAOPEDIDO | DATE | Data início Digitação Pedido | OPERACIONAL | — |
| DTFIMDIGITACAOPEDIDO | DATE | Data Fim Digitação Pedido | OPERACIONAL | — |
| TIPOFV | VARCHAR2(2) | Tipo de Força de Vendas | OPERACIONAL | — |
| MOTORISTAVEICULO | VARCHAR2(40) | Motorista do veículo | OPERACIONAL | — |
| UFVEICULO | VARCHAR2(2) | Uf Veículo | OPERACIONAL | — |
| ALTAPOSMAPASEP | VARCHAR2(1) | Alteração Após Emissão do Mapa Separação. | OPERACIONAL | — |
| CODPLPAGETICO | NUMBER(4,0) | Este campo determina o plano de pagamento a ser utilizado para itens tipo medicamentos eticos do pedido. | OPERACIONAL | — |
| CODPLPAGGENERICO | NUMBER(4,0) | Este campo determina o plano de pagamento a ser utilizado para itens tipo medicamentos genericos do pedido | OPERACIONAL | — |
| CODCLITV8 | NUMBER(6,0) | Código do cliente pedido tipo 8 | OPERACIONAL | [PCCLIENT](../core/PCCLIENT.md) (lógica) |
| VENDAEXPORTACAO | VARCHAR2(1) | Venda de exportação | OPERACIONAL | — |
| PEDIDOAVARIA | VARCHAR2(1) | Pedido de Avaria | OPERACIONAL | — |
| IDAGRUPAMENTO | VARCHAR2(1) | Identificação de Agrupamento | OPERACIONAL | — |
| NUMLISTA | NUMBER(6,0) | Número da Lista de Presente | OPERACIONAL | — |
| DEVSIMBOLICA | VARCHAR2(1) | Esse atributo serve para identificar se a operação, é uma devolução simbólica ou não. | OPERACIONAL | — |
| CODAUTORIZACAOTEFWEB | VARCHAR2(128) | CÓdigo de Autorização para compra via web | OPERACIONAL | — |
| VLDESCABATIMENTO | NUMBER(18,6) | Valor do desconto referente ao abatimento. | OPERACIONAL | — |
| AGRUPAMENTO | VARCHAR2(1) | Agrupamento | OPERACIONAL | — |
| TURNOENTREGA | VARCHAR2(5) | Turno de Entrega | OPERACIONAL | — |
| NUMTRANSVENDATV13 | NUMBER(10,0) | Número de transação da nota fiscal tipo 13. | OPERACIONAL | — |
| PERDESCAVISTA | NUMBER(18,6) | Percentual de desconta à vista | OPERACIONAL | — |
| PLPAGAVISTA | VARCHAR2(1) | Plano de pagamento à vista | OPERACIONAL | — |
| NUMPEDAGRUPADO | NUMBER(10,0) | Numero do agrupamento pedido | OPERACIONAL | — |
| NUMVIASPEDAGRUPADO | NUMBER(2,0) | Vias do mapa pedido agrupado | OPERACIONAL | — |
| NUMPEDVANXML | VARCHAR2(20) | Num. Pedido VAN para gravar no XML da NF-e. | OPERACIONAL | — |
| CODENDENTCLI | NUMBER(6,0) | Código de Endereço de entrega do cliente. | OPERACIONAL | — |
| TIPOEMISSAO | VARCHAR2(1) | Tipo de emissão | OPERACIONAL | — |
| CONTINGENCIATV14 | VARCHAR2(1) | Indica contingência | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(45) | Chave NFE | OPERACIONAL | — |
| NUMPEDTV14 | NUMBER(10,0) | Número do pedido original que gerou a bonificação | OPERACIONAL | — |
| ENVIADOCOMPRA | VARCHAR2(1) | Verificar se pedido já foi enviado para setor de compras | OPERACIONAL | — |
| ENVIADOVENDA | VARCHAR2(1) | Verificar se pedido já foi enviado para setor de vendas | OPERACIONAL | — |
| JUSTIFICATIVACONTIGENCIA | VARCHAR2(256) | Informa para a Sefaz o motivo da não emissão da NFE em modo normal. | OPERACIONAL | — |
| DTAHORAENTRADACONTIGENCIA | DATE | Data que o força de vendas precisou emitir a DANFE em contingência. | OPERACIONAL | — |
| VLTRIBUTOS | NUMBER(14,2) | Somatório dos tributos do item. | OPERACIONAL | — |
| CARTAODOTZ | VARCHAR2(18) | Número do CPF ou CNPJ do cliente ou Número do cartão de fidelidade DOTZ. | OPERACIONAL | — |
| HORAEMISSAO | VARCHAR2(8) | Hora do faturamento do pedido. | OPERACIONAL | — |
| UTILIZAVENDAPOREMBALAGEM | VARCHAR2(1) | Utiliza Venda por Embalagem. | OPERACIONAL | — |
| CONSUMIUNUMNFE | VARCHAR2(1) | Flag que indica se mantem ou não a numeração original do número da Nota Fiscal | OPERACIONAL | — |
| VLDESCONTOCUPOM | NUMBER(16,2) | Desconto que será aplicado no cupom. | OPERACIONAL | — |
| NSUSOCIOTORCEDOR | VARCHAR2(15) | Número de Transação Sitef | OPERACIONAL | — |
| VLDESCSOCIOTORCEDOR | NUMBER(18,2) | Desconto Sócio Torcedor | OPERACIONAL | — |
| IDTIPOPRESENCA | VARCHAR2(2) | Indica o tipo de presença do comprador no estabelecimento no momento da operação | OPERACIONAL | — |
| LATITUDE | VARCHAR2(20) | Latitude | OPERACIONAL | — |
| LONGITUDE | VARCHAR2(20) | Longitude | OPERACIONAL | — |
| PRECISAOLATLNG | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Código da Promoção Medicamento | OPERACIONAL | — |
| VLSUBTOTAL | NUMBER(18,2) | Valor do subtotal dos itens | OPERACIONAL | — |
| NUMREGEXP | NUMBER(12,0) | Número do Registro de Exportação | OPERACIONAL | — |
| NUMCHAVEEXP | VARCHAR2(44) | Número da Chave de Acesso da Nfe recebida para exportação | OPERACIONAL | — |
| NUMDRAWBACK | NUMBER(11,0) | Número do ato concessório do Drawback | OPERACIONAL | — |
| CODCONTATO | NUMBER(6,0) | Código do contato no pedido de venda | OPERACIONAL | — |
| LIBERA_RETAGUARDA | VARCHAR2(1) | Parametro para liberar ou não retaguarda | OPERACIONAL | — |
| CODFUNCLIBEROURET | NUMBER(8,0) | Funcionario que liberou a retaguarda | OPERACIONAL | — |
| DATALIBEROURET | DATE | Data que liberou retaguarda | OPERACIONAL | — |
| CODMOEDAESTRANGEIRA | NUMBER(6,0) | Guarda código da moeda estrageira no momento da venda | OPERACIONAL | — |
| VLRMOEDAESTRANGEIRA | NUMBER(18,2) | Guarda valor da conversão do real para moeda extrangeira | OPERACIONAL | — |
| TAXACASOMOEDAREAL | NUMBER(8,6) | Taxa caso a moeda escolhida seja o real. | OPERACIONAL | — |
| AMBIENTENFCE | VARCHAR2(1) | Produção(P) Homologação(H) | OPERACIONAL | — |
| VERSAOFATURAMENTO | VARCHAR2(40) | Versão do servidor de faturamento autosserviço. | OPERACIONAL | — |
| DOCEMISSAO | VARCHAR2(2) | Tipo de documento de emissão da venda. | OPERACIONAL | — |
| QRCODENFCE | VARCHAR2(400) | Link QrCode NFCe. | OPERACIONAL | — |
| CHAVENFCE | VARCHAR2(50) | Chave NFCe | OPERACIONAL | — |
| CODFRETE | NUMBER(10,0) | CÓDIGO DO FRETE | OPERACIONAL | — |
| COLUNAFRETE | NUMBER(2,0) | COLUNA DO FRETE | OPERACIONAL | — |
| NUMFORMULARIO | NUMBER(10,0) | Número do formulário da nota fiscal | OPERACIONAL | — |
| NUMSELO | VARCHAR2(20) | Número do Selo da Sefaz | OPERACIONAL | — |
| CODMOEDAESTRANGEIRAORIGINAL | NUMBER(6,0) | Código da moeda estrangeira usado originalmente no pedido de venda | OPERACIONAL | — |
| PEDIDOPAGOECOMMERCE | VARCHAR2(1) | Pedido pago pelo e-commerce | OPERACIONAL | — |
| NUMCIRURGIA | NUMBER(10,0) | Número Cirurgia | OPERACIONAL | — |
| NUMFECHAMENTOMOVCX | NUMBER(10,0) | Numero do fechamento da movimentacao | OPERACIONAL | — |
| DTMOVIMENTOCX | DATE | Data da movimentacao do caixa. | OPERACIONAL | — |
| CODBANCOCM | NUMBER(4,0) | Código do banco da CM. | OPERACIONAL | — |
| VENDANFSERIED | VARCHAR2(1) | Venda NF Serie D | OPERACIONAL | — |
| EMITIRCUPOMFISCAL | VARCHAR2(1) | Emitir Cupom Fiscal | OPERACIONAL | — |
| NUMSERIESAT | VARCHAR2(13) | Número de série equipamento SAT | OPERACIONAL | — |
| DATAHORAEMISSAOSAT | DATE | Data Hora Aprovação da venda | OPERACIONAL | — |
| CHAVESAT | VARCHAR2(400) | Chave de acesso da venda | OPERACIONAL | — |
| QRCODESAT | VARCHAR2(4000) | Código Consulta venda | OPERACIONAL | — |
| NUMSESSAOSAT | NUMBER(10,0) | Número de sessão da venda | OPERACIONAL | — |
| CODSEFAZSAT | NUMBER(10,0) | Código retorno mensagens sefaz | OPERACIONAL | — |
| CODRETORNOSAT | NUMBER(10,0) | Codigo retorno envio venda | OPERACIONAL | — |
| PROTOCOLONFCE | VARCHAR2(50) | Protocolo venda NFC-e. | OPERACIONAL | — |
| COLETAFRETE | VARCHAR2(1) | Definir se o cliente retirou ou não a mercadoria | OPERACIONAL | — |
| VLFRETETRANSP | NUMBER(18,6) | Define valor do frete calculado para transportadora. | OPERACIONAL | — |
| VLFRETEEMPENTREGA | NUMBER(18,6) | Define valor do frete calculado para empresa de entrega. | OPERACIONAL | — |
| OBSNFCE | VARCHAR2(4000) | Texto da informações complementares NFCe | OPERACIONAL | — |
| VLTOTALCOMTROCO | NUMBER(16,3) | Valor total com troco | OPERACIONAL | — |
| VENDALOCESTRANG | VARCHAR2(1) | Indicador se venda é venda local para cliente estrangeiro | OPERACIONAL | — |
| TRANSPORTADORA | VARCHAR2(60) | Nome da transportadora | OPERACIONAL | — |
| CGCFRETE | VARCHAR2(18) | CNPJ da transportadora | OPERACIONAL | — |
| IEFRETE | VARCHAR2(15) | Inscrição estadual da transpostadora | OPERACIONAL | — |
| UFFRETE | VARCHAR2(2) | Estado da transportadora | OPERACIONAL | — |
| SITUACAOSAT | VARCHAR2(2) | Situação da Venda | OPERACIONAL | — |
| CODSTATUSSAT | NUMBER(10,0) | Status da venda | OPERACIONAL | — |
| MELDATAEMISSAOPED | DATE | Sem descrição | OPERACIONAL | — |
| VILDTSEPARACOMPLFIM | DATE | Sem descrição | OPERACIONAL | — |
| VILDTSEPARACOMPLINI | DATE | Sem descrição | OPERACIONAL | — |
| USACREDRCATIPOBNF | VARCHAR2(1) | Define se o tipo de bonificação selecionado irá movimentar ou não a conta corrente do RCA | OPERACIONAL | — |
| UIDREGISTRO | NUMBER(10,0) | Id único do registro de assinatura | OPERACIONAL | — |
| IDPARCEIRO | VARCHAR2(15) | Id do parceiro da assinatura do registro | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(100) | Assinatura do registro | OPERACIONAL | — |
| NUMCOLETA | VARCHAR2(20) | Indica o número da coleta transportadora.\|Campo do tipo caracter, de tamanho 10. | OPERACIONAL | — |
| EXPORTACRM | NUMBER(10,0) | Controle de exportação CRM | OPERACIONAL | — |
| DATAEXPEDICAO | DATE | DATA DE EXPEDIÇÃO DO PEDIDO | OPERACIONAL | — |
| DATARETORNO | DATE | DATA DE RETORNO PEDIDO | OPERACIONAL | — |
| DATASAIDA | DATE | DATA DE SAIDA PARA ENTREGA | OPERACIONAL | — |
| TRIBVENDATRIANGULAR | VARCHAR2(1) | Indica se o pedido de venda foi gerado utilizando a opção de venda triangular antes da inserção do primeiro item | OPERACIONAL | — |
| NUMOS | NUMBER(6,0) | Numero da ordem de serviço | OPERACIONAL | — |
| VLOPERACAOFRETE | NUMBER(14,2) | Valor da Operação | OPERACIONAL | — |
| VLBASESTFRETE | NUMBER(14,2) | Base de cálculo ST frete | OPERACIONAL | — |
| VLICMSSTFRETE | NUMBER(14,2) | Valor do ICMS/ST Frete | OPERACIONAL | — |
| PERCENTUALSTFRETE | NUMBER(14,2) | Percentual de frete retido. | OPERACIONAL | — |
| CODDISP | NUMBER(5,0) | CODIGO DE ROTA DISPONIVEL | OPERACIONAL | — |
| VENDALOCALCLIEX | VARCHAR2(1) | Venda Local para estrangeiro | OPERACIONAL | — |
| MULTIPLICADORDUPLIC | NUMBER(18,6) | Multiplicador da duplicação de pedido | OPERACIONAL | — |
| COPIAIDENTICAPEDDUP | VARCHAR2(1) | Define se o pedido é um uma cópia idêntica do pedido duplicado | OPERACIONAL | — |
| VLTXENT | NUMBER(18,6) | Valor da taxa de entrega | OPERACIONAL | — |
| CODEDITAL | NUMBER(9,0) | Código Edital | OPERACIONAL | — |
| CONDFINANC | VARCHAR2(9) | Condição de financiamento suppliercard. | OPERACIONAL | — |
| PLANOSUPPLI | NUMBER(2,0) | Plano de quantidade de parcelas suppliercard. | OPERACIONAL | — |
| PAGCHEQUEMORADIA | VARCHAR2(1) | Define se o cliente faz pagamento usando cheque moradia | OPERACIONAL | — |
| QTPARCELAS | NUMBER(3,0) | QTDE PARCELAS | OPERACIONAL | — |
| NSU | VARCHAR2(15) | NSUTEF | OPERACIONAL | — |
| CODAUTORIZACAO | NUMBER(20,0) | AUTORIZAÇÃO TEF | OPERACIONAL | — |
| TIPOOPERACAOTEF | VARCHAR2(4) | TIPO OPERAÇÃO TEF | OPERACIONAL | — |
| CODBANDEIRATEF | VARCHAR2(5) | CÓD. BANDEIRA TEF | OPERACIONAL | — |
| NUMPRECAR | NUMBER(8,0) | Número do pré-carga | OPERACIONAL | — |
| CODBREX | NUMBER(6,0) | Código da campanha de brinde | OPERACIONAL | — |
| VLFRETEOUTRASDESP | NUMBER(14,2) | Valor fixo da Taxa de Frete que será impresso na NF. | OPERACIONAL | — |
| STATUSPEDIDOCIASHOP | VARCHAR2(50) | Status do pedido totvs e-commerce | OPERACIONAL | — |
| DERRUBADACARGA | VARCHAR2(1) | Indica se o pedido é oriundo de uma derrubada de carga da 1332 | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(3000) | Lista de mensagem do pedido a ser exibido na impressão | OPERACIONAL | — |
| ORDEMSEP | NUMBER(4,0) | Ordem de separação do pedido | OPERACIONAL | — |
| ORDEMCONF | NUMBER(4,0) | Ordem de conferência do pedido | OPERACIONAL | — |
| PAGAMENTOAPROVADOCIASHOP | VARCHAR2(1) | Status de pagamento do pedido totvs e-commerce | OPERACIONAL | — |
| CODPLPAGANT | NUMBER(4,0) | Indica qual o plano de pagamento anterior caso o mesmo seja alterado. | OPERACIONAL | — |
| RECALPRECOALTPLPAG | VARCHAR2(1) | Indica se o preço foi recalculado na alteração do plano de pagamento na 336. | OPERACIONAL | — |
| TIPOCONTACORRENTE | VARCHAR2(1) | Tipo de conta corrente movimentada: RCA, Supervisor ou Gerente | OPERACIONAL | — |
| MATERIALDECONSTRUCAO | VARCHAR2(1) | Identifica se o pedido foi feito pelo modulo 041 | OPERACIONAL | — |
| NUMPEDMKTPLACE | VARCHAR2(150) | Indentificador do pedido vindo do market place | OPERACIONAL | — |
| CODGERENTE | NUMBER(4,0) | Código do gerente do supervisor | OPERACIONAL | [PCGERENTE](../core/PCGERENTE.md) (lógica) |
| VLVERBACMV | NUMBER(18,6) | Valor verba fornecedor para redução CMV. | OPERACIONAL | — |
| VLVERBACMVCLI | NUMBER(18,6) | Indica o valor da verba CMV calculado a partir do % de verba e aplicado sobre o preço de venda do produto. Este valor será adicionado ao CMV. | OPERACIONAL | — |
| DATAEFETIVAENTREGACIASHOP | DATE | Data efetiva de entredo do pedido pelo Ciashop | OPERACIONAL | — |
| SITUACAOPROCESSAMENTO | VARCHAR2(1) | Situação de Processamento do Pedido | OPERACIONAL | — |
| TIPOCALCVLATEND | VARCHAR2(1) | Indica se o o VLATEND foi calculado truncando ou arredondando o PVENDA | OPERACIONAL | — |
| CODFUNCLIBERADTENTREGA | NUMBER(8,0) | FUNCIONÁRIO QUE LIBEROU DATA DE ENTREGA DO ITEM | OPERACIONAL | — |
| USACORTECIASHOP | VARCHAR2(1) | Usa Corte no CiaShop | OPERACIONAL | — |
| INDICADORDESCONTO | VARCHAR2(1) | Indicador de desconto do PAFECF | OPERACIONAL | — |
| INDICADORACRESCIMO | VARCHAR2(1) | Indicador de acréscimo do PAFECF | OPERACIONAL | — |
| PERMITEPRODSEMDISTRIBUICAO | VARCHAR2(1) | Indica se for permitida a venda de produtos que não possuam distribuição vinculada para o RCA | OPERACIONAL | — |
| IDREMESSAWEB | NUMBER(22,0) | id da remessa web quando pedido for multi remessa | OPERACIONAL | — |
| SISTEMALEGADO | VARCHAR2(1) | Sistema Legado | OPERACIONAL | — |
| NUMVIASMAPASEPRI | NUMBER(2,0) | Numero de vias do Mapa de separação retirada imediata | OPERACIONAL | — |
| ULTIMASITUACAOCFAT | VARCHAR2(100) | Última Situação da Central de Faturamento | OPERACIONAL | — |
| DATAULTIMASITUACAOCFAT | DATE | Data Situação da Central de Faturamento | OPERACIONAL | — |
| NUMTRANSENTCROSSDOCK | NUMBER(10,0) | Número Trans. Entrada Pedido Crossdocking | OPERACIONAL | — |
| NUMTRANSENTORIGCONSIG | NUMBER(10,0) | Numero transação entrada da origem da devolução do consignado | OPERACIONAL | — |
| NUMTRANSENTORIGTV10 | NUMBER(10,0) | Número da Transação de Entrada de Origem da Transferencia | OPERACIONAL | — |
| VLJUROSPARCELAMENTO | NUMBER(18,2) | Valor de juros referente ao parcelamento do pagamento | OPERACIONAL | — |
| QTPALETE | NUMBER(10,0) | Campo utilizado para gravar quantidade de Palete do pedido | OPERACIONAL | — |
| TOTPESOPALETE | NUMBER(12,6) | Campo utilizado para gravar o peso do Palete do pedido | OPERACIONAL | — |
| DATAHORAPROCESSAMENTO | DATE | Data Hora Processamento Pedido | OPERACIONAL | — |
| NUMPEDHUBE | VARCHAR2(50) | Número do pedido realizado via hube ou conector | OPERACIONAL | — |
| DTNSU | DATE | DATA DO NÚMERO SEQUENCIAL ÚNICO DO CARTÃO DE CRÉDITO | OPERACIONAL | — |
| NUMFICHA | NUMBER(8,0) | Número da ficha (comanda) do pedido (processo do módulo Mat. Construção) | OPERACIONAL | — |
| DESCINTERMEDIADOR | VARCHAR2(60) | Razão Social do marketplace ou e-commerce | OPERACIONAL | — |
| CNPJINTERMEDIADOR | VARCHAR2(20) | CNPJ do marketplace ou e-commerce | OPERACIONAL | — |
| OPERVENDAEXPINDIRETA | VARCHAR2(1) | Indica que é uma venda para exportação indireta | OPERACIONAL | — |
| DTINITRANSACAODIG | DATE | Data de inicio da transação do pagamento digital | OPERACIONAL | — |
| DTITERACAOTRANSACAODIG | DATE | Data de iteração da transação do pagamento digital. | OPERACIONAL | — |
| STATUSTRANSACAODIG | VARCHAR2(25) | Status da transação do pagamento digital. | OPERACIONAL | — |
| JSONTPD_PAGAMENTO | BLOB | JSON do retorno do pagamento do TPD | OPERACIONAL | — |
| DESFEZKITCANC | VARCHAR2(1) | Flag que indica se foi desfeito o kit/cesta/tinta. | OPERACIONAL | — |
| BLOQUEIOSUPPLIER | VARCHAR2(1) | Bloqueio do cliente na Supplier | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| VLST | NUMBER(20,4) | Valor do ST, para quando o ST for agregado ao valor de outras despesas. | OPERACIONAL | — |
| DESTACARICMSDEVSIMBOLICA | VARCHAR2(1) | Define se irá destacar ICMS nos pedidos de devolução simbólica | OPERACIONAL | — |
| CODIGORASTREIOFRETEVENDA | VARCHAR2(2000) | Código de rastreio do frete para uma venda. | OPERACIONAL | — |
| ORIGEMINTEGRACAO | VARCHAR2(50) | Campo destinado a informar a origem da integração, em caso de pedidos oriundos de integrações feitas com o WinThor. | OPERACIONAL | — |
| NUMPEDBNFTV14 | NUMBER(10,0) | Número do pedido de bonificação gerado no força de vendas no TV14. | OPERACIONAL | — |
| TIPOEXPEDICAOCESTABASICA | VARCHAR2(2) | Indica o tipo de expedição utilizado no início do fluxo que deve ser utilizado até o fim | OPERACIONAL | — |
| CODAUTORIZACAOTEF1 | VARCHAR2(20) | Mesmo conteúdo da CODAUTORIZACAOTEF, só que do tipo VARCHAR, para guardar retornos de cód. autorização alfanumérica | OPERACIONAL | — |
| GERANDOWMS | VARCHAR2(1) | Informa se o registro está em geração de WMS | OPERACIONAL | — |
| BLOQUEIOFATURAMENTO | VARCHAR2(1) | Bloqueio do Faturamento, quando S não deverá permitir gerar a Nota Fiscal | OPERACIONAL | — |
| PERMITEFATURARCOMWMSPEND | VARCHAR2(1) | Coluna que defini se permite ou não faturar o pedido com WMS Pendente | OPERACIONAL | — |
| CODOBSVENDA | NUMBER(6,0) | Codigo de observacao da venda - PCOBSVENDA | OPERACIONAL | — |
| FATURAMENTOCONFIRMADOWMS | VARCHAR2(1) | Indica se o WMS Saas já recebeu o numero da nota fiscal do pedido faturado. | OPERACIONAL | — |
| NUMTRANSVENDANFDEBITO | NUMBER(10,0) | Número da transação de venda de nota fiscal de débito. | OPERACIONAL | — |
| FULFILLMENT | VARCHAR2(1) | Campo que indica se o pedido foi importado no fluxo de Fulfillment | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Pedidos válidos:** filtre `DTCANCEL IS NULL` (para faturamento já efetivado, prefira cruzar com `PCNFSAID` via `PCPEDC.NUMTRANSVENDA = PCNFSAID.NUMTRANSVENDA`).
- **Relacionamentos principais:**
  - Itens do pedido: `PCPEDI.NUMPED = PCPEDC.NUMPED`
  - Cliente / RCA / Filial / Cobrança / Carga: `CODCLI` → `PCCLIENT.CODCLI`, `CODUSUR` → `PCUSUARI.CODUSUR`, `CODFILIAL` → `PCFILIAL.CODIGO`, `CODCOB` → `PCCOB.CODCOB`, `NUMCAR` → `PCCARREG.NUMCAR`.
- **Origem do pedido (`ORIGEMPED`):** em apurações de transporte/entrega, pedidos com `ORIGEMPED IN ('B', 'R', 'A')` costumam ser tratados separadamente dos pedidos normais de venda.

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
