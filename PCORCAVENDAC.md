# 📊 Tabela: PCORCAVENDAC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMORCA | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| VLTOTAL | NUMBER(19,6) | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DTENTREGA | DATE | Sem descrição | OPERACIONAL | — |
| VLTABELA | NUMBER(19,6) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| VLDESCONTO | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(25) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLFRETE | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| TOTPESO | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| TOTVOLUME | NUMBER(18,6) | Descricao coluna TOTVOLUME | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMITENS | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODEMITENTE | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTCANCEL | DATE | Indica a data de cancelamento. | OPERACIONAL | — |
| POSICAO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| VLATEND | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| HORA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| NUMSEQENTREGA | NUMBER(20,0) | Sem descrição | OPERACIONAL | — |
| CUSTOENTREGA | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CAMPANHA | VARCHAR2(2) | Indica a campanha. | OPERACIONAL | — |
| NUMPEDCLI | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| PERCVENDA | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| OBS1 | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| OBS2 | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| PERDESC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| NEGOCIADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| MONTANDO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMPEDRCA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| FRETEDESPACHO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| FRETEREDESPACHO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODFORNECFRETE | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| TIPOCARGA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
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
| OBSENTREGA1 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| OBSENTREGA2 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| OBSENTREGA3 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| TIPOEMBALAGEM | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DTLIBERA | DATE | Sem descrição | OPERACIONAL | — |
| CLIENTE | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| CNPJ | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| ENDERECO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| BAIRRO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| UF | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| TELEFONE | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| IE | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| CODATV1 | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CIDADE | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| ORCAMENTOUTILIZADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| MARGEM | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| VLDESCONTOTOTAL | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| PERDESCTOTAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| ORCADOPOR | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| DTVALIDADE | DATE | Sem descrição | OPERACIONAL | — |
| VLCUSTOCONT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODCONDICAOVENDA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| TOTVLDESCFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TOTVLDESCCOM | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TOTVLBONIFIC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TOTVLDESCFLEX | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TOTVLREDCOMISS | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TOTVLREDCOMISSSUP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| NUMEROORCAMENTO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMORCAFILIAL | NUMBER(10,0) | Número Orçamento da Filial. | OPERACIONAL | — |
| CODCLIRECEBEDOR | NUMBER(6,0) | Indica o cliente recebedor da mercadoria em pedidos feitos para redes de clientes. Pedido, NF e CR ficarão no nome do cliente do pedido (PCORCAVENDAC.CODCLI) que é cliente principal. | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Região de preço usada no orçamento. | OPERACIONAL | — |
| SELECIONAREGIAOAVULSA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMREGIAOAVULSA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| TIPOORCAMENTO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODPROFISSIONAL | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| TIPORETIRADA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMORCAENTFUT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| TRIBUTAPORREGIAOFILIAL | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ORCASALVO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMORCAORIGEM | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| PERDESCFIN | NUMBER(12,6) | Valor do percentual do desconto financeiro. | OPERACIONAL | — |
| RESERVARITENSTV7 | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMPREVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| TIPOOPER | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| GERACP | VARCHAR2(1) | Indica se o pedido de transferencia de mercadoria gera contas a pagar. | OPERACIONAL | — |
| ESTOQUEVENDAVALERESERVADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ORCAGERADODEVALES | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCCOMPROFISSIONAL | NUMBER(8,4) | Percentual de comissao do profissional cadastrado na rotina 340. | OPERACIONAL | — |
| NUMORCAPRINC | NUMBER(10,0) | Indica o número de orçamento principal | OPERACIONAL | — |
| CONDVENDADESTINO | NUMBER(5,0) | Indica o tipo de venda destino | OPERACIONAL | — |
| TIPONFDESTINO | VARCHAR2(2) | Tipo de Nota Fiscal Destino - NF ou Cupom. | OPERACIONAL | — |
| CODFILIALRETIRA1 | VARCHAR2(2) | Código da filial de retirada produtos número 1. | OPERACIONAL | — |
| CODFILIALRETIRA2 | VARCHAR2(2) | Código da filial de retirada produtos número 2. | OPERACIONAL | — |
| CODFILIALRETIRA3 | VARCHAR2(2) | Código da filial de retirada produtos número 3. | OPERACIONAL | — |
| CODENDENT | NUMBER(6,0) | Indica o código endereço de entrega. | OPERACIONAL | — |
| DUPLICADO | VARCHAR2(1) | Informa se um orçamento foi duplicado ou não. | OPERACIONAL | — |
| USACFOPVENDANATV10 | VARCHAR2(1) | Utiliza CFOP de venda na transferência | OPERACIONAL | — |
| LOG | CLOB | Log de bloqueio. | OPERACIONAL | — |
| USAINTEGRACAOWMS | VARCHAR2(1) | Campo para indicar se a filial do pedido trabalha com integração WMS, se sim ele será marcado para tratamento diferenciado. | OPERACIONAL | — |
| CODFORNECREDESPACHO | NUMBER(6,0) | Indica o código transportadora de redespacho. | OPERACIONAL | — |
| CODMOTIVO | NUMBER(6,0) | Indica o código do motivo do bloqueio do pedido. | OPERACIONAL | — |
| VENDAASSISTIDA | VARCHAR2(1) | Indicar se é venda assistida. | OPERACIONAL | — |
| CONVERTIDOPEDIDO | VARCHAR2(1) | Indica se o orçamento foi convertido em pedido. | OPERACIONAL | — |
| ESPECIEMANIF | VARCHAR2(2) | Espécie da NF manifesto. | OPERACIONAL | — |
| CODDISTRIB | VARCHAR2(4) | Código distribuição. | OPERACIONAL | — |
| NUMNOTAMANIF | NUMBER(10,0) | Número da NF manifesto. | OPERACIONAL | — |
| SERIEMANIF | VARCHAR2(2) | Série NF manifesto. | OPERACIONAL | — |
| NUMPEDENTFUT | NUMBER(10,0) | Número pedido entrega futura. | OPERACIONAL | — |
| NUMCARMANIF | NUMBER(8,0) | Número do carregamento manifesto. | OPERACIONAL | — |
| CODCONTRATO | NUMBER(6,0) | Código do contrato. | OPERACIONAL | — |
| DATAPEDCLI | DATE | Data do pedido do cliente. | OPERACIONAL | — |
| NUMPEDBNF | NUMBER(10,0) | Número do pedido bonificação. | OPERACIONAL | — |
| BROKER | VARCHAR2(1) | Pedido broker. | OPERACIONAL | — |
| CODESTABELECIMENTO | VARCHAR2(3) | Código do estabelecimento broker. | OPERACIONAL | — |
| NUMTABELA | VARCHAR2(20) | Número da tabela broker. | OPERACIONAL | — |
| MOTIVOPOSICAO | VARCHAR2(60) | Motivo da posição do pedido. | OPERACIONAL | — |
| DTAGENDAENTREGA | DATE | Data agendada de entrega. | OPERACIONAL | — |
| CODMOTBLOQUEIO | NUMBER(8,0) | Código do motivo de bloqueio. | OPERACIONAL | — |
| SERIEECF | VARCHAR2(2) | Série ECF. | OPERACIONAL | — |
| NUMCUPOM | NUMBER(10,0) | Número do cupom fiscal. | OPERACIONAL | — |
| CONCILIAIMPORTACAO | VARCHAR2(1) | Concilia importacao. | OPERACIONAL | — |
| RESTRICAOTRANSP | VARCHAR2(1) | Pedido com restrição de transporte. | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | NUMERO DE SERIE EQUIPAMENTO | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | STATUS DO REGISTRO, INDICA SE O REGISTRO FOI EXPORTADO | OPERACIONAL | — |
| DTEXPORTACAO | DATE | DATA DE EXPORTAÇÃO DO ORÇAMENTO | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | NUMERO DO CAIXA | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | NUMERO DO PEDIDO | OPERACIONAL | — |
| DTCALCFRETE | DATE | Indica a data do cálculo do frete. | OPERACIONAL | — |
| CODFUNCCALCFRETE | NUMBER(8,0) | Indica o funcionário que calculou o frete. | OPERACIONAL | — |
| EANCOBRANCA | NUMBER(14,0) | Indica o código EAN da cobrança. | OPERACIONAL | — |
| EANENTREGA | NUMBER(14,0) | Indica o código EAN da entrega. | OPERACIONAL | — |
| DTVENC1 | DATE | Indica a data de vencimento. | OPERACIONAL | — |
| DTVENC2 | DATE | Indica a data de vencimento. | OPERACIONAL | — |
| DTVENC3 | DATE | Indica a data de vencimento. | OPERACIONAL | — |
| TIPOPRIORIDADEENTREGA | VARCHAR2(1) | Indica o tipo de prioridade de entrega. | OPERACIONAL | — |
| CODCLINF | NUMBER(6,0) | Indica o código cliente autorizado. | OPERACIONAL | — |
| CODTRANSP | NUMBER(6,0) | Indica o código da transportadora. | OPERACIONAL | — |
| CODUSUR2 | NUMBER(6,0) | Indica o código do primeiro profissional. | OPERACIONAL | — |
| CODUSUR3 | NUMBER(6,0) | Indica o código do segundo profissional. | OPERACIONAL | — |
| CODUSUR4 | NUMBER(6,0) | Indica o código do terceiro profissional. | OPERACIONAL | — |
| CODPRACADESTINO | NUMBER(4,0) | Indica o código da praça do local da entrega. | OPERACIONAL | — |
| GERARCONTROLEDEENTREGA | VARCHAR2(1) | Gera controle de entrega. | OPERACIONAL | — |
| NUMDAV | NUMBER(13,0) | Gravação de sequencial DAV. | OPERACIONAL | — |
| DTIMPORTACAO | DATE | Gravação da data de importação do orçamento. | OPERACIONAL | — |
| TIPODOC | VARCHAR2(1) | Tipo de oraçamento. | OPERACIONAL | — |
| VLENTRADA | NUMBER(16,3) | Valor da entrada. | OPERACIONAL | — |
| VENDATRIANGULAR | VARCHAR2(1) | Venda Triangular. | OPERACIONAL | — |
| CODVISITA | NUMBER(10,0) | Código da visita. | OPERACIONAL | — |
| TIPODOCUMENTO | VARCHAR2(1) | Tipo do documento para impressão da NF. | OPERACIONAL | — |
| NUMCCF | NUMBER(8,0) | Indica o número do CCF. | OPERACIONAL | — |
| VALORDESCFIN | NUMBER(18,3) | Valor do desconto financeiro. | OPERACIONAL | — |
| PERCDESCATIV | NUMBER(5,2) | Percentual de desconto por ramo de atividade. | OPERACIONAL | — |
| UFDESEMBARACO | VARCHAR2(2) | Unidade da federação de embarque. | OPERACIONAL | — |
| LOCALDESEMBARACO | VARCHAR2(30) | Observação de embarque. | OPERACIONAL | — |
| PLACAVEICULO | VARCHAR2(10) | Placa do Veiculo de Transporte. | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | ROTINA QUE GRAVOU A INFORMACAO | OPERACIONAL | — |
| CARTAOFIDELIDADE | VARCHAR2(1) | Utiliza cartão fidelidade | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(255) | Código MD-5. | OPERACIONAL | — |
| NUMFICHA | NUMBER(10,0) | Número que identifica a ficha no processo de restaurante | OPERACIONAL | — |
| CODPLPAGETICO | NUMBER(4,0) | Codigo Plano de pagamento etico | OPERACIONAL | — |
| CODPLPAGGENERICO | NUMBER(4,0) | Codigo Plano de pagamento Generico | OPERACIONAL | — |
| NUMLISTA | NUMBER(6,0) | Codigo da lista de presente | OPERACIONAL | — |
| LISTA_MD5_2030MG | VARCHAR2(40) | Lista MD5 DA 2030 | OPERACIONAL | — |
| DATAHORA_PRIMEIRODOCUMENTO_ECF | VARCHAR2(19) | Data Hora Primeiro DOc. ECF | OPERACIONAL | — |
| PERDESCAVISTA | NUMBER(18,6) | Percentual de desconta à vista. | OPERACIONAL | — |
| PLPAGAAVISTA | VARCHAR2(1) | Plano de pagamento à vista. | OPERACIONAL | — |
| PLPAGAVISTA | VARCHAR2(1) | Indica se o plano de pagamento do orçamento é a vista | OPERACIONAL | — |
| COOCONF | VARCHAR2(10) | COO de conferência. | OPERACIONAL | — |
| GNFCONF | VARCHAR2(6) | GNF de conferência. | OPERACIONAL | — |
| DTABERTURA | DATE | Data abertura. | OPERACIONAL | — |
| DTFECHAMENTO | DATE | Data fechamento. | OPERACIONAL | — |
| EDITANDOORCA | VARCHAR2(1) | Flag que indica que a ficha está em edição. | OPERACIONAL | — |
| VLTROCO | NUMBER(19,6) | Valor do troco no caso de entrega | OPERACIONAL | — |
| NUMNOTATRANSF | NUMBER(10,0) | Número nota de transferência | OPERACIONAL | — |
| CODMOTIVONAOATENDORCA | NUMBER(3,0) | Código do motivo de não faturamento do orçamento. | OPERACIONAL | — |
| CODCONTATO | NUMBER(6,0) | Código do contato no pedido de venda | OPERACIONAL | — |
| TIPOIMPR | VARCHAR2(1) | Tipo impressão | OPERACIONAL | — |
| CARTAOCRM | VARCHAR2(19) | Cartão CRM | OPERACIONAL | — |
| CODCRECLI | NUMBER(6,0) | Código de crédito do cliente | OPERACIONAL | — |
| CODCRED | NUMBER(6,0) | Código de crédito | OPERACIONAL | — |
| NUMTRANSENTORIGEM | NUMBER(10,0) | Número da entrada de origem | OPERACIONAL | — |
| NFCE | VARCHAR2(1) | Orçamento referente NFC-e | OPERACIONAL | — |
| CONTAORDEM | VARCHAR2(1) | Venda tipo 7 utilizando conta e ordem | OPERACIONAL | — |
| CODFRETE | NUMBER(10,0) | Código do frete automático aplicado no orçamento | OPERACIONAL | — |
| COLUNAFRETE | NUMBER(2,0) | Coluna do frete automático aplicado no orçamento | OPERACIONAL | — |
| VLBONIFIC | NUMBER(16,3) | Valor em BNF do pedido | OPERACIONAL | — |
| HORAENTREGA | NUMBER(2,0) | Hora que o pedido deve ser entregue | OPERACIONAL | — |
| MINUTOENTREGA | NUMBER(2,0) | Minuto que o pedido deve ser entregue | OPERACIONAL | — |
| ACAOSOLICITADA | VARCHAR2(2) | Coluna utilizada para que outras aplicações solicitem ações para a 2088 | OPERACIONAL | — |
| PERCDESCONTORODAPE | NUMBER(18,6) | Percentual de desconto aplicado no rodapé do orçamento | OPERACIONAL | — |
| BLOQUEARALTERACAO | VARCHAR2(1) | Bloquear alteração | OPERACIONAL | — |
| PERCACRESCRODAPE | NUMBER(18,6) | Percentual de acréscimo no rodapé da venda | OPERACIONAL | — |
| TRIBVENDATRIANGULAR | VARCHAR2(1) | Indica se o orçamento foi gerado utilizando a opção de venda triangular antes da inserção do primeiro item | OPERACIONAL | — |
| AGRUPAMENTO | VARCHAR2(1) | Indica se o orçamento vai ser preparado para agrupamento ou não | OPERACIONAL | — |
| CODEDITAL | NUMBER(9,0) | Código Edital | OPERACIONAL | — |
| DTENVIOSERVCARGA | DATE | Data de envio para o servidor de carga | OPERACIONAL | — |
| PAGCHEQUEMORADIA | VARCHAR2(1) | Define se o cliente faz pagamento usando cheque moradia | OPERACIONAL | — |
| QTPARCELAS | NUMBER(3,0) | QTDE PARCELAS | OPERACIONAL | — |
| NSU | VARCHAR2(15) | NSUTEF | OPERACIONAL | — |
| CODAUTORIZACAO | NUMBER(20,0) | AUTORIZAÇÃO TEF | OPERACIONAL | — |
| TIPOOPERACAOTEF | VARCHAR2(4) | TIPO OPERAÇÃO TEF | OPERACIONAL | — |
| CODBANDEIRATEF | VARCHAR2(5) | CÓD. BANDEIRA TEF | OPERACIONAL | — |
| CODADMCARTAO | VARCHAR2(6) | CÓD. ADM. CARTÃO | OPERACIONAL | — |
| DATAHORA | DATE | Data e hora da criação do orçamento | OPERACIONAL | — |
| NUMNFPAF | NUMBER(20,0) | Numero nota fiscal Manual | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| BLOQUEIO_PAF | VARCHAR2(1) | Indica que o orcamento esta bloqueado para realização processos do PAF | OPERACIONAL | — |
| VENDALOCESTRANG | VARCHAR2(1) | Indica se o orçamento é referente a uma verda de local estrangeior | OPERACIONAL | — |
| NUMVIASORCA | NUMBER(2,0) | Número de impressões do orçamento | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(3000) | Lista de mensagem do pedido a ser exibido na impressão | OPERACIONAL | — |
| SITUACAOENTREGA | VARCHAR2(2) | Situação do status da entrega | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Código do motorista que irá realizar a entrega das mercadorias | OPERACIONAL | — |
| DTENTREGAENVIO | DATE | Data de envio da entrega | OPERACIONAL | — |
| DTENTREGARETORNO | DATE | Data de retorno da entrega | OPERACIONAL | — |
| CODENTREGA | NUMBER(8,0) | Código da entrega realizada | OPERACIONAL | — |
| VLEMDINHEIRO | NUMBER(22,6) | Valor que o cliente irá utilizar para pagar, valor este que deve ser usado para calcular o troco | OPERACIONAL | — |
| CODCLITV8 | NUMBER(6,0) | Código do cliente do Pedido TV8 | OPERACIONAL | — |
| TIPOCONTACORRENTE | VARCHAR2(1) | Tipo de conta corrente movimentada: RCA, Supervisor ou Gerente | OPERACIONAL | — |
| EMAILENVIADO | VARCHAR2(1) | ORÇAMENTO COM EMAIL ENVIADO | OPERACIONAL | — |
| INDICADORDESCONTO | VARCHAR2(1) | Indicador de desconto do PAFECF | OPERACIONAL | — |
| INDICADORACRESCIMO | VARCHAR2(1) | Indicador de acréscimo do PAFECF | OPERACIONAL | — |
| PERMITEPRODSEMDISTRIBUICAO | VARCHAR2(1) | Indica se for permitida a venda de produtos que não possuam distribuição vinculada para o RCA | OPERACIONAL | — |
| TIPOFV | VARCHAR2(2) | Tipo força de vendas | OPERACIONAL | — |
| CNPJINTERMEDIADOR | VARCHAR2(20) | CNPJ do Intermediador/Marketplace da venda | OPERACIONAL | — |
| DESCINTERMEDIADOR | VARCHAR2(60) | Descrição do Intermediador/Marketplace da venda | OPERACIONAL | — |
| JSONCRM_CLIENTE | BLOB | JSON do retorno do cliente CRM Intellisys | OPERACIONAL | — |
| JSONCRM_PROCESSAVENDA | BLOB | JSON do processar venda do CRM Intellisys | OPERACIONAL | — |
| JSONTPD_PAGAMENTO | BLOB | JSON do retorno do pagamento do TPD | OPERACIONAL | — |
| ENVIAEMAIL | VARCHAR2(1) | Define se foi enviado ou não e-mail com QRCode do TPD | OPERACIONAL | — |
| OPERVENDAEXPINDIRETA | VARCHAR2(1) | Indica que é uma venda para exportação indireta | OPERACIONAL | — |
| DTINITRANSACAODIG | DATE | Data de inicio da transação do pagamento digital. | OPERACIONAL | — |
| DTITERACAOTRANSACAODIG | DATE | Data de iteração da transação do pagamento digital. | OPERACIONAL | — |
| STATUSTRANSACAODIG | VARCHAR2(25) | Status da transação do pagamento digital | OPERACIONAL | — |
| DATAEMPENHO | DATE | Data do Empenho | OPERACIONAL | — |
| NUMEMPENHO | VARCHAR2(20) | Número do Empenho | OPERACIONAL | — |
| CODUNIDADEEXECUTORA | VARCHAR2(20) | Cód Unidade Executora | OPERACIONAL | — |
| CODBNF | NUMBER(4,0) | Código do tipo de bonificação TV5. | OPERACIONAL | — |
| CUSTOBONIFICACAO | VARCHAR2(1) | CUSTO DA BONIFICAÇÃO TV5 | OPERACIONAL | — |
| CODFORNECBONIFIC | NUMBER(6,0) | CODIGO DO FORNECEDOR DA BONIFICAÇÃO TV5. | OPERACIONAL | — |
| NUMDOCTOPDV | NUMBER(11,0) | Numero de documento do PDV Supermercados | OPERACIONAL | — |
| CODEMPRESAPDV | NUMBER(3,0) | Código da empresa do PDV Supermercados | OPERACIONAL | — |
| CODCHECKOUTPDV | NUMBER(3,0) | Código do checkout do PDV Supermercados | OPERACIONAL | — |
| MESASERVIR | NUMBER(18,6) | Serviço da Mesa | OPERACIONAL | — |
| UFVEICULO | VARCHAR2(2) | UF Veículo | OPERACIONAL | — |
| MOTORISTAVEICULO | VARCHAR2(40) | Motorista do veículo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
