# 📊 Tabela: PCNFSAIDPRE

> **Descrição (Oracle):** Gravar dados de uma pre-devolução

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| UFPLACAVEIC | VARCHAR2(2) | Gravar a UF da Placa do Veiculo | OPERACIONAL | — |
| DESPESASRATEADA | VARCHAR2(1) | Informar se o frete e outras despesas foram rateados nos itens. | OPERACIONAL | — |
| NUMTRANSENTORIGEM | NUMBER(10,0) | Campo que grava o número da transação de entrada associadas a nota fiscal de saída. | OPERACIONAL | — |
| FORNECENTREGA | VARCHAR2(1) | Campo que grava a venda do cliente como venda com entrega pelo fornecedor. | OPERACIONAL | — |
| NUMTRANSENTDEST | NUMBER(10,0) | Gravar o NUMTRANSENT da nota de destino | OPERACIONAL | — |
| PERCFRETERETIDO | NUMBER(8,4) | Percentual de frete retido. | OPERACIONAL | — |
| PERCSTFRETERETIDO | NUMBER(8,4) | Percentual de ST do frete retido. | OPERACIONAL | — |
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
| CONFERIDO | VARCHAR2(1) | Nota Fiscal Conferida. | OPERACIONAL | — |
| CNPJCISP | VARCHAR2(8) | CNPJ para CISP. | OPERACIONAL | — |
| CONSUMIUNUMNFE | VARCHAR2(1) | Se já tem um número de Nfe para o registro. | OPERACIONAL | — |
| DTHORACTE | DATE | Data e Hora do CTE. | OPERACIONAL | — |
| TENTATIVAENVIOCTE | NUMBER(10,0) | Nro de Tentativas de Envio do CTE. | OPERACIONAL | — |
| PROTOCOLOCANCELAMENTOCTE | VARCHAR2(20) | Protocolo de cancelamento do CTE. | OPERACIONAL | — |
| LBLCODPROF | NUMBER(6,0) | Nro de Tentativas de Envio do CTE. | OPERACIONAL | — |
| CODFORNECREDESPACHO | NUMBER(6,0) | Código fornecedore frete redespacho. | OPERACIONAL | — |
| EMAILFRETE | VARCHAR2(100) | E-mail fornecedor frete. | OPERACIONAL | — |
| EMAILFRETEREDESPACHO | VARCHAR2(100) | E-mail fornecedor frete redespacho. | OPERACIONAL | — |
| CONTAORDEM | VARCHAR2(1) | Indica que a venda TV7, TV8 é do tipo conta e ordem. | OPERACIONAL | — |
| OBSEXP | VARCHAR2(200) | Obs. De ocorrência de entrega de nota fiscal. | OPERACIONAL | — |
| DATAEMPENHO | DATE | Data de Empenho. | OPERACIONAL | — |
| CODUNIDADEEXECUTORA | VARCHAR2(20) | Código da unidade executora. | OPERACIONAL | — |
| VLDESCICMS | NUMBER(14,2) | Valor de desconto do ICMS de isenção. | OPERACIONAL | — |
| VLTOTALSEMDESCICMS | NUMBER(12,2) | Valor total da NF sem desconto de Isenção de ICMS. | OPERACIONAL | — |
| NUMEMPENHO | VARCHAR2(20) | Número de empenho do Órgão Púbico. | OPERACIONAL | — |
| MENSAGEMPISCOFINS | VARCHAR2(4000) | Mensagens da tributação PIS/COFINS | OPERACIONAL | — |
| VALORST | NUMBER(12,2) | Valor de ST da nota fiscal | OPERACIONAL | — |
| OBSPISCOFINS | VARCHAR2(500) | Observação da tributação de PIS/COFINS | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(12,2) | Valor Base PIS/COFINS | OPERACIONAL | — |
| PERPIS | NUMBER(8,4) | Percentual PIS | OPERACIONAL | — |
| PERCOFINS | NUMBER(8,4) | Percentual COFINS | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Código Situação Tributário PIS COFINS | OPERACIONAL | — |
| SITDOC | VARCHAR2(2) | Situação Documento | OPERACIONAL | — |
| SERIEORIGINAL | VARCHAR2(3) | SERIE ORIGINAL DA NOTA FISCAL ELETRONICA | OPERACIONAL | — |
| DTEXPORTACAOWMS | DATE | Data  e hora de exportação | OPERACIONAL | — |
| DTIMPORTACAOWMS | DATE | Data  e hora de importação | OPERACIONAL | — |
| NFATUALWMS | VARCHAR2(1) | Atualização Nota Fiscal no WMAS Store. | OPERACIONAL | — |
| FINALIDADENFE | VARCHAR2(1) | Finalidade NF-e | OPERACIONAL | — |
| EMAILDEST | VARCHAR2(100) | E-mail do destinatário | OPERACIONAL | — |
| TELEFONE | VARCHAR2(20) | Telefone do destinatário | OPERACIONAL | — |
| NUMENDERECO | VARCHAR2(6) | Número do Logradouro do destinatário | OPERACIONAL | — |
| CODCONTCLI | NUMBER(10,0) | Código da conta de cliente. | OPERACIONAL | — |
| CODIBGE | NUMBER(10,0) | Código da cidade no IBGE. | OPERACIONAL | — |
| TIPOEMPRESA | VARCHAR2(4) | Tipo da empresa do cliente. | OPERACIONAL | — |
| CODFISCALFRETE | NUMBER(4,0) | CFOP do frete na nota fiscal. | OPERACIONAL | — |
| PERCICMFRETE | NUMBER(4,2) | Aliq.ICMS do frete na nota fiscal. | OPERACIONAL | — |
| CODFISCALOUTRASDESP | NUMBER(4,0) | CFOP da despesa na nota fiscal. | OPERACIONAL | — |
| ALIQICMOUTRASDESP | NUMBER(4,2) | Aliq.ICMS da despesa na nota fiscal. | OPERACIONAL | — |
| ATACADISTA | VARCHAR2(1) | Indica se o cliente é atacadista. | OPERACIONAL | — |
| VLINSS | NUMBER(18,6) | Indica o valor do INSS. | OPERACIONAL | — |
| NUMCARANTERIOR | NUMBER(8,0) | Indica o numero do carregamento anterior. | OPERACIONAL | — |
| NUMOP | NUMBER(8,0) | Indica o numero da ordem de produção. | OPERACIONAL | — |
| ALIQUOTA | NUMBER(7,2) | Indica a alíquota de ICMS.\|Campo do tipo numérico, de tamanho 7, com 2 casas decimais. | OPERACIONAL | — |
| NUMCOLETA | VARCHAR2(10) | Indica o número da coleta transportadora.\|Campo do tipo caracter, de tamanho 10. | OPERACIONAL | — |
| CODCONSIGNATARIOFRETE | NUMBER(8,0) | Indica o código do consignatário do conhecimento de frete. | OPERACIONAL | — |
| CODEXPORTADOR | NUMBER(6,0) | Indica o código de exportador. | OPERACIONAL | — |
| UFDESEMBARACO | VARCHAR2(2) | Indica a UF desembaraço. | OPERACIONAL | — |
| LOCALDESEMBARACO | VARCHAR2(30) | Indica o local desembaraço. | OPERACIONAL | — |
| CODREMETENTEFRETE | NUMBER(6,0) | Indica o código do remetente do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| CODDESTINATARIOFRETE | NUMBER(6,0) | Indica o código do destinatário do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| CODVEICULO | NUMBER(4,0) | Indica o código do veículo do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Indica o código do motorista do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| CODPRACADESTFRETE | NUMBER(6,0) | Indica o código do frete (rota de entrega) do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| OBSCONHECFRETE | VARCHAR2(100) | Indica a observação do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLSECCAT | NUMBER(18,6) | Indica o valor de despesa com escolta.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLDESPACHO | NUMBER(18,6) | Indica o valor de despesa de despacho. (Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLLTR | NUMBER(18,6) | Indica o valor de despesa de LTR. (Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLPEDAGIO | NUMBER(18,6) | Indica o valor de despesa do pedágio.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| TENTATIVAENVIONFE | NUMBER(4,0) | Indica a quantidade de tentativas de envio da nota fiscal a SEFAZ. | OPERACIONAL | — |
| CLIENTE | VARCHAR2(40) | Razão social do cliente. | OPERACIONAL | — |
| CGC | VARCHAR2(18) | CNPJ do cliente. | OPERACIONAL | — |
| IE | VARCHAR2(15) | IE do cliente. | OPERACIONAL | — |
| TIPOFJ | VARCHAR2(1) | Tipo pessoa (em casos de dev. de clientes). | OPERACIONAL | — |
| CONSUMIDORFINAL | VARCHAR2(1) | Indica se cliente é consumidor final. | OPERACIONAL | — |
| CODATV1 | NUMBER(6,0) | Cód.Atividade do cliente. | OPERACIONAL | — |
| CODPAIS | NUMBER(6,0) | Código do País. | OPERACIONAL | — |
| DESCPAIS | VARCHAR2(60) | Descrição do País. | OPERACIONAL | — |
| CGCFILIAL | VARCHAR2(14) | CNPJ da filial. | OPERACIONAL | — |
| IEFILIAL | VARCHAR2(20) | IE da filial. | OPERACIONAL | — |
| UFFILIAL | VARCHAR2(2) | UF da filial. | OPERACIONAL | — |
| AGREGARSTPRODSINTEGRA | VARCHAR2(1) | Agregar ou não o ST ao valor dos itens (Sintegra). | OPERACIONAL | — |
| TIPOALIQOUTRASDESP | VARCHAR2(1) | Tipo de tributação do frete e despesas acessórias. | OPERACIONAL | — |
| IESUBSTTRIBUT | VARCHAR2(20) | IE como substituto tributário. | OPERACIONAL | — |
| UFCODIGO | VARCHAR2(2) | Código da UF. | OPERACIONAL | — |
| HISTORICO | VARCHAR2(1) | Gerou histórico para o registro, sim ou não. | OPERACIONAL | — |
| SUBSERIE | VARCHAR2(2) | Indica a subserie da nota fiscal. | OPERACIONAL | — |
| ESPECIEVOLUME | VARCHAR2(100) | Indica a especie dos volumes da nota fiscal. | OPERACIONAL | — |
| MARCARVOLUME | VARCHAR2(100) | Indica a marca dos produtos da nota fiscal. | OPERACIONAL | — |
| USAINTEGRACAOWMS | VARCHAR2(1) | Usa integração WMS | OPERACIONAL | — |
| ENVIADANFE | VARCHAR2(1) | NF-e já enviada ao cliente. | OPERACIONAL | — |
| AUTENTPGTOGNRE | VARCHAR2(200) | Autenticação bancaria. | OPERACIONAL | — |
| BANCOPGTOGNRE | VARCHAR2(50) | Banco de pagto. | OPERACIONAL | — |
| AGENCIAPGTOGNRE | VARCHAR2(30) | Agencia de pagto. | OPERACIONAL | — |
| VENDAASSISTIDA | VARCHAR2(1) | Indica se a NF é de venda assistida. | OPERACIONAL | — |
| CODEMITENTEPEDIDO | NUMBER(8,0) | Código do emitente do pedido. | OPERACIONAL | — |
| PERCCOMPROFISSIONAL | NUMBER(8,4) | Indica o percentual de comissao do profissional cadastrado na rotina 340. | OPERACIONAL | — |
| TIPOEMISSAO | VARCHAR2(1) | Tipo de emissão da NFE (Normal, Contingência, SCAN). \|Campo do tipo caracter, de tamanho 1, com valor default 1 | OPERACIONAL | — |
| ENVIADA | VARCHAR2(1) | Indica se em caso de contingência, já enviou para o SEFAZ. | OPERACIONAL | — |
| NUMLOTENFE | VARCHAR2(15) | Número de Lote da Nota Fiscal Eletrônica. | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Sem descrição | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDAECF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(45) | Sem descrição | OPERACIONAL | — |
| SITUACAONFE | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| PROTOCOLONFE | VARCHAR2(16) | Sem descrição | OPERACIONAL | — |
| DTHORANFE | DATE | Sem descrição | OPERACIONAL | — |
| IEENT | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| DTPGTOCAMPANHA | DATE | Sem descrição | OPERACIONAL | — |
| NUMECF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| GERACP | VARCHAR2(1) | Indica se pedido TV10 irá gerar Contas a Pagar. \|Campo do tipo caracter, de tamanho 1, com valor default N. | OPERACIONAL | — |
| RESERVARITENSTV7 | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLVERBACMVCLI | NUMBER(18,6) | Indica o valor total da verba CMV registrado no pedido. | OPERACIONAL | — |
| NUMPREVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| GERACAORAZAOAUXILIAR | VARCHAR2(1) | Indica que já foi importado na geração do Razão Auxiliar (rotina 1050). | OPERACIONAL | — |
| APRESENTOUCUPOMPROMOCAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NSU | NUMBER(10,0) | NSU (número sequencial único) que deve ser gerado e impresso em todas as notas fiscais (entrada e saída). | OPERACIONAL | — |
| DTNSU | DATE | Data e hora de geração do NSU (número sequencial único), que deve ser impresso em todas as notas fiscais (entrada e saída). | OPERACIONAL | — |
| NUMORCAFILIAL | NUMBER(10,0) | Número Orçamento da Filial. | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Região de preço usada na nota fiscal. | OPERACIONAL | — |
| PERDESCFIN | NUMBER(12,6) | Mesmo campo gravado no pedido, que é replicado durante o faturamento. | OPERACIONAL | — |
| CODCLIRECEBEDOR | NUMBER(6,0) | Indica o cliente recebedor da mercadoria em pedidos feitos para redes de clientes. | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DTHORACHEGADA | DATE | Sem descrição | OPERACIONAL | — |
| DTHORASAIDA | DATE | Sem descrição | OPERACIONAL | — |
| KMFINALENTREGA | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| BROKER | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERBASEREDOUTRASDESP | NUMBER(8,2) | Contém o percentual de redução para despesas acessórias (se houver). | OPERACIONAL | — |
| TIPOFRETE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TOTVLREDCOMISSSUP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| NUMORCA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMVIASPU | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODCONDICAOVENDA | NUMBER(6,0) | Indica o código da condição de venda. | OPERACIONAL | — |
| TOTVLDESCFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TOTVLDESCCOM | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TOTVLBONIFIC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TOTVLDESCFLEX | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TOTVLREDCOMISS | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCFRETE | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| NUMREGIAOFRETE | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| COMISSAOSUP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| DTEMISSAONFFORNEC | DATE | Sem descrição | OPERACIONAL | — |
| TOTPESOLIQ | NUMBER(18,6) | Peso liquido dos produtos. | OPERACIONAL | — |
| TOTPESOAGRUPADO | NUMBER(18,6) | Peso total agrupado. | OPERACIONAL | — |
| TOTPESOLIQAGRUPADO | NUMBER(18,6) | Peso total liquido agrupado. | OPERACIONAL | — |
| TOTVOLUMEAGRUPADO | NUMBER(18,6) | Volume total agrupado. | OPERACIONAL | — |
| VENDATRIANGULAR | VARCHAR2(1) | Venda Triangular. | OPERACIONAL | — |
| JUSTIFICATIVACONTIGENCIA | VARCHAR2(256) | Motivo da entrada de contigência. | OPERACIONAL | — |
| DTAHORAENTRADACONTIGENCIA | DATE | Data e Hora da entrada de contigência. | OPERACIONAL | — |
| CUSTOBONIFICACAO | VARCHAR2(1) | Custo da bonificação TV5. | OPERACIONAL | — |
| CODFORNECBONIFIC | NUMBER(6,0) | Código do Fornecedor da Bonificação TV5. | OPERACIONAL | — |
| CODBNF | NUMBER(4,0) | Código do tipo de bonificação TV5. | OPERACIONAL | — |
| TOTPESOBRUTO | NUMBER(18,6) | Total do peso bruto das mercadorias. | OPERACIONAL | — |
| DTSAIDANF | DATE | Data de emissão da Nota Fiscal. | OPERACIONAL | — |
| VLFRETERETIDO | NUMBER(14,2) | Valor de frete retido. | OPERACIONAL | — |
| VLSTFRETERETIDO | NUMBER(14,2) | Valor ST de frete retido. | OPERACIONAL | — |
| VLICMSANTECIPADO | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| VLTOTALNF | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| UF | VARCHAR2(2) | UF cliente. | OPERACIONAL | — |
| VLBASE | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLICMS | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLISENTAS | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLOUTRAS | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| NUMIDF | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| NUMFORMULARIO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREP | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLCUSTOCONT | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| DTDEVOL | DATE | Sem descrição | OPERACIONAL | — |
| NUMSELONF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMSEQMONTAGEM | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMVOLUME | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMCUPOM | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| VLRECEBIDODIN | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| VLRECEBIDOCH | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| VLRECEBIDOBOLETO | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| VLTROCO | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| CODFUNCLIBENT | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTLIBENT | DATE | Sem descrição | OPERACIONAL | — |
| VLDESCPROM | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| NUMVIAS | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODCONTRATO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| FRETEDESPACHO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| FRETEREDESPACHO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODFORNECFRETE | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| VLRECEBIDOCARTAO | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDAORIGEM | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTCANHOTO | DATE | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDADESTINO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODUSUR3 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODUSUR2 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| HORALANC | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| MINUTOLANC | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | Sem descrição | OPERACIONAL | — |
| EQUIPLANC | VARCHAR2(64) | Sem descrição | OPERACIONAL | — |
| FUNCLANC | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| VLBONIFIC | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| BCSTGNRE | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| ICMSRETIDOGNRE | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| SERIEECF | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| PRAZOPONDERADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTWMS | DATE | Sem descrição | OPERACIONAL | — |
| PRAZOMEDIO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZOADICIONAL | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| VLFRETENF | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| CODSUPERVISOR2 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODSUPERVISOR3 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| COMISSAO2 | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| COMISSAO3 | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLISS | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| NUMLANCCP | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMNFTRANSF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| TIPODEVOL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODCLINF | NUMBER(6,0) | Código do cliente para o endereço de entraga da NF. | OPERACIONAL | — |
| VLIR | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| SITUACAOCTE | NUMBER(10,0) | Situaçao do cte | OPERACIONAL | — |
| RECIBOCTE | VARCHAR2(20) | Recibo cte | OPERACIONAL | — |
| PROTOCOLOCTE | VARCHAR2(16) | Protocolo do cte | OPERACIONAL | — |
| DTHORAAUTORIZACAOSEFAZ | DATE | Indica a hora que foi autorizado no sefaz. | OPERACIONAL | — |
| CHAVECTE | VARCHAR2(44) | Chave do cte | OPERACIONAL | — |
| DTHORACANCELAMENTOSEFAZ | DATE | Indica a data e hora em que foi cancelada no sefaz. | OPERACIONAL | — |
| PROTOCOLOCANCELAMENTO | VARCHAR2(20) | Indica o número do protocolo de cancelamento. | OPERACIONAL | — |
| NUMLOTECTE | VARCHAR2(15) | Numero do lote do cte | OPERACIONAL | — |
| DTA_HORAENVIOSEFAZ | DATE | Data e hora do envio do cte ao sefaz | OPERACIONAL | — |
| AMBIENTECTE | VARCHAR2(1) | Ambiente do cte | OPERACIONAL | — |
| AMBIENTENFE | VARCHAR2(1) | Ambiente da nfe | OPERACIONAL | — |
| NUMSEQENTREGA | NUMBER(20,0) | Numero de sequencia de entrega | OPERACIONAL | — |
| HORAEMISSAO | VARCHAR2(8) | Hora da emissão da venda. | OPERACIONAL | — |
| CONTADORCUPOMFISCAL | NUMBER(6,0) | Contador cupom fiscal. | OPERACIONAL | — |
| CODPRODPREDOMINANTE | NUMBER(6,0) | Código produto predominante conhecimento de frete eletrônico. | OPERACIONAL | — |
| DTLIBERACAOENTREGA | DATE | Data de liberação de entrega do pedido na expedição. | OPERACIONAL | — |
| CODFUNCLIBERACAOENTREGA | NUMBER(8,0) | Código do funcionário que efetuou liberação de entrega do pedido na expedição. | OPERACIONAL | — |
| OBSNFE | CLOB | Observações da NF-e. | OPERACIONAL | — |
| TOTDIFALIQUOTAS | NUMBER(14,2) | Total do diferencial de alíquotas. | OPERACIONAL | — |
| DTHORARECIBODPEC | DATE | Data e hora do recibo DPEC. | OPERACIONAL | — |
| NUMTRANSVENDACONHEC | NUMBER(14,2) | Número de transação do conhecimento de frete. | OPERACIONAL | — |
| VLSEGURO | NUMBER(14,2) | Indica o valor de despesa de seguro da carga.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLDESPDENTRONF | NUMBER(14,2) | Indica o Valor outras despesas na NF. | OPERACIONAL | — |
| RECIBONFE | VARCHAR2(20) | Indica o recibo de envio de lote. | OPERACIONAL | — |
| LOTEDPEC | VARCHAR2(20) | Indica o número do lote dpec. | OPERACIONAL | — |
| RECIBODPEC | VARCHAR2(20) | Indica o recibo de envio de lote dpec. | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(1) | Indica o ambiente em que foi enviada a nota. | OPERACIONAL | — |
| DTFECHA | DATE | Data de fechamento da carga. | OPERACIONAL | — |
| NUMCONTRATO | NUMBER(8,0) | Indica o número do contrato. | OPERACIONAL | — |
| DTFECHACCRCA | DATE | Indica se foi lançado saldo no contacorrente do RCA para a NF. | OPERACIONAL | — |
| CONTRIBUINTE | VARCHAR2(1) | Indica se o e contribuinte ou não. | OPERACIONAL | — |
| DTCANCELWMS | DATE | Indica se o processo do WMS foi cancelado. | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Valor do PIS a ser lançado na Geração de Nota Fiscal de Prestação de Serviço (rotina 1446). | OPERACIONAL | — |
| VLCOFINS | NUMBER(18,6) | Indica o valor total de crédito de COFINS na NF. | OPERACIONAL | — |
| CODFISCALNF | NUMBER(8,0) | Indica o código fiscal da NF. | OPERACIONAL | — |
| DTLANCTO | DATE | Indica a data da inclusão do lançamento. | OPERACIONAL | — |
| RECARGA | VARCHAR2(1) | Indica pedido de recarga. | OPERACIONAL | — |
| PROTOCOLONFECAN | VARCHAR2(16) | Indica o protocolo de cancelamento da NF-e. | OPERACIONAL | — |
| PROTOCOLONFEAUTO | VARCHAR2(16) | Indica o protocolo de autorizaçãoda NF-e. | OPERACIONAL | — |
| COMISSAOMOT | NUMBER(12,2) | Indica o valor de comissão para o motorista. | OPERACIONAL | — |
| DTPAGCOMISSAOPROF | DATE | Indica quando a comissão foi paga para o profissional. | OPERACIONAL | — |
| CODUSUR4 | NUMBER(6,0) | Indica o código do terceiro profissional. | OPERACIONAL | — |
| COMISSAO4 | NUMBER(12,2) | Indica a comissão do terceiro profissional. | OPERACIONAL | — |
| CLIENTEFONTEST | VARCHAR2(1) | Indica o cliente fonte ST. | OPERACIONAL | — |
| ORGAOPUB | VARCHAR2(1) | Indica orgão público. | OPERACIONAL | — |
| TRANSPORTADORA | VARCHAR2(40) | Indica a transportadora. | OPERACIONAL | — |
| CODCLIFILIAL | NUMBER(6,0) | Indica o código do cliente para a filial. | OPERACIONAL | — |
| CGCFRETE | VARCHAR2(18) | CNPJ do transportador. | OPERACIONAL | — |
| IEFRETE | VARCHAR2(15) | IE do transportador. | OPERACIONAL | — |
| UFFRETE | VARCHAR2(2) | UF do transportador. | OPERACIONAL | — |
| VLPAUTAFRETE | NUMBER(12,2) | Vl.Pauta do frete na nota. | OPERACIONAL | — |
| COBRANCA | VARCHAR2(30) | Cobrança utilizada para a nota. | OPERACIONAL | — |
| ENDERECO | VARCHAR2(40) | Endereço do cliente. | OPERACIONAL | — |
| BAIRRO | VARCHAR2(40) | Bairro do cliente. | OPERACIONAL | — |
| MUNICIPIO | VARCHAR2(30) | Municpio do cliente. | OPERACIONAL | — |
| CEP | VARCHAR2(10) | CEP do cliente. | OPERACIONAL | — |
| SULFRAMA | VARCHAR2(15) | Incrição Suframa do cliente. | OPERACIONAL | — |
| CODMUNICIPIO | NUMBER(10,0) | Cód.Municipio do cliente. | OPERACIONAL | — |
| PLACAVEIC | VARCHAR2(10) | Placa do veículo utilizado para transporte. | OPERACIONAL | — |
| ESPECIE | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DTSAIDA | DATE | Sem descrição | OPERACIONAL | — |
| VLTOTAL | NUMBER(12,2) | Valor total. | OPERACIONAL | — |
| CODCONT | VARCHAR2(8) | Sem descrição | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CAIXA | NUMBER(8,0) | Caixa | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DTENTREGA | DATE | Sem descrição | OPERACIONAL | — |
| COMISSAO | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLTOTGER | NUMBER(12,2) | Valor total. | OPERACIONAL | — |
| VLTABELA | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| VLDESCONTO | NUMBER(12,2) | Valor total do desconto. | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(25) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLFRETE | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| TOTPESO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TOTVOLUME | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODPRACA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NUMITENS | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODEMITENTE | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTCANCEL | DATE | Sem descrição | OPERACIONAL | — |
| NUMCAR | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| STRIBUT | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| ICMSRETIDO | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| BCST | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| CODDEVOL | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NFFORNEC | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODDOC | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPLPAG | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMTAB | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Sem descrição | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Indica a condição da venda. | OPERACIONAL | — |
| VLDEVOLUCAO | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLBASEIPI | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLIPI | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | DADOS DO STATUS DO REGISTRO | OPERACIONAL | — |
| UTILIZAIPICALCICMS | VARCHAR2(1) | Utiliza IPI no calculo de ICMS | OPERACIONAL | — |
| GERANFVENDA | VARCHAR2(1) | Informa se o número da nota foi gerado automatico. | OPERACIONAL | — |
| NUMREMESSA | NUMBER(10,0) | Número remessa garantia | OPERACIONAL | — |
| TIPOMOVGARANTIA | NUMBER(3,0) | Tipo movimentação grantia | OPERACIONAL | — |
| NFDEVENTFUTURA | VARCHAR2(1) | Devolução NF entrega Futura | OPERACIONAL | — |
| USAMULTUNIDITEM | VARCHAR2(1) | Usa multimplas unidades (Master ou Venda) por item na entrada mercadoria | OPERACIONAL | — |
| APROVEITASTDEVFORNEC | VARCHAR2(1) | Aproveita ST NF na devolução a fornecedor | OPERACIONAL | — |
| NFBRINDE | VARCHAR2(1) | Nota de Brinde | OPERACIONAL | — |
| DEDUZIRICMSBASEPISCOFINS | VARCHAR2(1) | Deduzir valor do ICMS da Base de Cálculo do Pis/Cofins | OPERACIONAL | — |
| DEDUZFUNCEPBASEPISCOFINS | VARCHAR2(1) | Deduzir valor do FUNCEP da Base de Cálculo do Pis/Cofins | OPERACIONAL | — |
| TIPOPRESENCAADQUIRINTE | VARCHAR2(1) | Tipo presença do adquirinte | OPERACIONAL | — |
| CNPJINTERMEDIADOR | VARCHAR2(20) | CNPJ do Intermediador da Transação | OPERACIONAL | — |
| DESCINTERMEDIADOR | VARCHAR2(60) | Nome do usuário ou identificação do perfil do vendedor no site do intermediador | OPERACIONAL | — |
| NATOPERNFE | VARCHAR2(60) | Nat. Operação Nfe | OPERACIONAL | — |
| MOTESTORNONFE | VARCHAR2(250) | Motivo de estorno Nfe | OPERACIONAL | — |
| VLCBS | NUMBER(15,2) | Valor total da CBS | OPERACIONAL | — |
| VLIBSUF | NUMBER(15,2) | Valor total do IBS de competência da UF | OPERACIONAL | — |
| VLTOTALIS | NUMBER(18,6) | Total do imposto seletivo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
