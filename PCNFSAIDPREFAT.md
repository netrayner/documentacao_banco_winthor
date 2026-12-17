# 📊 Tabela: PCNFSAIDPREFAT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| AGENCIAPGTOGNRE | VARCHAR2(30) | Agencia de pagto. | OPERACIONAL | — |
| AGREGARSTPRODSINTEGRA | VARCHAR2(1) | Agregar ou não o ST ao valor dos itens (Sintegra). | OPERACIONAL | — |
| AGREGASTVLMERC | VARCHAR2(1) | Agregar valor de ST ao valor da mercadoria. | OPERACIONAL | — |
| ALIQICMOUTRASDESP | NUMBER(4,2) | Aliq.ICMS da despesa na nota fiscal. | OPERACIONAL | — |
| ALIQUOTA | NUMBER(7,2) | Indica a alíquota de ICMS.\|Campo do tipo numérico, de tamanho 7, com 2 casas decimais. | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(1) | Indica o ambiente em que foi enviada a nota. | OPERACIONAL | — |
| AMBIENTECTE | VARCHAR2(1) | Ambiente do cte | OPERACIONAL | — |
| AMBIENTENFE | VARCHAR2(1) | Ambiente da nfe | OPERACIONAL | — |
| APRESENTOUCUPOMPROMOCAO | VARCHAR2(1) | Apresentou cupom na promoção | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(100) | Assinatura do registro | OPERACIONAL | — |
| ATACADISTA | VARCHAR2(1) | Indica se o cliente é atacadista. | OPERACIONAL | — |
| AUTENTPGTOGNRE | VARCHAR2(200) | Autenticação bancaria. | OPERACIONAL | — |
| BAIRRO | VARCHAR2(40) | Bairro do cliente. | OPERACIONAL | — |
| BAIRROCOLETA | VARCHAR2(60) | Bairro do local de Coleta do CTE | OPERACIONAL | — |
| BANCOPGTOGNRE | VARCHAR2(50) | Banco de pagto. | OPERACIONAL | — |
| BCST | NUMBER(14,2) | Base de Cálculo ST. | OPERACIONAL | — |
| BCSTGNRE | NUMBER(14,2) | Base de Cálculo GNRE. | OPERACIONAL | — |
| BROKER | VARCHAR2(1) | Opção de Broker. | OPERACIONAL | — |
| CAIXA | NUMBER(8,0) | Caixa | OPERACIONAL | — |
| CARTAODOTZ | VARCHAR2(18) | Número do CPF do cliente ou Número do cartão de fidelidade DOTZ. | OPERACIONAL | — |
| CEP | VARCHAR2(10) | CEP do cliente. | OPERACIONAL | — |
| CGC | VARCHAR2(18) | CNPJ do cliente. | OPERACIONAL | — |
| CGCFILIAL | VARCHAR2(14) | CNPJ da filial. | OPERACIONAL | — |
| CGCFRETE | VARCHAR2(18) | CNPJ do transportador. | OPERACIONAL | — |
| CHAVECTE | VARCHAR2(44) | Chave do cte | OPERACIONAL | — |
| CHAVECTEANULACAO | VARCHAR2(45) | Chave de acesso do CT-e de Anulação | OPERACIONAL | — |
| CHAVECTEREF | VARCHAR2(45) | Chave do cte referenciado | OPERACIONAL | — |
| CHAVECTESUBSTITUICAO | VARCHAR2(45) | Chave de acesso do CT-e a ser substituido (original) | OPERACIONAL | — |
| CHAVECTETOMADORSUB | VARCHAR2(45) | Chave de acesso do CT-e emitido pelo Tomador | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(45) | Chave do nfe | OPERACIONAL | — |
| CHAVENFETOMADORSUB | VARCHAR2(45) | Chave de acesso da NF-e emitida pelo Tomador | OPERACIONAL | — |
| CHAVESAT | VARCHAR2(400) | Chave NFCE gerada pelo SAT | OPERACIONAL | — |
| CLIENTE | VARCHAR2(60) | Razão social do cliente. | OPERACIONAL | — |
| CLIENTEFONTEST | VARCHAR2(1) | Indica o cliente fonte ST. | OPERACIONAL | — |
| CNPJCISP | VARCHAR2(8) | CNPJ do CISP | OPERACIONAL | — |
| CNPJCOLETA | VARCHAR2(18) | CNPJ do local de Coleta do CTE | OPERACIONAL | — |
| CNPJCPFCTEREF | VARCHAR2(18) | CNPJ/CPF do cte referenciado | OPERACIONAL | — |
| CNPJCPFEMITENTESUB | VARCHAR2(14) | CNPJ ou CPF do emitente | OPERACIONAL | — |
| CNPJFORNEC | VARCHAR2(18) | CNPF do Fornecedor. | OPERACIONAL | — |
| CNPJFORNECPEDAGIO | VARCHAR2(18) | CPNJ da empresa fornecedora do vale pedagio | OPERACIONAL | — |
| CNPJRESPONSAVEL | VARCHAR2(18) | CNPF do Responsavel. | OPERACIONAL | — |
| CNPJSEGURADORA | VARCHAR2(14) | CNPJ da seguradora | OPERACIONAL | — |
| COBRANCA | VARCHAR2(30) | Cobrança utilizada para a nota. | OPERACIONAL | — |
| CODATV1 | NUMBER(6,0) | Cód.Atividade do cliente. | OPERACIONAL | — |
| CODAUTENTICACAO | VARCHAR2(255) | Código de autenticação | OPERACIONAL | — |
| CODBNF | NUMBER(4,0) | Código do tipo de bonificação TV5. | OPERACIONAL | — |
| CODCIDADECOLETA | NUMBER(6,0) | Código da Cidade do local de Coleta do CTE | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do Cliente | OPERACIONAL | — |
| CODCLIFILIAL | NUMBER(6,0) | Indica o código do cliente para a filial. | OPERACIONAL | — |
| CODCLINF | NUMBER(6,0) | Código do cliente para o endereço de entraga da NF. | OPERACIONAL | — |
| CODCLIRECEBEDOR | NUMBER(6,0) | Indica o cliente recebedor da mercadoria em pedidos feitos para redes de clientes. | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código de cobrança | OPERACIONAL | — |
| CODCOBSEFAZ | VARCHAR2(4) | Código de cobrança da SEFAZ | OPERACIONAL | — |
| CODCONDICAOVENDA | NUMBER(6,0) | Indica o código da condição de venda. | OPERACIONAL | — |
| CODCONSIGNATARIOFRETE | NUMBER(8,0) | Indica o código do consignatário do conhecimento de frete. | OPERACIONAL | — |
| CODCONT | VARCHAR2(8) | Código da Conta. | OPERACIONAL | — |
| CODCONTCLI | NUMBER(10,0) | Código da conta de cliente. | OPERACIONAL | — |
| CODCONTRATO | NUMBER(6,0) | Código do Contrato. | OPERACIONAL | — |
| CODDESTINATARIOFRETE | NUMBER(6,0) | Indica o código do destinatário do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| CODDEVOL | NUMBER(4,0) | Código da Devolução. | OPERACIONAL | — |
| CODDOC | VARCHAR2(4) | Código do Documento. | OPERACIONAL | — |
| CODEDITAL | NUMBER(9,0) | Código Edital | OPERACIONAL | — |
| CODEMITENTE | NUMBER(8,0) | Código do emitente. | OPERACIONAL | — |
| CODEMITENTEPEDIDO | NUMBER(8,0) | Código do emitente do pedido. | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do Departamento. | OPERACIONAL | — |
| CODEXPORTADOR | NUMBER(6,0) | Indica o código de exportador. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código filial | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Indica o código fiscal da NF. | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Código Fiscal | OPERACIONAL | — |
| CODFISCALFRETE | NUMBER(4,0) | Código fiscal do frete. | OPERACIONAL | — |
| CODFISCALNF | NUMBER(8,0) | Código fical da NF. | OPERACIONAL | — |
| CODFISCALOUTRASDESP | NUMBER(4,0) | CFOP da despesa na nota fiscal. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor. | OPERACIONAL | — |
| CODFORNECBONIFIC | NUMBER(6,0) | Código do Fornecedor da Bonificação TV5. | OPERACIONAL | — |
| CODFORNECFRETE | NUMBER(6,0) | Código do fornecedor de frete. | OPERACIONAL | — |
| CODFORNECFRETECTEREF | NUMBER(6,0) | Código do fornecedor de frete referenciado (redespacho) informado na 1450 | OPERACIONAL | — |
| CODFORNECREDESPACHO | NUMBER(6,0) | Código fornecedore frete redespacho. | OPERACIONAL | — |
| CODFORNECTRANSPAUTONOMO | NUMBER(10,0) | Indica o código do transportador autônomo do frete | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Código do funcionário que cancelou. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código do funcionário que realizou o lançamento. | OPERACIONAL | — |
| CODFUNCLIBENT | NUMBER(8,0) | Código Funcionário Cliente Entrada | OPERACIONAL | — |
| CODFUNCLIBERACAOENTREGA | NUMBER(8,0) | Código do funcionário que efetuou liberação de entrega do pedido na expedição. | OPERACIONAL | — |
| CODGERENTE | NUMBER(4,0) | Código do Gerente do RCA | OPERACIONAL | — |
| CODIBGE | NUMBER(10,0) | Código da cidade no IBGE. | OPERACIONAL | — |
| CODMEDICOPRESCRIT | NUMBER(6,0) | Código do Médico Prescritor. | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Indica o código do motorista do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| CODMUNICIPIO | NUMBER(10,0) | Cód.Municipio do cliente. | OPERACIONAL | — |
| CODPAIS | NUMBER(6,0) | Código do País. | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código Plano de Pagamento | OPERACIONAL | — |
| CODPRACA | NUMBER(6,0) | Código da praça. | OPERACIONAL | — |
| CODPRACADESTFRETE | NUMBER(6,0) | Indica o código do frete (rota de entrega) do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| CODPRODNFAJUSTE | VARCHAR2(60) | Código de produto para NF-e de ajuste | OPERACIONAL | — |
| CODPRODPREDOMINANTE | NUMBER(6,0) | Código produto predominante conhecimento de frete eletrônico. | OPERACIONAL | — |
| CODRECEBFRETECTEREF | NUMBER(6,0) | Código do Recebedor de frete referenciado(redespacho) informado na 1450 | OPERACIONAL | — |
| CODREMETENTEFRETE | NUMBER(6,0) | Indica o código do remetente do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| CODRETENCAOCPRB | NUMBER(1,0) | Código de retenção do CPRB | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Código Situação Tributário PIS COFINS | OPERACIONAL | — |
| CODSTATUSSAT | NUMBER(10,0) | Status da venda | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Código do supervisor | OPERACIONAL | — |
| CODSUPERVISOR2 | NUMBER(4,0) | Código do supervisor 2 | OPERACIONAL | — |
| CODSUPERVISOR3 | NUMBER(4,0) | Código do supervisor 3 | OPERACIONAL | — |
| CODTRANSPAUTONOMO | NUMBER(10,0) | Indica o código do transportador autônomo | OPERACIONAL | — |
| CODUNIDADEEXECUTORA | VARCHAR2(20) | Código da unidade executora. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Indica o código do RCA | OPERACIONAL | — |
| CODUSUR2 | NUMBER(4,0) | Indica o código do primeiro profissional. | OPERACIONAL | — |
| CODUSUR3 | NUMBER(4,0) | Indica o código do segundo profissional. | OPERACIONAL | — |
| CODUSUR4 | NUMBER(6,0) | Indica o código do terceiro profissional. | OPERACIONAL | — |
| CODVEICULO | NUMBER(5,0) | Indica o código do veículo do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| CODVEICULO1 | NUMBER(4,0) | Código do Veículo 1 | OPERACIONAL | — |
| CODVEICULO2 | NUMBER(4,0) | Código do Veículo 2 | OPERACIONAL | — |
| COFINSRETIDO | VARCHAR2(1) | Identificar se foi retido cofins na nota fiscal de saída | OPERACIONAL | — |
| COMISSAO | NUMBER(12,2) | Indica a comissão do RCA | OPERACIONAL | — |
| COMISSAO2 | NUMBER(12,2) | Indica a comissão do primeiro profissional. | OPERACIONAL | — |
| COMISSAO3 | NUMBER(12,2) | Indica a comissão do segundo profissional. | OPERACIONAL | — |
| COMISSAO4 | NUMBER(12,2) | Indica a comissão do terceiro profissional. | OPERACIONAL | — |
| COMISSAOMOT | NUMBER(12,2) | Indica o valor de comissão para o motorista. | OPERACIONAL | — |
| COMISSAOSUP | NUMBER(18,6) | Indica a comissão do Supervisor | OPERACIONAL | — |
| COMPLEMENTOCOLETA | VARCHAR2(60) | Complemento do local de Coleta do CTE | OPERACIONAL | — |
| CONDFINANC | VARCHAR2(9) | Condição de financiamento suppliercard. | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Indica a condição da venda. | OPERACIONAL | — |
| CONFERIDO | VARCHAR2(1) | Nota Fiscal Conferida. | OPERACIONAL | — |
| CONSUMIDORFINAL | VARCHAR2(1) | Indica se cliente é consumidor final. | OPERACIONAL | — |
| CONSUMIUNUMCTE | VARCHAR2(1) | Consumiu número de cte | OPERACIONAL | — |
| CONSUMIUNUMNFE | VARCHAR2(1) | Se já tem um número de Nfe para o registro. | OPERACIONAL | — |
| CONTADORCUPOMFISCAL | NUMBER(6,0) | Contador cupom fiscal. | OPERACIONAL | — |
| CONTAORDEM | VARCHAR2(1) | Indica que a venda TV7, TV8 é do tipo conta e ordem. | OPERACIONAL | — |
| CONTRIBUINTE | VARCHAR2(1) | Indica se o e contribuinte ou não. | OPERACIONAL | — |
| CPNJRESPONSAVELPEDAGIO | VARCHAR2(18) | CNPJ do responsável pelo pagamento do vale pedágio | OPERACIONAL | — |
| CSLLRETIDO | VARCHAR2(1) | Identificar se foi retido csll na nota fiscal de saída | OPERACIONAL | — |
| CTECODTOMADORSERVICO | NUMBER(6,0) | Código do tomador de serviço cte subcontratado | OPERACIONAL | — |
| CTECODTRANSPSUBCONTRATADO | NUMBER(6,0) | Código do veiculo cte subcontratado | OPERACIONAL | — |
| CTECODTRANSPSUBCONTRATANTE | NUMBER(6,0) | Código da transportadora cte subcontratante | OPERACIONAL | — |
| CTECODVEICULOSUBCONTRATANTE | NUMBER(6,0) | Código do veiculo cte subcontratante | OPERACIONAL | — |
| CTEGLOBALIZADO | VARCHAR2(1) | CT-e Globalizado (Sim ou Não) | OPERACIONAL | — |
| CTEREGIMEESPECIAL | VARCHAR2(1) | Define se o CT-e emitido pela rotina 1450 faz parte do regime especial PTA nº 45.000008189-09 | OPERACIONAL | — |
| CTESUBCONTRATADOCHAVECTEREF | VARCHAR2(45) | Chave do cte referenciado pelo tomador serviço | OPERACIONAL | — |
| CUSTOBONIFICACAO | VARCHAR2(1) | Custo da bonificação TV5. | OPERACIONAL | — |
| DATAEMPENHO | DATE | Data de Empenho. | OPERACIONAL | — |
| DATAHORAEMISSAOSAT | DATE | Data Hora Aprovação da venda | OPERACIONAL | — |
| DATAHORAREGISTROEPEC | DATE | Data e hora de registro do EPEC | OPERACIONAL | — |
| DEDUZIRDESONERORGAOPUB | VARCHAR2(1) | Deduzir ICMS desonerado NF Licitação Orgãos Públicos | OPERACIONAL | — |
| DEPOSITOFECHADO | VARCHAR2(1) | Identificação de deposito fechado | OPERACIONAL | — |
| DESCPAIS | VARCHAR2(60) | Descrição do País. | OPERACIONAL | — |
| DESCRICAOPRODNFAJUSTE | VARCHAR2(120) | Descrição do produto paa NF ajuste | OPERACIONAL | — |
| DESPESASRATEADA | VARCHAR2(1) | Informar se o frete e outras despesas foram rateados nos itens. | OPERACIONAL | — |
| DEVSIMBOLICA | VARCHAR2(1) | Esse atributo serve para identificar se a operação, é uma devolução simbólica ou não. | OPERACIONAL | — |
| DIGITOVERIFICADORNFSE | VARCHAR2(100) | Digito Verificardor NFSE | OPERACIONAL | — |
| DOCEMISSAO | VARCHAR2(2) | Tipo de documento de emissão da venda. | OPERACIONAL | — |
| DTA_HORAENVIOSEFAZ | DATE | Data e Hora da entrada de contigência. | OPERACIONAL | — |
| DTAHORAENTRADACONTIGENCIA | DATE | Data e hora do envio do cte ao sefaz | OPERACIONAL | — |
| DTCANCEL | DATE | Data cancelamento | OPERACIONAL | — |
| DTCANCELWMS | DATE | Indica se o processo do WMS foi cancelado. | OPERACIONAL | — |
| DTCANHOTO | DATE | Data do canhoto | OPERACIONAL | — |
| DTDENEGADA | DATE | Data denegada | OPERACIONAL | — |
| DTDEVOL | DATE | Data Devolução | OPERACIONAL | — |
| DTEMISSAOCTEREF | DATE | Data de emissão do cte referenciado | OPERACIONAL | — |
| DTEMISSAODECLARACAO | DATE | Data de emissão da declaração emitida pelo tomador do Ct-e, quando este não for contribuinte | OPERACIONAL | — |
| DTEMISSAODOCSUB | DATE | Data da emissão do documento fiscal | OPERACIONAL | — |
| DTEMISSAONFFORNEC | DATE | Data da emissão da NF do fornecedor. | OPERACIONAL | — |
| DTENTREGA | DATE | Data da entrega. | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Data da exportação do servidor interno. | OPERACIONAL | — |
| DTEXPORTACAOWMS | DATE | Data e hora de exportação | OPERACIONAL | — |
| DTFAT | DATE | Data de faturamento | OPERACIONAL | — |
| DTFECHA | DATE | Data de fechamento da carga. | OPERACIONAL | — |
| DTFECHACCRCA | DATE | Indica se foi lançado saldo no contacorrente do RCA para a NF. | OPERACIONAL | — |
| DTHORAAUTORIZACAOSEFAZ | DATE | Indica a hora que foi autorizado no sefaz. | OPERACIONAL | — |
| DTHORACANCELAMENTOSEFAZ | DATE | Indica a data e hora em que foi cancelada no sefaz. | OPERACIONAL | — |
| DTHORACHEGADA | DATE | Data da hora de chegada. | OPERACIONAL | — |
| DTHORACTE | DATE | Data e Hora do CTE. | OPERACIONAL | — |
| DTHORANFE | DATE | Data e hora da NFE | OPERACIONAL | — |
| DTHORARECIBODPEC | DATE | Data e hora do recibo DPEC. | OPERACIONAL | — |
| DTHORASAIDA | DATE | Data e hora da saída. | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Data de importação do servidor principal. | OPERACIONAL | — |
| DTIMPORTACAOWMS | DATE | Data  e hora de importação | OPERACIONAL | — |
| DTLANCTO | DATE | Indica a data da inclusão do lançamento. | OPERACIONAL | — |
| DTLIBENT | DATE | Data de liberação da entrega. | OPERACIONAL | — |
| DTLIBERACAOENTREGA | DATE | Data de liberação de entrega do pedido na expedição. | OPERACIONAL | — |
| DTMOVIMENTOCX | DATE | Data da movimentacao do caixa. | OPERACIONAL | — |
| DTNSU | DATE | Data e hora de geração do NSU (número sequencial único), que deve ser impresso em todas as notas fiscais (entrada e saída). | OPERACIONAL | — |
| DTPAGARREC | DATE | Data do Pagamento | OPERACIONAL | — |
| DTPAGCOMISSAO | DATE | Data de pagamento da comissão | OPERACIONAL | — |
| DTPAGCOMISSAOOP | DATE | Fechamento de comissão do Operador | OPERACIONAL | — |
| DTPAGCOMISSAOPROF | DATE | Indica quando a comissão foi paga para o profissional. | OPERACIONAL | — |
| DTPAGDOTZ | DATE | Data do pagamento para Dotz. | OPERACIONAL | — |
| DTPGTOCAMPANHA | DATE | Data de pagamento da campanha. | OPERACIONAL | — |
| DTSAIDA | DATE | Data de saída | OPERACIONAL | — |
| DTSAIDANF | DATE | Data de emissão da Nota Fiscal. | OPERACIONAL | — |
| DTVENCARREC | DATE | Data do Vencimento | OPERACIONAL | — |
| DTWMS | DATE | Data da expedição | OPERACIONAL | — |
| EMAILDEST | VARCHAR2(100) | E-mail do destinatário | OPERACIONAL | — |
| EMAILFRETE | VARCHAR2(100) | E-mail fornecedor frete. | OPERACIONAL | — |
| EMAILFRETEREDESPACHO | VARCHAR2(100) | E-mail fornecedor frete redespacho. | OPERACIONAL | — |
| EMISSNUMAUTOMATICO | VARCHAR2(1) | Emissão de nota própia | OPERACIONAL | — |
| ENDERECO | VARCHAR2(40) | Endereço do cliente. | OPERACIONAL | — |
| ENTREGA | VARCHAR2(1) | Indica se o item será entregue ao invés de ser retirando em venda balcão. | OPERACIONAL | — |
| ENVIADA | VARCHAR2(1) | Indica se em caso de contingência, já enviou para o SEFAZ. | OPERACIONAL | — |
| ENVIADANFE | VARCHAR2(1) | NF-e já enviada ao cliente. | OPERACIONAL | — |
| ENVIADOEMAILCANCELADO | VARCHAR2(1) | Envio de e-mail cancelado. | OPERACIONAL | — |
| EQUIPLANC | VARCHAR2(64) | Equipamento Lançamento | OPERACIONAL | — |
| ESPECIE | VARCHAR2(2) | indica a espécie. | OPERACIONAL | — |
| ESPECIEVOLUME | VARCHAR2(100) | Indica a especie dos volumes da nota fiscal. | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | grava o valor do parâmetro no momento da geração da nota fiscal | OPERACIONAL | — |
| FIL_MONTARKITAUTOMATICAMENTE | VARCHAR2(1) | Finalidade NF-e | OPERACIONAL | — |
| FINALIDADENFE | VARCHAR2(2) | Formulário da nota fiscal | OPERACIONAL | — |
| FORMULARIO | NUMBER(10,0) | Campo que grava a venda do cliente como venda com entrega pelo fornecedor. | OPERACIONAL | — |
| FORNECENTREGA | VARCHAR2(1) | Fornecedor de entrega | OPERACIONAL | — |
| FRETEDESPACHO | VARCHAR2(1) | Fornecedor de despacho | OPERACIONAL | — |
| FRETEREDESPACHO | VARCHAR2(1) | Frete de despacho. | OPERACIONAL | — |
| FUNCLANC | VARCHAR2(30) | Funcionário de Lançamento | OPERACIONAL | — |
| GERACAORAZAOAUXILIAR | VARCHAR2(1) | Indica que já foi importado na geração do Razão Auxiliar (rotina 1050). | OPERACIONAL | — |
| GERACP | VARCHAR2(1) | Indica se pedido TV10 irá gerar Contas a Pagar. Campo do tipo caracter, de tamanho 1, com valor default 'N' . | OPERACIONAL | — |
| GERANFVENDA | VARCHAR2(1) | Informa se o número da nota foi gerado automatico. | OPERACIONAL | — |
| GERARBCRNFE | VARCHAR2(1) | Geração de base de cálculo NFE | OPERACIONAL | — |
| GERARCPTRANSPAUNOTOMO | VARCHAR2(1) | Inserir os valores Base e ST BCR no XML da NF-e | OPERACIONAL | — |
| HISTORICO | VARCHAR2(1) | Indica se irá gerar contas à pagar para o transportador autônomo | OPERACIONAL | — |
| HORAEMISSAO | VARCHAR2(8) | Gerou histórico para o registro, sim ou não. | OPERACIONAL | — |
| HORAENTREGA | NUMBER(2,0) | Hora da emissão da venda. | OPERACIONAL | — |
| HORALANC | VARCHAR2(2) | Hora de entrega | OPERACIONAL | — |
| HORASAIDA | NUMBER(2,0) | Hora de saída | OPERACIONAL | — |
| ICMSRETIDO | NUMBER(14,2) | ICMS retido | OPERACIONAL | — |
| ICMSRETIDOGNRE | NUMBER(14,2) | ICMS retido GNRE | OPERACIONAL | — |
| IDENTIFICARCLIENTENFCE | VARCHAR2(1) | Indentificar cliente NFC-e | OPERACIONAL | — |
| IDINTEGRACAOMYFROTA | RAW(16) | Identifica a integração com My Frota. | OPERACIONAL | — |
| IDLOCALDESTMERC | VARCHAR2(1) | Identificação do local de destino da mercadoria | OPERACIONAL | — |
| IDPARCEIRO | VARCHAR2(15) | Id do parceiro da assinatura do registro | OPERACIONAL | — |
| IDTIPOPRESENCA | VARCHAR2(2) | Indica o tipo de presença do comprador no estabelecimento no momento da operação | OPERACIONAL | — |
| IE | VARCHAR2(15) | Inscrição Estadual do Cliente | OPERACIONAL | — |
| IECTEREF | VARCHAR2(20) | Inscrição estadual do cte referenciado | OPERACIONAL | — |
| IEENT | VARCHAR2(15) | Inscrição Estadual de Entrada | OPERACIONAL | — |
| IEFILIAL | VARCHAR2(20) | Inscrição Estadual da Filial | OPERACIONAL | — |
| IEFRETE | VARCHAR2(15) | Inscrição Estadual do Frete. | OPERACIONAL | — |
| IESUBSTTRIBUT | VARCHAR2(20) | Inscrição estadual como substituto tributário. | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Importado do servidor principal. | OPERACIONAL | — |
| IMPRIMIUDACTEJUNTODANFE | VARCHAR2(1) | Imprimiu o DACTe junto ao DANFe vinculado (Se S, significa que o Cte foi impresso junto a Nfe vinculada) | OPERACIONAL | — |
| INDICPRESTSERV | NUMBER(1,0) | Indicativo de Prestação de Serviços | OPERACIONAL | — |
| INFGLOBALIZADO | VARCHAR2(256) | Informações adicionais do Cte Globalizado | OPERACIONAL | — |
| INSSRETIDO | VARCHAR2(1) | Identificar se foi retido INSS na nota fiscal de saída | OPERACIONAL | — |
| INUTILIZADA | VARCHAR2(1) | Informa se foi inutilização de numeração. | OPERACIONAL | — |
| IRRRETIDO | VARCHAR2(1) | Identificar se foi retido IRR na nota fiscal de saída | OPERACIONAL | — |
| JUSTIFICATIVACONTIGENCIA | VARCHAR2(256) | Motivo da entrada de contigência. | OPERACIONAL | — |
| KMFINALENTREGA | NUMBER(12,2) | km final de entrega. | OPERACIONAL | — |
| LINKNFSE | VARCHAR2(100) | Link de consulta NFSE | OPERACIONAL | — |
| LOCALDESEMBARACO | VARCHAR2(30) | Indica o local desembaraço. | OPERACIONAL | — |
| LOGRADOUROCOLETA | VARCHAR2(60) | Logradouro do local de Coleta do CTE | OPERACIONAL | — |
| LOTEDPEC | VARCHAR2(20) | Indica o número do lote dpec. | OPERACIONAL | — |
| MARCARVOLUME | VARCHAR2(100) | Indica a marca dos produtos da nota fiscal. | OPERACIONAL | — |
| MD5LISTAARQ | VARCHAR2(300) | MD5 da lista de arquivos PAF-ECF | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| MENSAGEMPISCOFINS | VARCHAR2(4000) | Mensagens da tributação PIS/COFINS | OPERACIONAL | — |
| MINUTOENTREGA | NUMBER(2,0) | Minuto de entrega | OPERACIONAL | — |
| MINUTOLANC | VARCHAR2(2) | Minuto do lançamento. | OPERACIONAL | — |
| MINUTOSAIDA | NUMBER(2,0) | Minuto de saída | OPERACIONAL | — |
| MODELODOCSUB | VARCHAR2(2) | Modelo do documento fiscal | OPERACIONAL | — |
| MOTESTORNONFE | VARCHAR2(250) | Motivo de estorno Nfe | OPERACIONAL | — |
| MOTORISTAVEICULO | VARCHAR2(40) | Motorista Veículo | OPERACIONAL | — |
| MUNICIPIO | VARCHAR2(30) | Municpio do cliente. | OPERACIONAL | — |
| NATOPERNFE | VARCHAR2(60) | Nat. Operação Nfe | OPERACIONAL | — |
| NCMNFAJUSTE | VARCHAR2(8) | NCM para item de NF de ajuste | OPERACIONAL | — |
| NFATUALWMS | VARCHAR2(1) | Atualização Nota Fiscal no WMAS Store. | OPERACIONAL | — |
| NFDEVENTFUTURA | VARCHAR2(1) | Devolução NF entrega Futura | OPERACIONAL | — |
| NFFORNEC | NUMBER(10,0) | NF do fornecedor | OPERACIONAL | — |
| NOMEARQUIVODOTZ | VARCHAR2(100) | Campo para armazenar o nome do arquivo dotz no qual foi gerado | OPERACIONAL | — |
| NOMEARQUIVODOTZESTORNO | VARCHAR2(100) | Campo para armazenar o nome do arquivo dotz no qual foi gerado para estorno | OPERACIONAL | — |
| NOMESEGURADORA | VARCHAR2(30) | Nome da Seguradora | OPERACIONAL | — |
| NORMAREGESPECIAL | VARCHAR2(250) | Norma Especifica (Regime Especial) | OPERACIONAL | — |
| NOTADUPLIQUESVC | VARCHAR2(1) | Validar as notas quando elas forem enviadas em ambiente de SVC. Quando nota for duplicada o campo deverá ser preenchido | OPERACIONAL | — |
| NSU | NUMBER(15,0) | NSU (número sequencial único) que deve ser gerado e impresso em todas as notas fiscais (entrada e saída). | OPERACIONAL | — |
| NSUSOCIOTORCEDOR | VARCHAR2(15) | Número de Transação Sitef | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Número do caixa fiscal | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Numero do carregamento | OPERACIONAL | — |
| NUMCARANTERIOR | NUMBER(8,0) | Indica o numero do carregamento anterior. | OPERACIONAL | — |
| NUMCARGAEDI | NUMBER(8,0) | Número Carga EDI | OPERACIONAL | — |
| NUMCHAVEEXP | VARCHAR2(44) | Número da Chave de Acesso da Nfe recebida para exportação | OPERACIONAL | — |
| NUMCIRURGIA | NUMBER(10,0) | Núm. Cirurgia | OPERACIONAL | — |
| NUMCOLETA | VARCHAR2(20) | Indica o número da coleta transportadora.\|Campo do tipo caracter, de tamanho 10. | OPERACIONAL | — |
| NUMCOMPROVANTE | NUMBER(20,0) | Número do comprovante do pagamento do pedagio. | OPERACIONAL | — |
| NUMCONTRATO | NUMBER(8,0) | Indica o número do contrato. | OPERACIONAL | — |
| NUMCONTRATOCARRETEIRO | VARCHAR2(20) | Número do Contrato Carreteiro | OPERACIONAL | — |
| NUMCUPOM | NUMBER(10,0) | Número do cupom. | OPERACIONAL | — |
| NUMDOCARREC | VARCHAR2(255) | Número do documento de arrecadação | OPERACIONAL | — |
| NUMDOCCTEREF | VARCHAR2(20) | Número do documento do cte referenciado | OPERACIONAL | — |
| NUMDRAWBACK | NUMBER(11,0) | Número do ato concessório do Drawback | OPERACIONAL | — |
| NUMECF | NUMBER(10,0) | Número ECF | OPERACIONAL | — |
| NUMEMPENHO | VARCHAR2(40) | Número de empenho do Órgão Púbico. | OPERACIONAL | — |
| NUMENDERECO | VARCHAR2(6) | Número do Logradouro do destinatário | OPERACIONAL | — |
| NUMEROAPOLICE | VARCHAR2(20) | NUMERO DA APOLICE DO SEGURO | OPERACIONAL | — |
| NUMEROAVERBACAO | VARCHAR2(40) | NUMERO DA AVERBAÇÃO DO SEGURO | OPERACIONAL | — |
| NUMEROCOLETA | VARCHAR2(60) | Número do endereço do local de Coleta do CTE | OPERACIONAL | — |
| NUMERODOCSUB | NUMBER(10,0) | Número do documento fiscal | OPERACIONAL | — |
| NUMERORPS | NUMBER(10,0) | Numero RPS | OPERACIONAL | — |
| NUMFECHAMENTOMOVCX | NUMBER(10,0) | Numero do fechamento da movimentacao | OPERACIONAL | — |
| NUMFORMULARIO | NUMBER(10,0) | Número do formulário. | OPERACIONAL | — |
| NUMIDF | VARCHAR2(30) | Número IDF | OPERACIONAL | — |
| NUMITENS | NUMBER(4,0) | Número de itens | OPERACIONAL | — |
| NUMLANCCP | NUMBER(8,0) | Número Lançamento Contas a Pagar. | OPERACIONAL | — |
| NUMLISTA | NUMBER(6,0) | Número da Lista de Presente | OPERACIONAL | — |
| NUMLOTECTE | VARCHAR2(15) | Numero do lote do cte | OPERACIONAL | — |
| NUMLOTENFE | VARCHAR2(15) | Número de Lote da Nota Fiscal Eletrônica. | OPERACIONAL | — |
| NUMNFTRANSF | NUMBER(10,0) | Número Nota Fiscal Transferência | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota | OPERACIONAL | — |
| NUMNOTAMANIF | NUMBER(10,0) | Número da nota de manifesto | OPERACIONAL | — |
| NUMNOTANFSE | NUMBER(18,0) | Numero nota NFSE | OPERACIONAL | — |
| NUMNOTAORIGEM | NUMBER(10,0) | Numero de nota original | OPERACIONAL | — |
| NUMNOTAVINCULADA | NUMBER(10,0) | Número de nota vinculada | OPERACIONAL | — |
| NUMOP | NUMBER(8,0) | Indica o numero da ordem de produção. | OPERACIONAL | — |
| NUMORCA | NUMBER(10,0) | Número de orçamento. | OPERACIONAL | — |
| NUMORCAFILIAL | NUMBER(10,0) | Número Orçamento da Filial. | OPERACIONAL | — |
| NUMOS | NUMBER(8,0) | Campo para armazenar o número da ordem de serviço que gerou a NF. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedid. | OPERACIONAL | — |
| NUMPEDCLI | VARCHAR2(15) | Número do pedido do cliente | OPERACIONAL | — |
| NUMPEDVANXML | VARCHAR2(20) | Num. Pedido VAN para gravar no XML da NF-e. | OPERACIONAL | — |
| NUMPREVENDA | NUMBER(10,0) | Número da prevenda. | OPERACIONAL | — |
| NUMREGEXP | NUMBER(12,0) | Número do Registro de Exportação | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Região de preço usada na nota fiscal. | OPERACIONAL | — |
| NUMREGIAOFRETE | NUMBER(4,0) | Número da região do frete. | OPERACIONAL | — |
| NUMREMESSA | NUMBER(10,0) | Número remessa garantia | OPERACIONAL | — |
| NUMSELONF | NUMBER(10,0) | Número do selo da NF | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número da sequência. | OPERACIONAL | — |
| NUMSEQENTREGA | NUMBER(20,0) | Número de sequencia de entrega | OPERACIONAL | — |
| NUMSEQMONTAGEM | NUMBER(4,0) | Número da sequência de montagem | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Número de série do equipamento. | OPERACIONAL | — |
| NUMSERIESAT | VARCHAR2(13) | Número de serie do SAT | OPERACIONAL | — |
| NUMTAB | NUMBER(4,0) | Número da tabela | OPERACIONAL | — |
| NUMTRANSCTEANUL | NUMBER(10,0) | Para que o Ct-e de substituição(Saída) seja vinculado ao Ct-e que foi excluído fiscalmente | OPERACIONAL | — |
| NUMTRANSCTESUBS | NUMBER(10,0) | Para que Ct-e de substituição(Saída) seja vinculado ao Ct-e de entrada | OPERACIONAL | — |
| NUMTRANSENTDEPENDENTE | NUMBER(10,0) | Transação de nota de entrada dependente | OPERACIONAL | — |
| NUMTRANSENTDEST | NUMBER(10,0) | Gravar o NUMTRANSENT da nota de destino | OPERACIONAL | — |
| NUMTRANSENTNFESTORNADA | NUMBER(10,0) | Número da nota de devolução que gerou o estorno | OPERACIONAL | — |
| NUMTRANSENTORIGCONSIG | NUMBER(10,0) | Número de Transação de Entrada Origem Consignada | OPERACIONAL | — |
| NUMTRANSENTORIGEM | NUMBER(10,0) | Campo que grava o número da transação de entrada associadas a nota fiscal de saída. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSVENDACONHEC | NUMBER(14,2) | Número de transação do conhecimento de frete. | OPERACIONAL | — |
| NUMTRANSVENDADEPENDENTE | NUMBER(10,0) | Transação de nota de saida dependente | OPERACIONAL | — |
| NUMTRANSVENDADESTINO | NUMBER(10,0) | Número de transação da venda de destino. | OPERACIONAL | — |
| NUMTRANSVENDAECF | NUMBER(10,0) | Número de transação de venda ECF. | OPERACIONAL | — |
| NUMTRANSVENDAORIGEM | NUMBER(10,0) | Número de transação de venda de origem. | OPERACIONAL | — |
| NUMTRANSVENDATV13 | NUMBER(10,0) | Número de transação da nota fiscal tipo 13. | OPERACIONAL | — |
| NUMVALEPEDAGIO | VARCHAR2(20) | Número do comprovante de compra do vale pedagio | OPERACIONAL | — |
| NUMVIAS | NUMBER(4,0) | Número de vias. | OPERACIONAL | — |
| NUMVIASGNRE | NUMBER(4,0) | Número de impressões da nota na GNRE | OPERACIONAL | — |
| NUMVIASPU | NUMBER(4,0) | Número de vias PU. | OPERACIONAL | — |
| NUMVOLUME | NUMBER(8,0) | Número de volume | OPERACIONAL | — |
| OBS | VARCHAR2(120) | Observação | OPERACIONAL | — |
| OBSCONHECFRETE | VARCHAR2(400) | Indica a observação do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| OBSEXP | VARCHAR2(200) | Obs. De ocorrência de entrega de nota fiscal. | OPERACIONAL | — |
| OBSNFAJUSTE | VARCHAR2(1000) | Observação complementar para NF de ajuste | OPERACIONAL | — |
| OBSNFCARREG | VARCHAR2(255) | Observações na nota fiscal referente a entrega da carga. | OPERACIONAL | — |
| OBSNFE | CLOB | Observações da NF-e. | OPERACIONAL | — |
| OBSPISCOFINS | VARCHAR2(500) | Observação da tributação de PIS/COFINS | OPERACIONAL | — |
| ORGAOPUB | VARCHAR2(1) | Indica orgão público. | OPERACIONAL | — |
| ORGAOPUBFEDERAL | VARCHAR2(1) | Orgão Pub. Federal | OPERACIONAL | — |
| ORGAOPUBMUNICIPAL | VARCHAR2(1) | Orgão Pub. Municipal | OPERACIONAL | — |
| ORIGEMFRETE | VARCHAR2(1) | Origem do percentual de Frete | OPERACIONAL | — |
| PAGCHEQUEMORADIA | VARCHAR2(1) | Define se o cliente faz pagamento usando cheque moradia | OPERACIONAL | — |
| PERBASEREDOUTRASDESP | NUMBER(8,2) | Contém o percentual de redução para despesas acessórias (se houver). | OPERACIONAL | — |
| PERCCOMPROFISSIONAL | NUMBER(8,4) | Indica o percentual de comissao do profissional cadastrado na rotina 340. | OPERACIONAL | — |
| PERCENTUALSTFRETE | NUMBER(14,2) | Percentual de frete retido. | OPERACIONAL | — |
| PERCFRETE | NUMBER(8,4) | Percurso de frete | OPERACIONAL | — |
| PERCFRETERETIDO | NUMBER(8,4) | Percurso de frete Retido. | OPERACIONAL | — |
| PERCICMFRETE | NUMBER(4,2) | Aliq.ICMS do frete na nota fiscal. | OPERACIONAL | — |
| PERCOFINS | NUMBER(8,4) | Percentual COFINS | OPERACIONAL | — |
| PERCSTFRETERETIDO | NUMBER(8,4) | Percentual de ST do frete retido. | OPERACIONAL | — |
| PERDESCFIN | NUMBER(12,6) | Mesmo campo gravado no pedido, que é replicado durante o faturamento. | OPERACIONAL | — |
| PERDESCFINTOT | NUMBER(18,6) | Percentual total do desconto financeiro na NF | OPERACIONAL | — |
| PERPIS | NUMBER(8,4) | Percentual PIS | OPERACIONAL | — |
| PISRETIDO | VARCHAR2(1) | Identificar se foi retido PIS na nota fiscal de saída | OPERACIONAL | — |
| PLACAVEIC | VARCHAR2(10) | Placa do veículo utilizado para transporte. | OPERACIONAL | — |
| PLANOSUPPLI | NUMBER(2,0) | Plano de quantidade de parcelas suppliercard. | OPERACIONAL | — |
| PONTOSDOTZ | NUMBER(6,0) | Pontuação do dotz na venda | OPERACIONAL | — |
| PRAZO1 | NUMBER(4,0) | Prazo de pagamento em dias da primeira parcela. | OPERACIONAL | — |
| PRAZO10 | NUMBER(4,0) | Prazo de pagamento em dias da décima parcela. | OPERACIONAL | — |
| PRAZO11 | NUMBER(4,0) | Prazo de pagamento em dias da décima primeira parcela. | OPERACIONAL | — |
| PRAZO12 | NUMBER(4,0) | Prazo de pagamento em dias da décima segunda parcela. | OPERACIONAL | — |
| PRAZO2 | NUMBER(4,0) | Prazo de pagamento em dias da segunda parcela. | OPERACIONAL | — |
| PRAZO3 | NUMBER(4,0) | Prazo de pagamento em dias da terceira parcela. | OPERACIONAL | — |
| PRAZO4 | NUMBER(4,0) | Prazo de pagamento em dias da quarta parcela. | OPERACIONAL | — |
| PRAZO5 | NUMBER(4,0) | Prazo de pagamento em dias da quinta parcela. | OPERACIONAL | — |
| PRAZO6 | NUMBER(4,0) | Prazo de pagamento em dias da sexta parcela. | OPERACIONAL | — |
| PRAZO7 | NUMBER(4,0) | Prazo de pagamento em dias da sétima parcela. | OPERACIONAL | — |
| PRAZO8 | NUMBER(4,0) | Prazo de pagamento em dias da oitava parcela. | OPERACIONAL | — |
| PRAZO9 | NUMBER(4,0) | Prazo de pagamento em dias da nona parcela. | OPERACIONAL | — |
| PRAZOADICIONAL | NUMBER(4,0) | Prazo adicional | OPERACIONAL | — |
| PRAZOMEDIO | NUMBER(4,0) | Prazo médio | OPERACIONAL | — |
| PRAZOPONDERADO | VARCHAR2(1) | Prazo ponderado | OPERACIONAL | — |
| PROTOCOLO | VARCHAR2(50) | Número do protocolo | OPERACIONAL | — |
| PROTOCOLOCANCELAMENTO | VARCHAR2(20) | Indica o número do protocolo de cancelamento. | OPERACIONAL | — |
| PROTOCOLOCANCELAMENTOCTE | VARCHAR2(20) | Protocolo de cancelamento do CTE. | OPERACIONAL | — |
| PROTOCOLOCTE | VARCHAR2(20) | Protocolo do cte | OPERACIONAL | — |
| PROTOCOLONFE | VARCHAR2(20) | Indica o protocolo de autorizaçãoda NF-e. | OPERACIONAL | — |
| PROTOCOLONFEAUTO | VARCHAR2(20) | Indica o protocolo de autorizaçãoda NF-e. | OPERACIONAL | — |
| PROTOCOLONFECAN | VARCHAR2(20) | Indica o protocolo de cancelamento da NF-e. | OPERACIONAL | — |
| PROTOCOLONFEEPEC | VARCHAR2(20) | Protocolo de autorização EPEC | OPERACIONAL | — |
| PROTOCOLONFSE | VARCHAR2(16) | Protocolo NFSE | OPERACIONAL | — |
| QRCODENFCE | VARCHAR2(500) | link para geração do qrcode da nfce | OPERACIONAL | — |
| QRCODESAT | VARCHAR2(4000) | Código Consulta venda | OPERACIONAL | — |
| QTDEREPROCCTE | NUMBER(6,0) | Quantidade de reprocessamento CT-e | OPERACIONAL | — |
| QTDEREPROCNFE | NUMBER(6,0) | Quantidade de máxima de tentativas de aprovação da nota. | OPERACIONAL | — |
| RAZAOSOCIALCOLETA | VARCHAR2(60) | Razão Social do local de Coleta do CTE | OPERACIONAL | — |
| RAZAOSOCIALCTEREF | VARCHAR2(60) | Razão social do cte referenciado | OPERACIONAL | — |
| RECARGA | VARCHAR2(1) | Indica pedido de recarga. | OPERACIONAL | — |
| RECIBOCTE | VARCHAR2(20) | Recibo cte | OPERACIONAL | — |
| RECIBODPEC | VARCHAR2(20) | Indica o recibo de envio de lote dpec. | OPERACIONAL | — |
| RECIBONFE | VARCHAR2(20) | Indica o recibo de envio de lote. | OPERACIONAL | — |
| RESERVARITENSTV7 | VARCHAR2(1) | Reservar itens TV7 | OPERACIONAL | — |
| RESPSEGURO | NUMBER(1,0) | Responsável pelo Seguro | OPERACIONAL | — |
| ROTINACAD | VARCHAR2(48) | Gravar a rotina que inseriu o registro na PCNFSAID | OPERACIONAL | — |
| ROTINACADCTE | VARCHAR2(48) | Rotina que efetuou a geração do CTE | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | Rotina que efetuou o lançamento | OPERACIONAL | — |
| SELO | VARCHAR2(20) | Selo da sefaz | OPERACIONAL | — |
| SERIE | VARCHAR2(5) | Série | OPERACIONAL | — |
| SERIEDOCCTEREF | VARCHAR2(3) | Série do documento do cte referenciado | OPERACIONAL | — |
| SERIEDOCSUB | VARCHAR2(3) | Serie do documento fiscal | OPERACIONAL | — |
| SERIEECF | VARCHAR2(2) | Série do ECF | OPERACIONAL | — |
| SERIEORIGINAL | VARCHAR2(3) | Série original da nota fiscal eletrônica | OPERACIONAL | — |
| SERIERPS | VARCHAR2(3) | Serie RPS | OPERACIONAL | — |
| SIMPLESNACIONAL | VARCHAR2(1) | Informar se o cliente é optante do simples | OPERACIONAL | — |
| SITDOC | VARCHAR2(2) | Situação Documento | OPERACIONAL | — |
| SITUACAOCTE | NUMBER(10,0) | Situaçao do cte | OPERACIONAL | — |
| SITUACAONFE | NUMBER(10,0) | Situação NFE | OPERACIONAL | — |
| SITUACAONFEEPEC | NUMBER(3,0) | Situação NFE EPEC | OPERACIONAL | — |
| SITUACAONFEORIG | NUMBER(10,0) | Situação NFe Original. | OPERACIONAL | — |
| SITUACAONFSE | NUMBER(10,0) | Situacao NFSE | OPERACIONAL | — |
| SITUACAOSAT | VARCHAR2(2) | Situação da Venda | OPERACIONAL | — |
| STRIBUT | NUMBER(14,2) | Situação Tributária | OPERACIONAL | — |
| SUBSERIE | VARCHAR2(2) | Indica a subserie da nota fiscal. | OPERACIONAL | — |
| SUBSERIEDOCCTEREF | VARCHAR2(2) | Sub-série do documento do cte referenciado | OPERACIONAL | — |
| SUBSERIEDOCSUB | VARCHAR2(3) | Subserie do documento fiscal | OPERACIONAL | — |
| SULFRAMA | VARCHAR2(15) | Incrição Suframa do cliente. | OPERACIONAL | — |
| TAXAENTREGA | NUMBER(14,2) | Valor cobrado para realizar a entrega da compra. | OPERACIONAL | — |
| TELEFONE | VARCHAR2(20) | Telefone do destinatário | OPERACIONAL | — |
| TENTATIVAENVIOCTE | NUMBER(10,0) | Nro de Tentativas de Envio do CTE. | OPERACIONAL | — |
| TENTATIVAENVIONFE | NUMBER(4,0) | Indica a quantidade de tentativas de envio da nota fiscal a SEFAZ. | OPERACIONAL | — |
| TIPOALIQOUTRASDESP | VARCHAR2(1) | Tipo de tributação do frete e despesas acessórias. | OPERACIONAL | — |
| TIPODEVOL | VARCHAR2(2) | Tipo de Devolução | OPERACIONAL | — |
| TIPODOCARRECGNRE | VARCHAR2(1) | Tipo de documento - GNRE ou Documento Arrecadação | OPERACIONAL | — |
| TIPODOCCTEREF | VARCHAR2(2) | Tipo do documento do cte referenciado | OPERACIONAL | — |
| TIPODOCUMENTOSUB | VARCHAR2(3) | Flag para identificação do tipo do documento (NF/ NFE/ CT/ CTE) | OPERACIONAL | — |
| TIPOEMISSAO | VARCHAR2(1) | Tipo de emissão da NFE (Normal, Contingência, SCAN). \|Campo do tipo caracter, de tamanho 1, com valor default '1' | OPERACIONAL | — |
| TIPOEMISSAOCTE | VARCHAR2(2) | Tipo Emissão Ct-e | OPERACIONAL | — |
| TIPOEMPRESA | VARCHAR2(4) | Tipo da empresa do cliente. | OPERACIONAL | — |
| TIPOFJ | VARCHAR2(1) | Tipo pessoa (em casos de dev. de clientes). | OPERACIONAL | — |
| TIPOFRETE | VARCHAR2(1) | Tipo de frete | OPERACIONAL | — |
| TIPOINSCPRESTSERV | NUMBER(1,0) | Tipo da Inscrição do Prestador de Serviço | OPERACIONAL | — |
| TIPOMOVGARANTIA | NUMBER(3,0) | Define qual tipo de movimentação de garantia a nota representa. | OPERACIONAL | — |
| TIPOPRESENCAADQUIRINTE | VARCHAR2(1) | Tipo presença do adquirinte | OPERACIONAL | — |
| TIPOREMESSA | VARCHAR2(1) | Indica o tipo de simples remessa M-Manutenção B-Baixa de Item | OPERACIONAL | — |
| TIPOSERVICOCTE | VARCHAR2(1) | Código do tipo de serviço do CT-e | OPERACIONAL | — |
| TIPOSUBCONTRATACAOCTE | VARCHAR2(1) | Tipo do CT-e | OPERACIONAL | — |
| TIPOTRANSFENTREDEPOSITO | VARCHAR2(1) | Tipo de transferência entre depósitos (E = Envio; R = Retorno) | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(2) | Tipo de Venda | OPERACIONAL | — |
| TOMADORCTE | NUMBER(1,0) | Define o tomador do Cte (0-Remetente/1-Expedidor/2-Recebedor/3-Destinatário) | OPERACIONAL | — |
| TOTDIFALIQUOTAS | NUMBER(14,2) | Total do diferencial de alíquotas. | OPERACIONAL | — |
| TOTPESO | NUMBER(18,6) | Total de peso | OPERACIONAL | — |
| TOTPESOAGRUPADO | NUMBER(18,6) | Peso total agrupado. | OPERACIONAL | — |
| TOTPESOBRUTO | NUMBER(18,6) | Total do peso bruto das mercadorias. | OPERACIONAL | — |
| TOTPESOLIQ | NUMBER(18,6) | Peso liquido dos produtos. | OPERACIONAL | — |
| TOTPESOLIQAGRUPADO | NUMBER(18,6) | Peso total liquido agrupado. | OPERACIONAL | — |
| TOTVLBONIFIC | NUMBER(18,6) | Total do valor de bonificação | OPERACIONAL | — |
| TOTVLDESCCOM | NUMBER(18,6) | Total Valor Desconto | OPERACIONAL | — |
| TOTVLDESCFIN | NUMBER(18,6) | Total do valor de desconto financeiro. | OPERACIONAL | — |
| TOTVLDESCFLEX | NUMBER(18,6) | Total do valor de desconto flexível | OPERACIONAL | — |
| TOTVLREDCOMISS | NUMBER(18,6) | Total do valor de redução de comissão. | OPERACIONAL | — |
| TOTVLREDCOMISSSUP | NUMBER(18,6) | Total do valor de redução de comissão de supervisor. | OPERACIONAL | — |
| TOTVOLUME | NUMBER(18,6) | Total de volume. | OPERACIONAL | — |
| TOTVOLUMEAGRUPADO | NUMBER(18,6) | Volume total agrupado. | OPERACIONAL | — |
| TRANSFDEP | VARCHAR2(1) | Define se a NF é uma nota de transferência para o depósito fechado | OPERACIONAL | — |
| TRANSPAUTONOMO | VARCHAR2(1) | Indica se o transporte foi realizar por um transportador autônomo | OPERACIONAL | — |
| TRANSPORTADORA | VARCHAR2(60) | Indica a transportadora. | OPERACIONAL | — |
| UF | VARCHAR2(2) | UF cliente. | OPERACIONAL | — |
| UFBENEFICIARIA | VARCHAR2(2) | Unidade Federação beneficiária | OPERACIONAL | — |
| UFCODIGO | VARCHAR2(2) | Código da UF. | OPERACIONAL | — |
| UFCTEREF | VARCHAR2(2) | Sigla da UF do Emissor do documento anterior | OPERACIONAL | — |
| UFDESEMBARACO | VARCHAR2(2) | Indica a UF desembaraço. | OPERACIONAL | — |
| UFFILIAL | VARCHAR2(2) | UF da filial. | OPERACIONAL | — |
| UFFRETE | VARCHAR2(2) | UF do transportador. | OPERACIONAL | — |
| UFPLACAVEI | VARCHAR2(2) | Uf da Placa do Veiculo | OPERACIONAL | — |
| UFPLACAVEIC | VARCHAR2(2) | Gravar a UF da Placa do Veiculo | OPERACIONAL | — |
| UIDREGISTRO | NUMBER(10,0) | Id único do registro de assinatura | OPERACIONAL | — |
| UNIDADENFAJUSTE | VARCHAR2(6) | Unidade de medida para NF de ajuste | OPERACIONAL | — |
| USAINTEGRACAOWMS | VARCHAR2(1) | Usa integração WMS | OPERACIONAL | — |
| USAMULTUNIDITEM | VARCHAR2(1) | Usa multimplas unidades (Master ou Venda) por item na entrada mercadoria | OPERACIONAL | — |
| UTILIZAEXPDIVERSOS | VARCHAR2(1) | Valor do parâmetro na hora que foi gravada a NF | OPERACIONAL | — |
| UTILIZAIPICALCICMS | VARCHAR2(1) | Utiliza IPI no calculo de ICMS | OPERACIONAL | — |
| VALORDOCSUB | NUMBER(13,2) | Valor do documento fiscal | OPERACIONAL | — |
| VALORPEDAGIO | NUMBER(13,2) | Valor do Vale Pedágio | OPERACIONAL | — |
| VALORST | NUMBER(12,2) | Valor de ST da nota fiscal | OPERACIONAL | — |
| VENDAASSISTIDA | VARCHAR2(1) | Indica se a NF é de venda assistida. | OPERACIONAL | — |
| VENDAEXPORTACAO | VARCHAR2(1) | Venda de exportação | OPERACIONAL | — |
| VENDANFSERIED | VARCHAR2(1) | Venda NF Serie D | OPERACIONAL | — |
| VENDATRIANGULAR | VARCHAR2(1) | Venda Triangular. | OPERACIONAL | — |
| VERSAOROTINA | VARCHAR2(20) | Versão da rotina gerarou os dados | OPERACIONAL | — |
| VLBASE | NUMBER(12,2) | Valor da base | OPERACIONAL | — |
| VLBASEIPI | NUMBER(14,2) | Valor da base de IPI | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(12,2) | Valor Base PIS/COFINS | OPERACIONAL | — |
| VLBASERETENCAO | NUMBER(18,6) | Valor de base para rentenção do servico | OPERACIONAL | — |
| VLBASESTFRETE | NUMBER(14,2) | Base de cálculo ST frete | OPERACIONAL | — |
| VLBOLETO | NUMBER(14,2) | Valor total de boleto na NF | OPERACIONAL | — |
| VLBONIFIC | NUMBER(16,3) | Valor da bonificação. | OPERACIONAL | — |
| VLBONIFICACERTO | NUMBER(14,2) | Valor da bonificação acerto | OPERACIONAL | — |
| VLCOFINS | NUMBER(18,6) | Indica o valor total de crédito de COFINS na NF. | OPERACIONAL | — |
| VLCSLL | NUMBER(18,6) | Valor do CSLL RETIDO NA NF | OPERACIONAL | — |
| VLCUSTOCONT | NUMBER(14,2) | Valor do custo contábil. | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(14,2) | Valor do custo financeiro. | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(14,2) | Valor do custo real. | OPERACIONAL | — |
| VLCUSTOREP | NUMBER(14,2) | Valor Custo Reposição | OPERACIONAL | — |
| VLDESCABATIMENTO | NUMBER(18,6) | Gravar o valor do desconto do abatimento. | OPERACIONAL | — |
| VLDESCFIN | NUMBER(18,6) | Valor do desconto financeiro | OPERACIONAL | — |
| VLDESCICMS | NUMBER(14,2) | Valor de desconto do ICMS de isenção. | OPERACIONAL | — |
| VLDESCONTO | NUMBER(12,2) | Valor total do desconto. | OPERACIONAL | — |
| VLDESCPROM | NUMBER(12,2) | Valor de desconto promocional. | OPERACIONAL | — |
| VLDESCSOCIOTORCEDOR | NUMBER(18,2) | Desconto Sócio Torcedor | OPERACIONAL | — |
| VLDESPACHO | NUMBER(18,6) | Indica o valor de despesa de despacho. (Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLDESPDENTRONF | NUMBER(14,2) | Indica o Valor outras despesas na NF. | OPERACIONAL | — |
| VLDESPPEDAGIO | NUMBER(12,2) | Valor de Outras despesas de pedágio | OPERACIONAL | — |
| VLDEVOLUCAO | NUMBER(14,2) | Valor de devolução. | OPERACIONAL | — |
| VLDOCARRECADACAO | NUMBER(20,6) | Valor do documento de arrecadação | OPERACIONAL | — |
| VLFRETE | NUMBER(14,2) | Valor do frete. | OPERACIONAL | — |
| VLFRETENF | NUMBER(12,2) | Valor de frente nf. | OPERACIONAL | — |
| VLFRETEOUTRASDESP | NUMBER(14,2) | Valor fixo da Taxa de Frete que será impresso na NF. | OPERACIONAL | — |
| VLFRETERETIDO | NUMBER(14,2) | Valor de frete retido. | OPERACIONAL | — |
| VLGRIS | NUMBER(12,2) | Valor do GRIS no conhecimento | OPERACIONAL | — |
| VLICMS | NUMBER(12,2) | Valor do ICMS | OPERACIONAL | — |
| VLICMSANTECIPADO | NUMBER(12,2) | Valor do ICMS antecipado. | OPERACIONAL | — |
| VLICMSSTFRETE | NUMBER(14,2) | Valor do ICMS/ST Frete | OPERACIONAL | — |
| VLINSS | NUMBER(18,6) | Indica o valor do INSS. | OPERACIONAL | — |
| VLIPI | NUMBER(12,2) | Valor do IPI. | OPERACIONAL | — |
| VLIPIOUTRAS | NUMBER(18,6) | Esse atributo serve para armazenar o valor do ipi para devolução simbolica. | OPERACIONAL | — |
| VLIR | NUMBER(18,6) | Indica o valor de despesa de LTR. (Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLISENTAS | NUMBER(12,2) | Valor Isentas | OPERACIONAL | — |
| VLISS | NUMBER(18,6) | Valor ISS | OPERACIONAL | — |
| VLLTR | NUMBER(18,6) | Valor LTR | OPERACIONAL | — |
| VLOPERACAOFRETE | NUMBER(14,2) | Valor da Operação do Frete | OPERACIONAL | — |
| VLOUTRAS | NUMBER(12,2) | Valor de outra tributações. | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(14,2) | Valor de outras despesas. | OPERACIONAL | — |
| VLPAUTAFRETE | NUMBER(12,2) | Vl.Pauta do frete na nota. | OPERACIONAL | — |
| VLPEDAGIO | NUMBER(18,6) | Indica o valor de despesa do pedágio.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Valor do PIS a ser lançado na Geração de Nota Fiscal de Prestação de Serviço (rotina 1446). | OPERACIONAL | — |
| VLRAVERBACAO | NUMBER(13,2) | Valor da Averbação. | OPERACIONAL | — |
| VLRECEBIDOBOLETO | NUMBER(10,2) | Valor recebido de boleto. | OPERACIONAL | — |
| VLRECEBIDOCARTAO | NUMBER(12,2) | Valor recebido de cartão | OPERACIONAL | — |
| VLRECEBIDOCH | NUMBER(10,2) | Valor recebido de cheque. | OPERACIONAL | — |
| VLRECEBIDODIN | NUMBER(10,2) | Valor recebido de dinheiro. | OPERACIONAL | — |
| VLSECCAT | NUMBER(18,6) | Indica o valor de despesa com escolta.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,2) | Indica o valor de despesa de seguro da carga.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLSTFRETERETIDO | NUMBER(14,2) | Valor ST de frete retido. | OPERACIONAL | — |
| VLSUBTOTAL | NUMBER(18,2) | Valor do subtotal. | OPERACIONAL | — |
| VLTABELA | NUMBER(12,2) | Valor do subtotal dos itens | OPERACIONAL | — |
| VLTAS | NUMBER(12,2) | Valor do TAS no conheciemento | OPERACIONAL | — |
| VLTOTAL | NUMBER(12,2) | Valor total. | OPERACIONAL | — |
| VLTOTALFCPICMS | NUMBER(18,6) | Valor Total do Fundo de Combate a Pobreza ICMS | OPERACIONAL | — |
| VLTOTALFCPST | NUMBER(18,6) | Valor Total do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLTOTALNF | NUMBER(12,2) | Valor total da NF. | OPERACIONAL | — |
| VLTOTALNFCOMPOEMCTE | NUMBER(22,6) | Valor total das notas fiscais que compõem o conhecimento de frete | OPERACIONAL | — |
| VLTOTALSEMDESCICMS | NUMBER(12,2) | Valor total da NF sem desconto de Isenção de ICMS. | OPERACIONAL | — |
| VLTOTBRUTOPRODAJUSTE | NUMBER(18,2) | Valor total bruto para NF de ajuste | OPERACIONAL | — |
| VLTOTGER | NUMBER(12,2) | Valor total. | OPERACIONAL | — |
| VLTRANSPAUTONOMO | NUMBER(18,6) | indica o valor à pagar ao transportador autônomo | OPERACIONAL | — |
| VLTRIBUTOS | NUMBER(14,2) | Guarda o Valor do Conhec. Frete X Perc. | OPERACIONAL | — |
| VLTROCO | NUMBER(10,2) | Valor do troco. | OPERACIONAL | — |
| VLVERBACMVCLI | NUMBER(18,6) | Indica o valor total da verba CMV registrado no pedido. | OPERACIONAL | — |
| WMSCODFUNCIGNORA | NUMBER(8,0) | Funcionário que ignorou WMS | OPERACIONAL | — |
| WMSIGNORADO | VARCHAR2(1) | WMS Ignorado | OPERACIONAL | — |
| DATACONSOLIDACAOPREFAT | DATE | Data Consolidação Pré Faturamento | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Código da Promoção Medicamento | OPERACIONAL | — |
| CODPLPAGETICO | NUMBER(4,0) | Código Plano Pagamento Etico | OPERACIONAL | — |
| CODPLPAGGENERICO | NUMBER(4,0) | Código Plano Pagamento Genérico | OPERACIONAL | — |
| VLPUNITMED | NUMBER(12,2) | Valor Total a Preço Unitário Medicamento | OPERACIONAL | — |
| CODMUNINICTE | NUMBER(7,0) | Código do município de origem da prestação do serviço(Cte) | OPERACIONAL | — |
| CODMUNFIMCTE | NUMBER(7,0) | Código do município de destino da prestação do serviço(Cte) | OPERACIONAL | — |
| VLSERVICOFRETEAUTON | NUMBER(10,2) | Valor do serviço de frete autônomo | OPERACIONAL | — |
| VLBASEFRETEAUTON | NUMBER(10,2) | Valor da base de cálculo do frete autônomo | OPERACIONAL | — |
| ALIQICMFRETEAUTON | NUMBER(10,2) | Aliquota de ICMS do frete autônomo | OPERACIONAL | — |
| VLICMFRETEAUTON | NUMBER(10,2) | Valor de ICMS do frete autônomo | OPERACIONAL | — |
| CODFISCALFRETEAUTON | NUMBER(8,0) | Código fiscal utilizado no processo de frete autônomo | OPERACIONAL | — |
| CODMUNICIPFATGERADOR | NUMBER(10,0) | Código IBGE municipio fato gerador no processo de frete autônomo | OPERACIONAL | — |
| TIPOCONTACORRENTE | VARCHAR2(1) | Indica o tipo de conta corrente utilizada na venda. | OPERACIONAL | — |
| SOMAREPASSEOUTRASDESPNF | VARCHAR2(1) | Se somou vlrepasse nas outras despesas | OPERACIONAL | — |
| OBSNFEFISCO | CLOB | Informações Adicionais de Interesse do Fisco | OPERACIONAL | — |
| CODCOORDENADOR | NUMBER(10,0) | Código do Coordenador de Venda | OPERACIONAL | — |
| CODGERENTEREGIONAL | NUMBER(4,0) | Gerente Regional | OPERACIONAL | — |
| CODGERENTENACIONAL | NUMBER(4,0) | Gerente Nacional | OPERACIONAL | — |
| CODDIRETOR | NUMBER(4,0) | Diretor de Venda | OPERACIONAL | — |
| APROVEITASTDEVFORNEC | VARCHAR2(1) | Aproveita ST NF na devolução a fornecedor | OPERACIONAL | — |
| VERSAOLAYOUTNFE | VARCHAR2(5) | Versão do layout do arquivo na Sefaz | OPERACIONAL | — |
| USASRVTERCEIROS | VARCHAR2(1) | Identifica se durante o faturamento o valor do parametro 4182 | OPERACIONAL | — |
| ENVIADASEMRESPOSTA | VARCHAR2(1) | Define se a nota foi enviada a Sefaz mas não houve resposta, utilizado para reprocessamento. | OPERACIONAL | — |
| QRCODE | VARCHAR2(1000) | QRCODE PARA NF-e/CT-e | OPERACIONAL | — |
| PEDIDOAVARIA | VARCHAR2(1) | Identificador de Pedido de Avaria | OPERACIONAL | — |
| NUMTRANSENTCROSSDOCK | NUMBER(10,0) | Número Trans. Entrada Pedido Crossdocking | OPERACIONAL | — |
| NUMTRANSENTORIGTV10 | NUMBER(10,0) | Número da Transação de Entrada de Origem da Transferencia | OPERACIONAL | — |
| QTPALETE | NUMBER(10,0) | Campo utilizado para gravar quantidade de Palete do pedido | OPERACIONAL | — |
| TOTPESOPALETE | NUMBER(12,6) | Campo utilizado para gravar o peso do Palete do pedido | OPERACIONAL | — |
| CODIGONUMERICOCHAVE | VARCHAR2(8) | Código númerico que compoem a chave | OPERACIONAL | — |
| TIPOIMPRESSAO | VARCHAR2(1) | Tipo de impressão (retrato ou paisagem) | OPERACIONAL | — |
| CNPJINTERMEDIADOR | VARCHAR2(20) | CNPJ do Intermediador da Transação | OPERACIONAL | — |
| DESCINTERMEDIADOR | VARCHAR2(60) | Nome do usuário ou identificação do perfil do vendedor no site do intermediador | OPERACIONAL | — |
| CALCDESONERACAOFATMEDICAM | VARCHAR2(1) | Calcular a Desoneração no Faturamento Farma/Hospitalar | OPERACIONAL | — |
| NUMTRANSPAGDIGITAL | VARCHAR2(50) | Número identificador da transação | OPERACIONAL | — |
| CODPROFISSIONAL | NUMBER(6,0) | Código do profissional | OPERACIONAL | — |
| VOLTARESTOQUEFILIALVIRTUAL | VARCHAR2(1) | Indica se irá voltar o estoque para a filial de venda | OPERACIONAL | — |
| VOLTARESTOQUEFILIALRETIRA | VARCHAR2(1) | Indica se o estoque irá retornar filial retira | OPERACIONAL | — |
| REJEITADOSEFAZ | VARCHAR2(1) | Indica se o rejeição da NFe é Local ou da SEFAZ | OPERACIONAL | — |
| INDVAREJO | NUMBER(1,0) | Indicação de nota do varejo | OPERACIONAL | — |
| TIPONOTACREDDEB | VARCHAR2(2) | Destaque para tipo de Nota Débito e Crédito | OPERACIONAL | — |
| IMPORTADOXML | VARCHAR2(1) | Identificador de importação por xml | OPERACIONAL | — |
| VBCIBSCBS | NUMBER(15,2) | Valor total da BC do IBS e da CBS | OPERACIONAL | — |
| VLTOTALIBS | NUMBER(15,2) | Valor total de IBS | OPERACIONAL | — |
| TPENTEGOV | VARCHAR2(1) | Tipo de ente governamental | OPERACIONAL | — |
| PREDUTOR | NUMBER(7,4) | Percentual de redução de alíquota em compra governamental | OPERACIONAL | — |
| VLIBSUF | NUMBER(15,2) | Valor total do IBS da UF | OPERACIONAL | — |
| VLIBSMUN | NUMBER(15,2) | Valor total do IBS do Município | OPERACIONAL | — |
| VLCBS | NUMBER(15,2) | Valor total da CBS | OPERACIONAL | — |
| VLTOTALIS | NUMBER(18,6) | Total do imposto seletivo | OPERACIONAL | — |
| TPOPERGOV | NUMBER(1,0) | Tipo de operação com o ente governamental | OPERACIONAL | — |
| MATERIALDECONSTRUCAO | VARCHAR2(1) | Indica que a nota é de home center | OPERACIONAL | — |
| NFCREDITO | VARCHAR2(1) | Nota de Crédito | OPERACIONAL | — |
| TIPONFCREDITO | VARCHAR2(2) | Tipo NF Crédito | OPERACIONAL | — |
| INDICADORDESCONTO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| INDICADORACRESCIMO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ESTORNODECREDITO | VARCHAR2(1) | Estorna Créditos IBS/CBS | OPERACIONAL | — |
| CODOBSVENDA | NUMBER(6,0) | Codigo da observacao da venda - PCOBSVENDA | OPERACIONAL | — |
| NUMNOTASERVICO | VARCHAR2(60) | Nº Nota Fiscal de Serviço | OPERACIONAL | — |
| CHAVENFSE | VARCHAR2(60) | Chave Nota Fiscal de Serviço | OPERACIONAL | — |
| ISUFEMIT | VARCHAR2(15) | Inscrição SUFRAMA do Emitente | OPERACIONAL | — |
| NUMTRANSVENDANFDEBITO | NUMBER(10,0) | Transação de venda da nota de débito | OPERACIONAL | — |
| OPERCOMPGOV | VARCHAR2(1) | Operação compra governamental | OPERACIONAL | — |
| VERSAODOCFISCAL | VARCHAR2(30) | Versão do DocFiscal | OPERACIONAL | — |
| DTINICIOPROCNFE | DATE | Data e hora de início do processamento da NF-e. | OPERACIONAL | — |
| DTFIMPROCNFE | DATE | Data e hora de fim do processamento da NF-e. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
