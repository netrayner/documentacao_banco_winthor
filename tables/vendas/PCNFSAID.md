# 📊 Tabela: PCNFSAID

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ESPECIE | VARCHAR2(2) | Espécie do documento fiscal | OPERACIONAL | — |
| SERIE | VARCHAR2(5) | Série da nota fiscal | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota fiscal | OPERACIONAL | — |
| DTSAIDA | DATE | Data de saída | OPERACIONAL | — |
| VLTOTAL | NUMBER(12,2) | Valor total. | OPERACIONAL | — |
| CODCONT | VARCHAR2(8) | Código da conta contábil/gerencial | OPERACIONAL | [PCCONTA](../financeiro/PCCONTA.md) (lógica) |
| CODFISCAL | NUMBER(8,0) | Código fiscal (CFOP) | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | [PCCLIENT](../core/PCCLIENT.md) (lógica) |
| CAIXA | NUMBER(8,0) | Caixa | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do RCA (vendedor) | OPERACIONAL | [PCUSUARI](../core/PCUSUARI.md) (lógica) |
| DTENTREGA | DATE | Data de entrega | OPERACIONAL | — |
| COMISSAO | NUMBER(12,2) | Indica a comissão do RCA | OPERACIONAL | — |
| VLTOTGER | NUMBER(12,2) | Valor total. | OPERACIONAL | — |
| VLTABELA | NUMBER(12,2) | Valor de preço de tabela | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| VLDESCONTO | NUMBER(12,2) | Valor total do desconto. | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(2) | Tipo de venda | OPERACIONAL | — |
| OBS | VARCHAR2(120) | Observação | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(14,2) | Valor do custo real | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(14,2) | Valor do custo financeiro | OPERACIONAL | — |
| VLFRETE | NUMBER(14,2) | Valor do frete | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(14,2) | Acréscimos no item | OPERACIONAL | — |
| TOTPESO | NUMBER(18,6) | Total de peso | OPERACIONAL | — |
| TOTVOLUME | NUMBER(18,6) | Descricao coluna TOTVOLUME | OPERACIONAL | — |
| CODPRACA | NUMBER(6,0) | Código da praça | OPERACIONAL | [PCPRACA](../core/PCPRACA.md) (lógica) |
| NUMITENS | NUMBER(4,0) | Número de itens | OPERACIONAL | — |
| CODEMITENTE | NUMBER(8,0) | Código do emitente | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| DTCANCEL | DATE | Data de cancelamento | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do carregamento | OPERACIONAL | [PCCARREG](PCCARREG.md) (lógica) |
| CODCOB | VARCHAR2(4) | Código da cobrança | OPERACIONAL | [PCCOB](../core/PCCOB.md) (lógica) |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | [PCPEDC](PCPEDC.md) (lógica) |
| STRIBUT | NUMBER(14,2) | Situação Tributária | OPERACIONAL | — |
| ICMSRETIDO | NUMBER(14,2) | ICMS retido | OPERACIONAL | — |
| BCST | NUMBER(14,2) | Base de Cálculo ST. | OPERACIONAL | — |
| CODDEVOL | NUMBER(4,0) | Código | OPERACIONAL | — |
| NFFORNEC | NUMBER(10,0) | NF do fornecedor | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | OPERACIONAL | [PCFORNEC](../core/PCFORNEC.md) (lógica) |
| CODDOC | VARCHAR2(4) | Código do Documento. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda | CHAVE PRIMÁRIA (PK) | — |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagamento | OPERACIONAL | [PCPLPAG](../core/PCPLPAG.md) (lógica) |
| CODFUNCCANCEL | NUMBER(8,0) | Usuário cancelamento | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| NUMTAB | NUMBER(4,0) | Número da tabela | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número sequencial | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Código do supervisor | OPERACIONAL | [PCSUPERV](../core/PCSUPERV.md) (lógica) |
| CONDVENDA | NUMBER(5,0) | Indica a condição da venda. | OPERACIONAL | — |
| VLDEVOLUCAO | NUMBER(14,2) | Valor das devoluções | OPERACIONAL | — |
| VLBASEIPI | NUMBER(14,2) | Valor base de IPI | OPERACIONAL | — |
| VLIPI | NUMBER(12,2) | Valor do IPI | OPERACIONAL | — |
| VLICMSANTECIPADO | NUMBER(12,2) | Valor do ICMS Antecipado | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do departamento | OPERACIONAL | — |
| VLTOTALNF | NUMBER(12,2) | Valor da nota. | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Filial Virtual | OPERACIONAL | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| UF | VARCHAR2(2) | UF cliente. | OPERACIONAL | — |
| VLBASE | NUMBER(12,2) | Valor da base | OPERACIONAL | — |
| VLICMS | NUMBER(12,2) | Valor do ICMS | OPERACIONAL | — |
| VLISENTAS | NUMBER(12,2) | Valor Isentas | OPERACIONAL | — |
| VLOUTRAS | NUMBER(12,2) | Outros valores. | OPERACIONAL | — |
| NUMIDF | VARCHAR2(30) | Número IDF | OPERACIONAL | — |
| NUMFORMULARIO | NUMBER(10,0) | Número do formulário. | OPERACIONAL | — |
| VLCUSTOREP | NUMBER(14,2) | Valor do custo de reposição | OPERACIONAL | — |
| VLCUSTOCONT | NUMBER(14,2) | Valor do custo contábil | OPERACIONAL | — |
| DTDEVOL | DATE | Data de devolução da nota do título (data) | OPERACIONAL | — |
| NUMSELONF | NUMBER(10,0) | Número do selo da NF | OPERACIONAL | — |
| NUMSEQMONTAGEM | NUMBER(4,0) | Sequência de montagem da carga | OPERACIONAL | — |
| NUMVOLUME | NUMBER(8,0) | Numeração do container | OPERACIONAL | — |
| NUMCUPOM | NUMBER(10,0) | Número do cupom. | OPERACIONAL | — |
| VLRECEBIDODIN | NUMBER(10,2) | Valor recebido de dinheiro. | OPERACIONAL | — |
| VLRECEBIDOCH | NUMBER(10,2) | Valor recebido de cheque. | OPERACIONAL | — |
| VLRECEBIDOBOLETO | NUMBER(10,2) | Valor recebido de boleto. | OPERACIONAL | — |
| VLTROCO | NUMBER(10,2) | Indica o valor do troco para aquela cobrança. | OPERACIONAL | — |
| CODFUNCLIBENT | NUMBER(8,0) | Código Funcionário Cliente Entrada | OPERACIONAL | — |
| DTLIBENT | DATE | Data de liberação da entrega. | OPERACIONAL | — |
| VLDESCPROM | NUMBER(12,2) | Valor de desconto promocional. | OPERACIONAL | — |
| NUMVIAS | NUMBER(4,0) | Indica o numero de vias impressas. | OPERACIONAL | — |
| CODCONTRATO | NUMBER(6,0) | Código do contrato. | OPERACIONAL | — |
| FRETEDESPACHO | VARCHAR2(1) | Frete despacho. | OPERACIONAL | — |
| FRETEREDESPACHO | VARCHAR2(1) | Frete de despacho. | OPERACIONAL | — |
| CODFORNECFRETE | NUMBER(6,0) | Indica o código da transportadora. | OPERACIONAL | — |
| VLRECEBIDOCARTAO | NUMBER(12,2) | Valor recebido de cartão | OPERACIONAL | — |
| NUMTRANSVENDAORIGEM | NUMBER(10,0) | Número de transação de venda de origem. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código Funcionário. | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| DTCANHOTO | DATE | Data do canhoto | OPERACIONAL | — |
| NUMTRANSVENDADESTINO | NUMBER(10,0) | Número de transação da venda de destino. | OPERACIONAL | — |
| CODUSUR3 | NUMBER(4,0) | Indica o código do segundo profissional. | OPERACIONAL | [PCUSUARI](../core/PCUSUARI.md) (lógica) |
| CODUSUR2 | NUMBER(4,0) | Indica o código do primeiro profissional. | OPERACIONAL | [PCUSUARI](../core/PCUSUARI.md) (lógica) |
| HORALANC | VARCHAR2(2) | Hora de entrega | OPERACIONAL | — |
| MINUTOLANC | VARCHAR2(2) | Minuto do lançamento. | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | ROTINA QUE GRAVOU A INFORMACAO | OPERACIONAL | — |
| EQUIPLANC | VARCHAR2(64) | Equipamento Lançamento | OPERACIONAL | — |
| FUNCLANC | VARCHAR2(30) | Funcionário logado que alterou o registro | OPERACIONAL | — |
| DTWMS | DATE | Data de gravação do WMS. | OPERACIONAL | — |
| PRAZOMEDIO | NUMBER(4,0) | Prazo médio | OPERACIONAL | — |
| PRAZOADICIONAL | NUMBER(4,0) | Prazo adicional | OPERACIONAL | — |
| VLFRETENF | NUMBER(12,2) | Valor nota fiscal | OPERACIONAL | — |
| CODSUPERVISOR2 | NUMBER(4,0) | Código do supervisor 2 | OPERACIONAL | [PCSUPERV](../core/PCSUPERV.md) (lógica) |
| CODSUPERVISOR3 | NUMBER(4,0) | Código do supervisor 3 | OPERACIONAL | [PCSUPERV](../core/PCSUPERV.md) (lógica) |
| COMISSAO2 | NUMBER(12,2) | Indica a comissão do primeiro profissional. | OPERACIONAL | — |
| COMISSAO3 | NUMBER(12,2) | Indica a comissão do segundo profissional. | OPERACIONAL | — |
| VLISS | NUMBER(18,6) | Valor ISS | OPERACIONAL | — |
| NUMLANCCP | NUMBER(8,0) | Número do lançamento CCP | OPERACIONAL | — |
| PRAZOPONDERADO | VARCHAR2(1) | Prazo ponderado | OPERACIONAL | — |
| NUMNFTRANSF | NUMBER(10,0) | Número Nota Fiscal Transferência | OPERACIONAL | — |
| SERIEECF | VARCHAR2(2) | Série ECF. | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Número de série do equipamento | OPERACIONAL | — |
| VLBONIFIC | NUMBER(16,3) | Valor de bonificação | OPERACIONAL | — |
| BCSTGNRE | NUMBER(14,2) | Base de Cálculo GNRE. | OPERACIONAL | — |
| ICMSRETIDOGNRE | NUMBER(14,2) | ICMS retido GNRE | OPERACIONAL | — |
| TIPODEVOL | VARCHAR2(2) | Tipo de Devolução | OPERACIONAL | — |
| CODCLINF | NUMBER(6,0) | Código do cliente para o endereço de entraga da NF. | OPERACIONAL | [PCCLIENT](../core/PCCLIENT.md) (lógica) |
| VLIR | NUMBER(18,6) | Indica o valor de despesa de LTR. (Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| PERCFRETE | NUMBER(8,4) | Percentual do frete | OPERACIONAL | — |
| NUMREGIAOFRETE | NUMBER(4,0) | Número da região do frete. | OPERACIONAL | — |
| CODCONDICAOVENDA | NUMBER(6,0) | Indica o código da condição de venda. | OPERACIONAL | — |
| TOTVLDESCFIN | NUMBER(18,6) | Total do valor de desconto financeiro. | OPERACIONAL | — |
| TOTVLDESCCOM | NUMBER(18,6) | Total Valor Desconto | OPERACIONAL | — |
| TOTVLBONIFIC | NUMBER(18,6) | Total do valor de bonificação | OPERACIONAL | — |
| TOTVLDESCFLEX | NUMBER(18,6) | Total do valor de desconto flexível | OPERACIONAL | — |
| TOTVLREDCOMISS | NUMBER(18,6) | Total do valor de redução de comissão. | OPERACIONAL | — |
| NUMVIASPU | NUMBER(4,0) | Número de vias PU. | OPERACIONAL | — |
| NUMORCA | NUMBER(10,0) | NÚMERO DO ORÇAMENTO | OPERACIONAL | [PCORCAVENDAC](PCORCAVENDAC.md) (lógica) |
| COMISSAOSUP | NUMBER(18,6) | Indica a comissão do Supervisor | OPERACIONAL | — |
| TOTVLREDCOMISSSUP | NUMBER(18,6) | Total do valor de redução de comissão de supervisor. | OPERACIONAL | — |
| DTEMISSAONFFORNEC | DATE | Data da emissão da NF do fornecedor. | OPERACIONAL | — |
| TIPOFRETE | VARCHAR2(1) | Tipo de frete | OPERACIONAL | — |
| BROKER | VARCHAR2(1) | Broker | OPERACIONAL | — |
| PERBASEREDOUTRASDESP | NUMBER(8,2) | Contém o percentual de redução para despesas acessórias (se houver). | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Número do caixa fiscal | OPERACIONAL | — |
| DTHORACHEGADA | DATE | Data da hora de chegada. | OPERACIONAL | — |
| DTHORASAIDA | DATE | Data e hora da saída. | OPERACIONAL | — |
| KMFINALENTREGA | NUMBER(12,2) | km final de entrega. | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Valor do PIS a ser lançado na Geração de Nota Fiscal de Prestação de Serviço (rotina 1446). | OPERACIONAL | — |
| PERDESCFIN | NUMBER(12,6) | Mesmo campo gravado no pedido, que é replicado durante o faturamento. | OPERACIONAL | — |
| CODCLIRECEBEDOR | NUMBER(6,0) | Indica o cliente recebedor da mercadoria em pedidos feitos para redes de clientes. | OPERACIONAL | [PCCLIENT](../core/PCCLIENT.md) (lógica) |
| NUMREGIAO | NUMBER(4,0) | Região de preço usada na nota fiscal. | OPERACIONAL | [PCREGIAO](../core/PCREGIAO.md) (lógica) |
| NUMORCAFILIAL | NUMBER(10,0) | Número Orçamento da Filial. | OPERACIONAL | — |
| APRESENTOUCUPOMPROMOCAO | VARCHAR2(1) | Apresentou cupom na promoção | OPERACIONAL | — |
| NSU | NUMBER(15,0) | NSU (número sequencial único) que deve ser gerado e impresso em todas as notas fiscais (entrada e saída). | OPERACIONAL | — |
| DTNSU | DATE | Data e hora de geração do NSU (número sequencial único), que deve ser impresso em todas as notas fiscais (entrada e saída). | OPERACIONAL | — |
| RESERVARITENSTV7 | VARCHAR2(1) | Reservar itens TV7 | OPERACIONAL | — |
| NUMPREVENDA | NUMBER(10,0) | Número da prevenda. | OPERACIONAL | — |
| GERACAORAZAOAUXILIAR | VARCHAR2(1) | Indica que já foi importado na geração do Razão Auxiliar (rotina 1050). | OPERACIONAL | — |
| DTPGTOCAMPANHA | DATE | Data de pagamento da campanha. | OPERACIONAL | — |
| NUMECF | NUMBER(10,0) | Número ECF | OPERACIONAL | — |
| GERACP | VARCHAR2(1) | Indica se pedido TV10 irá gerar Contas a Pagar. \|Campo do tipo caracter, de tamanho 1, com valor padrão "N | OPERACIONAL | — |
| VLVERBACMVCLI | NUMBER(18,6) | Indica o valor total da verba CMV registrado no pedido. | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Data de exportação do servidor | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Exportado servidor | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Importado do servidor | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Data de importação do servidor principal. | OPERACIONAL | — |
| NUMTRANSVENDAECF | NUMBER(10,0) | Número de transação de venda ECF. | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(45) | Chave NFE | OPERACIONAL | — |
| SITUACAONFE | NUMBER(10,0) | Situação NFE | OPERACIONAL | — |
| PROTOCOLONFE | VARCHAR2(20) | Descricao coluna PROTOCOLONFE | OPERACIONAL | — |
| DTHORANFE | DATE | Data e hora da NFE | OPERACIONAL | — |
| IEENT | VARCHAR2(15) | Inscrição estadual. | OPERACIONAL | — |
| NUMLOTENFE | VARCHAR2(15) | Número de Lote da Nota Fiscal Eletrônica. | OPERACIONAL | — |
| PERCCOMPROFISSIONAL | NUMBER(8,4) | Indica o percentual de comissao do profissional cadastrado na rotina 340. | OPERACIONAL | — |
| TIPOEMISSAO | VARCHAR2(1) | Tipo de emissão da NFE (Normal, Contingência, SCAN). Campo do tipo caracter, de tamanho 1, com valor default 1 | OPERACIONAL | — |
| ENVIADA | VARCHAR2(1) | Indica se em caso de contingência, já enviou para o SEFAZ. | OPERACIONAL | — |
| USAINTEGRACAOWMS | VARCHAR2(1) | Usa integração WMS | OPERACIONAL | — |
| ENVIADANFE | VARCHAR2(1) | NF-e já enviada ao cliente. | OPERACIONAL | — |
| AUTENTPGTOGNRE | VARCHAR2(200) | Autenticação bancaria. | OPERACIONAL | — |
| BANCOPGTOGNRE | VARCHAR2(50) | Banco de pagto. | OPERACIONAL | — |
| AGENCIAPGTOGNRE | VARCHAR2(30) | Agencia de pagto. | OPERACIONAL | — |
| VENDAASSISTIDA | VARCHAR2(1) | Indica se a NF é de venda assistida. | OPERACIONAL | — |
| CODEMITENTEPEDIDO | NUMBER(8,0) | Código do emitente do pedido. | OPERACIONAL | — |
| NUMOP | NUMBER(8,0) | Indica o numero da ordem de produção. | OPERACIONAL | — |
| ALIQUOTA | NUMBER(7,2) | Indica a alíquota de ICMS.\|Campo do tipo numérico, de tamanho 7, com 2 casas decimais. | OPERACIONAL | — |
| CODCONSIGNATARIOFRETE | NUMBER(8,0) | Indica o código do consignatário do conhecimento de frete. | OPERACIONAL | — |
| CODEXPORTADOR | NUMBER(6,0) | Indica o código de exportador. | OPERACIONAL | — |
| UFDESEMBARACO | VARCHAR2(2) | Indica a UF desembaraço. | OPERACIONAL | — |
| LOCALDESEMBARACO | VARCHAR2(30) | Indica o local desembaraço. | OPERACIONAL | — |
| CODREMETENTEFRETE | NUMBER(6,0) | Indica o código do remetente do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| CODDESTINATARIOFRETE | NUMBER(6,0) | Indica o código do destinatário do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| CODVEICULO | NUMBER(4,0) | Indica o código do veículo do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | [PCVEICUL](../core/PCVEICUL.md) (lógica) |
| CODMOTORISTA | NUMBER(8,0) | Indica o código do motorista do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| CODPRACADESTFRETE | NUMBER(6,0) | Indica o código do frete (rota de entrega) do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| OBSCONHECFRETE | VARCHAR2(400) | Indica a observação do conhecimento de frete.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLSECCAT | NUMBER(18,6) | Indica o valor de despesa com escolta.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLDESPACHO | NUMBER(18,6) | Indica o valor de despesa de despacho. (Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLLTR | NUMBER(18,6) | Indica o valor de despesa de LTR. (Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLPEDAGIO | NUMBER(18,6) | Indica o valor de despesa do pedágio.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Indica o valor de despesa de seguro da carga.(Utilizado apenas para o projeto 50507 - Transportadora) | OPERACIONAL | — |
| TENTATIVAENVIONFE | NUMBER(4,0) | Indica a quantidade de tentativas de envio da nota fiscal a SEFAZ. | OPERACIONAL | — |
| CLIENTE | VARCHAR2(60) | Razão social do cliente. | OPERACIONAL | — |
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
| NUMCONTRATO | NUMBER(8,0) | Indica o número do contrato. | OPERACIONAL | — |
| DTFECHACCRCA | DATE | Indica se foi lançado saldo no contacorrente do RCA para a NF. | OPERACIONAL | — |
| CONTRIBUINTE | VARCHAR2(1) | Indica se o e contribuinte ou não. | OPERACIONAL | — |
| DTCANCELWMS | DATE | Indica se o processo do WMS foi cancelado. | OPERACIONAL | — |
| VLCOFINS | NUMBER(18,6) | Indica o valor total de crédito de COFINS na NF. | OPERACIONAL | — |
| CODFISCALNF | NUMBER(8,0) | Indica o código fiscal da NF. | OPERACIONAL | — |
| DTLANCTO | DATE | Indica a data da inclusão do lançamento. | OPERACIONAL | — |
| RECARGA | VARCHAR2(1) | Indica pedido de recarga. | OPERACIONAL | — |
| PROTOCOLONFECAN | VARCHAR2(20) | Indica o protocolo de cancelamento da NF-e. | OPERACIONAL | — |
| PROTOCOLONFEAUTO | VARCHAR2(20) | Indica o protocolo de autorizaçãoda NF-e. | OPERACIONAL | — |
| COMISSAOMOT | NUMBER(12,2) | Indica o valor de comissão para o motorista. | OPERACIONAL | — |
| DTPAGCOMISSAOPROF | DATE | Indica quando a comissão foi paga para o profissional. | OPERACIONAL | — |
| CODUSUR4 | NUMBER(6,0) | Indica o código do terceiro profissional. | OPERACIONAL | — |
| COMISSAO4 | NUMBER(12,2) | Indica a comissão do terceiro profissional. | OPERACIONAL | — |
| CLIENTEFONTEST | VARCHAR2(1) | Indica o cliente fonte ST. | OPERACIONAL | — |
| ORGAOPUB | VARCHAR2(1) | Indica orgão público. | OPERACIONAL | — |
| TRANSPORTADORA | VARCHAR2(60) | Indica a transportadora. | OPERACIONAL | — |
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
| OBSNFE | CLOB | Observações da NF-e. | OPERACIONAL | — |
| TOTDIFALIQUOTAS | NUMBER(14,2) | Total do diferencial de alíquotas. | OPERACIONAL | — |
| DTHORARECIBODPEC | DATE | Data e hora do recibo DPEC. | OPERACIONAL | — |
| NUMTRANSVENDACONHEC | NUMBER(14,2) | Número de transação do conhecimento de frete. | OPERACIONAL | — |
| VLDESPDENTRONF | NUMBER(14,2) | Indica o Valor outras despesas na NF. | OPERACIONAL | — |
| DTHORAAUTORIZACAOSEFAZ | DATE | Indica a hora que foi autorizado no sefaz. | OPERACIONAL | — |
| RECIBONFE | VARCHAR2(20) | Indica o recibo de envio de lote. | OPERACIONAL | — |
| LOTEDPEC | VARCHAR2(20) | Indica o número do lote dpec. | OPERACIONAL | — |
| RECIBODPEC | VARCHAR2(20) | Indica o recibo de envio de lote dpec. | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(1) | Indica o ambiente em que foi enviada a nota. | OPERACIONAL | — |
| PROTOCOLOCANCELAMENTO | VARCHAR2(20) | Indica o número do protocolo de cancelamento. | OPERACIONAL | — |
| DTHORACANCELAMENTOSEFAZ | DATE | Indica a data e hora em que foi cancelada no sefaz. | OPERACIONAL | — |
| DTFECHA | DATE | Data de fechamento da carga. | OPERACIONAL | — |
| VENDATRIANGULAR | VARCHAR2(1) | Venda Triangular. | OPERACIONAL | — |
| SITUACAOCTE | NUMBER(10,0) | Situaçao do cte | OPERACIONAL | — |
| RECIBOCTE | VARCHAR2(20) | Recibo cte | OPERACIONAL | — |
| PROTOCOLOCTE | VARCHAR2(20) | Protocolo do cte | OPERACIONAL | — |
| CHAVECTE | VARCHAR2(44) | Chave do cte | OPERACIONAL | — |
| NUMLOTECTE | VARCHAR2(15) | Numero do lote do cte | OPERACIONAL | — |
| DTA_HORAENVIOSEFAZ | DATE | Data e hora do envio do cte ao sefaz | OPERACIONAL | — |
| AMBIENTECTE | VARCHAR2(1) | Ambiente do cte | OPERACIONAL | — |
| AMBIENTENFE | VARCHAR2(1) | Ambiente da nfe | OPERACIONAL | — |
| NUMSEQENTREGA | NUMBER(20,0) | Número de sequência de entrega | OPERACIONAL | — |
| HORAEMISSAO | VARCHAR2(8) | Hora da emissão da venda. | OPERACIONAL | — |
| CONTADORCUPOMFISCAL | NUMBER(6,0) | Contador cupom fiscal. | OPERACIONAL | — |
| CODPRODPREDOMINANTE | NUMBER(6,0) | Código produto predominante conhecimento de frete eletrônico. | OPERACIONAL | — |
| DTLIBERACAOENTREGA | DATE | Data de liberação de entrega do pedido na expedição. | OPERACIONAL | — |
| CODFUNCLIBERACAOENTREGA | NUMBER(8,0) | Código do funcionário que efetuou liberação de entrega do pedido na expedição. | OPERACIONAL | — |
| TOTPESOLIQ | NUMBER(18,6) | Peso liquido dos produtos. | OPERACIONAL | — |
| TOTPESOAGRUPADO | NUMBER(18,6) | Peso total agrupado. | OPERACIONAL | — |
| TOTPESOLIQAGRUPADO | NUMBER(18,6) | Peso total liquido agrupado. | OPERACIONAL | — |
| TOTVOLUMEAGRUPADO | NUMBER(18,6) | Volume total agrupado. | OPERACIONAL | — |
| VLFRETERETIDO | NUMBER(14,2) | Valor de frete retido. | OPERACIONAL | — |
| VLSTFRETERETIDO | NUMBER(14,2) | Valor ST de frete retido. | OPERACIONAL | — |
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
| CUSTOBONIFICACAO | VARCHAR2(1) | Custo da bonificação TV5. | OPERACIONAL | — |
| CODFORNECBONIFIC | NUMBER(6,0) | Código do Fornecedor da Bonificação TV5. | OPERACIONAL | — |
| CODBNF | NUMBER(4,0) | Código do tipo de bonificação TV5. | OPERACIONAL | — |
| TOTPESOBRUTO | NUMBER(18,6) | Total do peso bruto das mercadorias. | OPERACIONAL | — |
| DTSAIDANF | DATE | Data de emissão da Nota Fiscal. | OPERACIONAL | — |
| CONFERIDO | VARCHAR2(1) | Nota Fiscal Conferida. | OPERACIONAL | — |
| JUSTIFICATIVACONTIGENCIA | VARCHAR2(256) | Motivo da entrada de contigência. | OPERACIONAL | — |
| DTAHORAENTRADACONTIGENCIA | DATE | Data e Hora da entrada de contigência. | OPERACIONAL | — |
| CNPJCISP | VARCHAR2(8) | CNPJ para CISP. | OPERACIONAL | — |
| CONSUMIUNUMNFE | VARCHAR2(1) | Se já tem um número de Nfe para o registro. | OPERACIONAL | — |
| DTHORACTE | DATE | Data e Hora do CTE. | OPERACIONAL | — |
| TENTATIVAENVIOCTE | NUMBER(10,0) | Nro de Tentativas de Envio do CTE. | OPERACIONAL | — |
| PROTOCOLOCANCELAMENTOCTE | VARCHAR2(20) | Protocolo de cancelamento do CTE. | OPERACIONAL | — |
| CODFORNECREDESPACHO | NUMBER(6,0) | Código fornecedore frete redespacho. | OPERACIONAL | — |
| EMAILFRETE | VARCHAR2(100) | E-mail fornecedor frete. | OPERACIONAL | — |
| EMAILFRETEREDESPACHO | VARCHAR2(100) | E-mail fornecedor frete redespacho. | OPERACIONAL | — |
| DESPESASRATEADA | VARCHAR2(1) | Informar se o frete e outras despesas foram rateados nos itens. | OPERACIONAL | — |
| NUMTRANSENTORIGEM | NUMBER(10,0) | Campo que grava o número da transação de entrada associadas a nota fiscal de saída. | OPERACIONAL | — |
| FORNECENTREGA | VARCHAR2(1) | Campo que grava a venda do cliente como venda com entrega pelo fornecedor. | OPERACIONAL | — |
| UFPLACAVEIC | VARCHAR2(2) | Gravar a UF da Placa do Veiculo | OPERACIONAL | — |
| DTEXPORTACAOWMS | DATE | Data  e hora de exportação | OPERACIONAL | — |
| DTIMPORTACAOWMS | DATE | Data  e hora de importação | OPERACIONAL | — |
| NFATUALWMS | VARCHAR2(1) | Atualização Nota Fiscal no WMAS Store. | OPERACIONAL | — |
| FINALIDADENFE | VARCHAR2(2) | Finalidade NF-e | OPERACIONAL | — |
| EMAILDEST | VARCHAR2(100) | E-mail do destinatário | OPERACIONAL | — |
| TELEFONE | VARCHAR2(20) | Telefone do destinatário | OPERACIONAL | — |
| NUMENDERECO | VARCHAR2(6) | Número do Logradouro do destinatário | OPERACIONAL | — |
| SERIEORIGINAL | VARCHAR2(3) | SERIE ORIGINAL DA NOTA FISCAL ELETRONICA | OPERACIONAL | — |
| OBSPISCOFINS | VARCHAR2(500) | Observação da tributação de PIS/COFINS | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(12,2) | Valor Base PIS/COFINS | OPERACIONAL | — |
| PERPIS | NUMBER(8,4) | Percentual PIS | OPERACIONAL | — |
| PERCOFINS | NUMBER(8,4) | Percentual COFINS | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Código Situação Tributário PIS COFINS | OPERACIONAL | — |
| SITDOC | VARCHAR2(2) | Situação Documento | OPERACIONAL | — |
| VALORST | NUMBER(12,2) | Valor de ST da nota fiscal | OPERACIONAL | — |
| MENSAGEMPISCOFINS | VARCHAR2(4000) | Mensagens da tributação PIS/COFINS | OPERACIONAL | — |
| DATAEMPENHO | DATE | Data de Empenho. | OPERACIONAL | — |
| CODUNIDADEEXECUTORA | VARCHAR2(20) | Código da unidade executora. | OPERACIONAL | — |
| VLDESCICMS | NUMBER(14,2) | Valor de desconto do ICMS de isenção. | OPERACIONAL | — |
| VLTOTALSEMDESCICMS | NUMBER(12,2) | Valor total da NF sem desconto de Isenção de ICMS. | OPERACIONAL | — |
| NUMEMPENHO | VARCHAR2(40) | Número de empenho do Órgão Púbico. | OPERACIONAL | — |
| OBSEXP | VARCHAR2(200) | Obs. De ocorrência de entrega de nota fiscal. | OPERACIONAL | — |
| CONTAORDEM | VARCHAR2(1) | Indica que a venda TV7, TV8 é do tipo conta e ordem. | OPERACIONAL | — |
| DTFAT | DATE | Data de faturamento | OPERACIONAL | — |
| CODGERENTE | NUMBER(4,0) | Código do Gerente do RCA | OPERACIONAL | [PCGERENTE](../core/PCGERENTE.md) (lógica) |
| NUMPEDCLI | VARCHAR2(15) | Número do pedido do cliente | OPERACIONAL | — |
| MOTORISTAVEICULO | VARCHAR2(40) | Motorista Veículo | OPERACIONAL | — |
| CONSUMIUNUMCTE | VARCHAR2(1) | Consumiu número de cte | OPERACIONAL | — |
| UTILIZAIPICALCICMS | VARCHAR2(1) | Utiliza IPI no calculo de ICMS | OPERACIONAL | — |
| NUMOS | NUMBER(8,0) | Campo para armazenar o número da ordem de serviço que gerou a NF. | OPERACIONAL | — |
| WMSCODFUNCIGNORA | NUMBER(8,0) | Funcionário que ignorou WMS | OPERACIONAL | — |
| WMSIGNORADO | VARCHAR2(1) | WMS Ignorado | OPERACIONAL | — |
| PISRETIDO | VARCHAR2(1) | Identificar se foi retido PIS na nota fiscal de saída | OPERACIONAL | — |
| INSSRETIDO | VARCHAR2(1) | Identificar se foi retido INSS na nota fiscal de saída | OPERACIONAL | — |
| IRRRETIDO | VARCHAR2(1) | Identificar se foi retido IRR na nota fiscal de saída | OPERACIONAL | — |
| NUMTRANSENTDEST | NUMBER(10,0) | Gravar o NUMTRANSENT da nota de destino | OPERACIONAL | — |
| MOTESTORNONFE | VARCHAR2(250) | Motivo de estorno Nfe | OPERACIONAL | — |
| NATOPERNFE | VARCHAR2(60) | Nat. Operação Nfe | OPERACIONAL | — |
| VENDAEXPORTACAO | VARCHAR2(1) | Venda de exportação | OPERACIONAL | — |
| ENVIADOEMAILCANCELADO | VARCHAR2(1) | ENVIADO EMAIL CANCELADO | OPERACIONAL | — |
| GERANFVENDA | VARCHAR2(1) | Informa se o número da nota foi gerado automatico. | OPERACIONAL | — |
| NUMCONTRATOCARRETEIRO | VARCHAR2(20) | Número do Contrato Carreteiro | OPERACIONAL | — |
| VLDESCABATIMENTO | NUMBER(18,6) | GRAVAR O VALOR DO DESCONTO DO ABATIMENTO | OPERACIONAL | — |
| NUMLISTA | NUMBER(6,0) | Número da Lista de Presente | OPERACIONAL | — |
| DEVSIMBOLICA | VARCHAR2(1) | Esse atributo serve para identificar se a operação, é uma devolução simbólica ou não. | OPERACIONAL | — |
| VLIPIOUTRAS | NUMBER(18,6) | Esse atributo serve para armazenar o valor do ipi para devolução simbolica. | OPERACIONAL | — |
| PROTOCOLO | VARCHAR2(50) | Número do protocolo | OPERACIONAL | — |
| CODVEICULO1 | NUMBER(4,0) | Veículo 1 | OPERACIONAL | — |
| CODVEICULO2 | NUMBER(4,0) | Veículo 2 | OPERACIONAL | — |
| COFINSRETIDO | VARCHAR2(1) | Identificar se foi retido cofins na nota fiscal de saída | OPERACIONAL | — |
| CSLLRETIDO | VARCHAR2(1) | Identificar se foi retido csll na nota fiscal de saída | OPERACIONAL | — |
| GERARBCRNFE | VARCHAR2(1) | Inserir os valores Base e ST BCR no XML da NF-e | OPERACIONAL | — |
| NUMCARGAEDI | NUMBER(8,0) | Número Carga EDI | OPERACIONAL | — |
| DEPOSITOFECHADO | VARCHAR2(1) | Identificação de deposito fechado | OPERACIONAL | — |
| OBSNFCARREG | VARCHAR2(255) | OBSERVAÇÕES NA NOTA FISCAL REFERENTE A ENTREGA DA CARGA. | OPERACIONAL | — |
| TIPOEMISSAOCTE | VARCHAR2(2) | Tipo Emissão Ct-e | OPERACIONAL | — |
| DTEMISSAODECLARACAO | DATE | Data de emissão da declaração emitida pelo tomador do Ct-e, quando este não for contribuinte | OPERACIONAL | — |
| DTDENEGADA | DATE | Data denegada | OPERACIONAL | — |
| ENTREGA | VARCHAR2(1) | Indica se o item será entregue ao invés de ser retirando em venda balcão. | OPERACIONAL | — |
| TAXAENTREGA | NUMBER(14,2) | Valor cobrado para realizar a entrega da compra. | OPERACIONAL | — |
| UFPLACAVEI | VARCHAR2(2) | Uf da Placa do Veiculo | OPERACIONAL | — |
| NORMAREGESPECIAL | VARCHAR2(250) | Norma Especifica (Regime Especial) | OPERACIONAL | — |
| IDINTEGRACAOMYFROTA | RAW(16) | Identifica a integração com My Frota. | OPERACIONAL | — |
| NUMTRANSVENDATV13 | NUMBER(10,0) | Número de transação da nota fiscal tipo 13. | OPERACIONAL | — |
| SITUACAONFEORIG | NUMBER(10,0) | Situação NFe Original. | OPERACIONAL | — |
| CODMEDICOPRESCRIT | NUMBER(6,0) | Código do Médico Prescritor. | OPERACIONAL | — |
| NUMPEDVANXML | VARCHAR2(20) | Num. Pedido VAN para gravar no XML da NF-e. | OPERACIONAL | — |
| CNPJFORNEC | VARCHAR2(18) | CNPF do Fornecedor. | OPERACIONAL | — |
| NUMCOMPROVANTE | NUMBER(20,0) | Número do comprovante do pagamento do pedagio. | OPERACIONAL | — |
| CNPJRESPONSAVEL | VARCHAR2(18) | CNPF do Responsavel. | OPERACIONAL | — |
| INUTILIZADA | VARCHAR2(1) | INFORMA SE FOI INUTILIZAÇÃO DE NUMERACAO. | OPERACIONAL | — |
| AGREGASTVLMERC | VARCHAR2(1) | Agregar valor de ST ao valor da mercadoria. | OPERACIONAL | — |
| RESPSEGURO | NUMBER(1,0) | RESPONSÁVEL PELO SEGURO | OPERACIONAL | — |
| NOMESEGURADORA | VARCHAR2(30) | NOME DA SEGURADORA | OPERACIONAL | — |
| NUMEROAPOLICE | VARCHAR2(20) | NUMERO DA APOLICE DO SEGURO | OPERACIONAL | — |
| NUMEROAVERBACAO | VARCHAR2(40) | NUMERO DA AVERBAÇÃO DO SEGURO | OPERACIONAL | — |
| SIMPLESNACIONAL | VARCHAR2(1) | Informar se o cliente é optante do simples | OPERACIONAL | — |
| VLRAVERBACAO | NUMBER(13,2) | Valor da Averbação. | OPERACIONAL | — |
| VLTRIBUTOS | NUMBER(14,2) | Guarda o Valor do Conhec. Frete X Perc. | OPERACIONAL | — |
| CARTAODOTZ | VARCHAR2(18) | Número do CPF do cliente ou Número do cartão de fidelidade DOTZ. | OPERACIONAL | — |
| CNPJCOLETA | VARCHAR2(18) | CNPJ do local de Coleta do CTE | OPERACIONAL | — |
| RAZAOSOCIALCOLETA | VARCHAR2(60) | Razão Social do local de Coleta do CTE | OPERACIONAL | — |
| LOGRADOUROCOLETA | VARCHAR2(60) | Logradouro do local de Coleta do CTE | OPERACIONAL | — |
| NUMEROCOLETA | VARCHAR2(60) | Número do endereço do local de Coleta do CTE | OPERACIONAL | — |
| COMPLEMENTOCOLETA | VARCHAR2(60) | Complemento do local de Coleta do CTE | OPERACIONAL | — |
| BAIRROCOLETA | VARCHAR2(60) | Bairro do local de Coleta do CTE | OPERACIONAL | — |
| CODCIDADECOLETA | NUMBER(6,0) | Código da Cidade do local de Coleta do CTE | OPERACIONAL | — |
| CNPJFORNECPEDAGIO | VARCHAR2(18) | CPNJ da empresa fornecedora do vale pedagio | OPERACIONAL | — |
| NUMVALEPEDAGIO | VARCHAR2(20) | Número do comprovante de compra do vale pedagio | OPERACIONAL | — |
| CPNJRESPONSAVELPEDAGIO | VARCHAR2(18) | CNPJ do responsável pelo pagamento do vale pedágio | OPERACIONAL | — |
| VALORPEDAGIO | NUMBER(13,2) | Valor do Vale Pedágio | OPERACIONAL | — |
| NUMTRANSCTEANUL | NUMBER(10,0) | Para que o Ct-e de substituição(Saída) seja vinculado ao Ct-e que foi excluído fiscalmente | OPERACIONAL | — |
| NUMTRANSCTESUBS | NUMBER(10,0) | Para que Ct-e de substituição(Saída) seja vinculado ao Ct-e de entrada | OPERACIONAL | — |
| CHAVECTEREF | VARCHAR2(45) | Chave do cte referenciado | OPERACIONAL | — |
| CNPJCPFCTEREF | VARCHAR2(18) | CNPJ/CPF do cte referenciado | OPERACIONAL | — |
| IECTEREF | VARCHAR2(20) | Inscrição estadual do cte referenciado | OPERACIONAL | — |
| RAZAOSOCIALCTEREF | VARCHAR2(60) | Razão social do cte referenciado | OPERACIONAL | — |
| TIPODOCCTEREF | VARCHAR2(2) | Tipo do documento do cte referenciado | OPERACIONAL | — |
| SERIEDOCCTEREF | VARCHAR2(3) | Série do documento do cte referenciado | OPERACIONAL | — |
| SUBSERIEDOCCTEREF | VARCHAR2(2) | Sub-série do documento do cte referenciado | OPERACIONAL | — |
| NUMDOCCTEREF | VARCHAR2(20) | Número do documento do cte referenciado | OPERACIONAL | — |
| DTEMISSAOCTEREF | DATE | Data de emissão do cte referenciado | OPERACIONAL | — |
| ORGAOPUBFEDERAL | VARCHAR2(1) | Orgão Pub. Federal | OPERACIONAL | — |
| ORGAOPUBMUNICIPAL | VARCHAR2(1) | Orgão Pub. Municipal | OPERACIONAL | — |
| NSUSOCIOTORCEDOR | VARCHAR2(15) | Número de Transação Sitef | OPERACIONAL | — |
| CNPJCPFEMITENTESUB | VARCHAR2(14) | CNPJ ou CPF do emitente | OPERACIONAL | — |
| MODELODOCSUB | VARCHAR2(2) | Modelo do documento fiscal | OPERACIONAL | — |
| SERIEDOCSUB | VARCHAR2(3) | Serie do documento fiscal | OPERACIONAL | — |
| SUBSERIEDOCSUB | VARCHAR2(3) | Subserie do documento fiscal | OPERACIONAL | — |
| NUMERODOCSUB | NUMBER(10,0) | Número do documento fiscal | OPERACIONAL | — |
| VALORDOCSUB | NUMBER(13,2) | Valor do documento fiscal | OPERACIONAL | — |
| DTEMISSAODOCSUB | DATE | Data da emissão do documento fiscal | OPERACIONAL | — |
| CHAVECTETOMADORSUB | VARCHAR2(45) | Chave de acesso do CT-e emitido pelo Tomador | OPERACIONAL | — |
| CHAVECTEANULACAO | VARCHAR2(45) | Chave de acesso do CT-e de Anulação | OPERACIONAL | — |
| CHAVECTESUBSTITUICAO | VARCHAR2(45) | Chave de acesso do CT-e a ser substituido (original) | OPERACIONAL | — |
| CHAVENFETOMADORSUB | VARCHAR2(45) | Chave de acesso da NF-e emitida pelo Tomador | OPERACIONAL | — |
| TIPODOCUMENTOSUB | VARCHAR2(3) | Flag para identificação do tipo do documento (NF/ NFE/ CT/ CTE) | OPERACIONAL | — |
| UFCTEREF | VARCHAR2(2) | Sigla da UF do Emissor do documento anterior | OPERACIONAL | — |
| VERSAOROTINA | VARCHAR2(20) | Versão da rotina gerarou os dados | OPERACIONAL | — |
| VLDESCSOCIOTORCEDOR | NUMBER(18,2) | Desconto Sócio Torcedor | OPERACIONAL | — |
| IDTIPOPRESENCA | VARCHAR2(2) | Indica o tipo de presença do comprador no estabelecimento no momento da operação | OPERACIONAL | — |
| ROTINACADCTE | VARCHAR2(48) | Rotina que efetuou a geração do CTE | OPERACIONAL | — |
| NUMREGEXP | NUMBER(12,0) | Número do Registro de Exportação | OPERACIONAL | — |
| NUMCHAVEEXP | VARCHAR2(44) | Número da Chave de Acesso da Nfe recebida para exportação | OPERACIONAL | — |
| NUMDRAWBACK | NUMBER(11,0) | Número do ato concessório do Drawback | OPERACIONAL | — |
| VLSUBTOTAL | NUMBER(18,2) | Valor do subtotal dos itens | OPERACIONAL | — |
| IDLOCALDESTMERC | VARCHAR2(1) | Identificação do local de destino da mercadoria | OPERACIONAL | — |
| CODPRODNFAJUSTE | VARCHAR2(60) | Código de produto para NF-e de ajuste | OPERACIONAL | — |
| DESCRICAOPRODNFAJUSTE | VARCHAR2(120) | Descrição do produto paa NF ajuste | OPERACIONAL | — |
| NCMNFAJUSTE | VARCHAR2(8) | NCM para item de NF de ajuste | OPERACIONAL | — |
| UNIDADENFAJUSTE | VARCHAR2(6) | Unidade de medida para NF de ajuste | OPERACIONAL | — |
| VLTOTBRUTOPRODAJUSTE | NUMBER(18,2) | Valor total bruto para NF de ajuste | OPERACIONAL | — |
| OBSNFAJUSTE | VARCHAR2(1000) | Observação complementar para NF de ajuste | OPERACIONAL | — |
| CODFORNECFRETECTEREF | NUMBER(6,0) | Código do fornecedor de frete referenciado (redespacho) informado na 1450 | OPERACIONAL | — |
| DTPAGDOTZ | DATE | Data do pagamento para Dotz. | OPERACIONAL | — |
| VLBONIFICACERTO | NUMBER(14,2) | Valor da bonificação acerto | OPERACIONAL | — |
| CTECODTRANSPSUBCONTRATANTE | NUMBER(6,0) | Código da transportadora cte subcontratante | OPERACIONAL | — |
| CTECODVEICULOSUBCONTRATANTE | NUMBER(6,0) | Código do veiculo cte subcontratante | OPERACIONAL | — |
| CTECODTOMADORSERVICO | NUMBER(6,0) | Código do tomador de serviço cte subcontratado | OPERACIONAL | — |
| CTECODTRANSPSUBCONTRATADO | NUMBER(6,0) | Código do veiculo cte subcontratado | OPERACIONAL | — |
| CTESUBCONTRATADOCHAVECTEREF | VARCHAR2(45) | Chave do cte referenciado pelo tomador serviço | OPERACIONAL | — |
| CODRECEBFRETECTEREF | NUMBER(6,0) | Código do Recebedor de frete referenciado(redespacho) informado na 1450 | OPERACIONAL | — |
| TIPOSERVICOCTE | VARCHAR2(1) | Código do tipo de serviço do CT-e | OPERACIONAL | — |
| TIPOSUBCONTRATACAOCTE | VARCHAR2(1) | Tipo do CT-e | OPERACIONAL | — |
| TIPOPRESENCAADQUIRINTE | VARCHAR2(1) | Tipo presença do adquirinte | OPERACIONAL | — |
| DOCEMISSAO | VARCHAR2(2) | Tipo de documento de emissão da venda. | OPERACIONAL | — |
| VLGRIS | NUMBER(12,2) | Valor do GRIS no conhecimento | OPERACIONAL | — |
| VLDESPPEDAGIO | NUMBER(12,2) | Valor de Outras despesas de pedágio | OPERACIONAL | — |
| VLTAS | NUMBER(12,2) | Valor do TAS no conheciemento | OPERACIONAL | — |
| SELO | VARCHAR2(20) | Selo da sefaz | OPERACIONAL | — |
| NUMREMESSA | NUMBER(10,0) | Número remessa garantia | OPERACIONAL | — |
| TIPOMOVGARANTIA | NUMBER(3,0) | Define qual tipo de movimentação de garantia a nota representa. | OPERACIONAL | — |
| FORMULARIO | NUMBER(10,0) | Formulário da nota fiscal | OPERACIONAL | — |
| NUMNOTAMANIF | NUMBER(10,0) | Número da nota de manifesto | OPERACIONAL | — |
| ORIGEMFRETE | VARCHAR2(1) | Origem do percentual de Frete | OPERACIONAL | — |
| NUMCIRURGIA | NUMBER(10,0) | Núm. Cirurgia | OPERACIONAL | — |
| UTILIZAEXPDIVERSOS | VARCHAR2(1) | Valor do parâmetro na hora que foi gravada a NF | OPERACIONAL | — |
| NUMFECHAMENTOMOVCX | NUMBER(10,0) | Numero do fechamento da movimentacao | OPERACIONAL | — |
| DTMOVIMENTOCX | DATE | Data da movimentacao do caixa. | OPERACIONAL | — |
| SITUACAONFEEPEC | NUMBER(3,0) | Situação Nfe EPEC | OPERACIONAL | — |
| PROTOCOLONFEEPEC | VARCHAR2(20) | Protocolo de autorização EPEC | OPERACIONAL | — |
| DATAHORAREGISTROEPEC | DATE | Data e hora de registro do EPEC | OPERACIONAL | — |
| IDENTIFICARCLIENTENFCE | VARCHAR2(1) | Indentificar cliente NFC-e | OPERACIONAL | — |
| MD5LISTAARQ | VARCHAR2(300) | MD5 da lista de arquivos PAF-ECF | OPERACIONAL | — |
| VENDANFSERIED | VARCHAR2(1) | Venda NF Serie D | OPERACIONAL | — |
| NUMTRANSENTORIGCONSIG | NUMBER(10,0) | Número de Transação de Entrada Origem Consignada | OPERACIONAL | — |
| NUMSERIESAT | VARCHAR2(13) | Número de serie do SAT | OPERACIONAL | — |
| CHAVESAT | VARCHAR2(400) | Chave NFCE gerada pelo SAT | OPERACIONAL | — |
| SITUACAOSAT | VARCHAR2(2) | Situação da Venda | OPERACIONAL | — |
| EMISSNUMAUTOMATICO | VARCHAR2(1) | Emissão de nota própia | OPERACIONAL | — |
| DATAHORAEMISSAOSAT | DATE | Data Hora Aprovação da venda | OPERACIONAL | — |
| QRCODESAT | VARCHAR2(4000) | Código Consulta venda | OPERACIONAL | — |
| VLBOLETO | NUMBER(14,2) | Valor total de boleto na NF | OPERACIONAL | — |
| NUMTRANSENTNFESTORNADA | NUMBER(10,0) | Número da nota de devolução que gerou o estorno | OPERACIONAL | — |
| NOTADUPLIQUESVC | VARCHAR2(1) | Validar as notas quando elas forem enviadas em ambiente de SVC. Quando nota for duplicada o campo deverá ser preenchido | OPERACIONAL | — |
| TIPOINSCPRESTSERV | NUMBER(1,0) | Tipo da Inscrição do Prestador de Serviço | OPERACIONAL | — |
| INDICPRESTSERV | NUMBER(1,0) | Indicativo de Prestação de Serviços | OPERACIONAL | — |
| NUMCOLETA_AUX | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENTDEPENDENTE | NUMBER(10,0) | Transação de nota de entrada dependente | OPERACIONAL | — |
| NUMTRANSVENDADEPENDENTE | NUMBER(10,0) | Transação de nota de saida dependente | OPERACIONAL | — |
| ROTINACAD | VARCHAR2(48) | Gravar a rotina que inseriu o registro na PCNFSAID | OPERACIONAL | — |
| NOMEARQUIVODOTZ | VARCHAR2(100) | Campo para armazenar o nome do arquivo dotz no qual foi gerado | OPERACIONAL | — |
| NOMEARQUIVODOTZESTORNO | VARCHAR2(100) | Campo para armazenar o nome do arquivo dotz no qual foi gerado para estorno | OPERACIONAL | — |
| PONTOSDOTZ | NUMBER(6,0) | Pontuação do dotz na venda | OPERACIONAL | — |
| VLBASERETENCAO | NUMBER(18,6) | Valor de base para rentenção do servico | OPERACIONAL | — |
| CODRETENCAOCPRB | NUMBER(1,0) | Código de retenção do CPRB | OPERACIONAL | — |
| CODSTATUSSAT | NUMBER(10,0) | Status da venda | OPERACIONAL | — |
| NUMVIASGNRE | NUMBER(4,0) | Número de impressões da nota na GNRE | OPERACIONAL | — |
| QTDEREPROCNFE | NUMBER(6,0) | Quantidade de máxima de tentativas de aprovação da nota. | OPERACIONAL | — |
| HORASAIDA | NUMBER(2,0) | Hora de saída | OPERACIONAL | — |
| MINUTOSAIDA | NUMBER(2,0) | Minuto de saída | OPERACIONAL | — |
| CTEREGIMEESPECIAL | VARCHAR2(1) | Define se o CT-e emitido pela rotina 1450 faz parte do regime especial PTA nº 45.000008189-09 | OPERACIONAL | — |
| NFDEVENTFUTURA | VARCHAR2(1) | Devolução NF entrega Futura | OPERACIONAL | — |
| NUMCOLETA | VARCHAR2(10) | Indica o número da coleta transportadora.\|Campo do tipo caracter, de tamanho 10. | OPERACIONAL | — |
| QRCODENFCE | VARCHAR2(500) | link para geração do qrcode da nfce | OPERACIONAL | — |
| VLDESCFIN | NUMBER(18,6) | Valor do desconto financeiro | OPERACIONAL | — |
| PERDESCFINTOT | NUMBER(18,6) | Percentual total do desconto financeiro na NF | OPERACIONAL | — |
| HORAENTREGA | NUMBER(2,0) | Hora de entrega | OPERACIONAL | — |
| MINUTOENTREGA | NUMBER(2,0) | Minuto de entrega | OPERACIONAL | — |
| DTPAGCOMISSAO | DATE | Data de pagamento da comissão | OPERACIONAL | — |
| UIDREGISTRO | NUMBER(10,0) | Id único do registro de assinatura | OPERACIONAL | — |
| IDPARCEIRO | VARCHAR2(15) | Id do parceiro da assinatura do registro | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(100) | Assinatura do registro | OPERACIONAL | — |
| IMPRIMIUDACTEJUNTODANFE | VARCHAR2(1) | Imprimiu o DACTe junto ao DANFe vinculado (Se S, significa que o Cte foi impresso junto a Nfe vinculada) | OPERACIONAL | — |
| TRANSFDEP | VARCHAR2(1) | Define se a NF é uma nota de transferência para o depósito fechado | OPERACIONAL | — |
| TIPOTRANSFENTREDEPOSITO | VARCHAR2(1) | Tipo de transferência entre depósitos (E = Envio; R = Retorno) | OPERACIONAL | — |
| NUMNOTAVINCULADA | NUMBER(10,0) | Número de nota vinculada | OPERACIONAL | — |
| TIPODOCARRECGNRE | VARCHAR2(1) | Tipo de documento - GNRE ou Documento Arrecadação | OPERACIONAL | — |
| UFBENEFICIARIA | VARCHAR2(2) | Unidade Federação beneficiária | OPERACIONAL | — |
| NUMDOCARREC | VARCHAR2(255) | Número do documento de arrecadação | OPERACIONAL | — |
| CODAUTENTICACAO | VARCHAR2(255) | Código de autenticação | OPERACIONAL | — |
| VLDOCARRECADACAO | NUMBER(20,6) | Valor do documento de arrecadação | OPERACIONAL | — |
| DTVENCARREC | DATE | Data do Vencimento | OPERACIONAL | — |
| DTPAGARREC | DATE | Data do Pagamento | OPERACIONAL | — |
| VLOPERACAOFRETE | NUMBER(14,2) | Valor da Operação | OPERACIONAL | — |
| VLBASESTFRETE | NUMBER(14,2) | Base de cálculo ST frete | OPERACIONAL | — |
| VLICMSSTFRETE | NUMBER(14,2) | Valor do ICMS/ST Frete | OPERACIONAL | — |
| CTEGLOBALIZADO | VARCHAR2(1) | CT-e Globalizado (Sim ou Não) | OPERACIONAL | — |
| TOMADORCTE | NUMBER(1,0) | Define o tomador do Cte (0-Remetente/1-Expedidor/2-Recebedor/3-Destinatário) | OPERACIONAL | — |
| CNPJSEGURADORA | VARCHAR2(14) | CNPJ da seguradora | OPERACIONAL | — |
| INFGLOBALIZADO | VARCHAR2(256) | Informações adicionais do Cte Globalizado | OPERACIONAL | — |
| QTDEREPROCCTE | NUMBER(6,0) | Quantidade de reprocessamento CT-e | OPERACIONAL | — |
| PERCENTUALSTFRETE | NUMBER(14,2) | Percentual de frete retido. | OPERACIONAL | — |
| FIL_MONTARKITAUTOMATICAMENTE | VARCHAR2(1) | grava o valor do parâmetro no momento da geração da nota fiscal | OPERACIONAL | — |
| NUMNOTAORIGEM | NUMBER(10,0) | Numero de nota original | OPERACIONAL | — |
| DTPAGCOMISSAOOP | DATE | Fechamento de comissão do Operador | OPERACIONAL | — |
| VLCSLL | NUMBER(18,6) | Valor do CSLL RETIDO NA NF | OPERACIONAL | — |
| USAMULTUNIDITEM | VARCHAR2(1) | Usa multimplas unidades (Master ou Venda) por item na entrada mercadoria | OPERACIONAL | — |
| CODEDITAL | NUMBER(9,0) | Código Edital | OPERACIONAL | — |
| CONDFINANC | VARCHAR2(9) | Condição de financiamento suppliercard. | OPERACIONAL | — |
| PLANOSUPPLI | NUMBER(2,0) | Plano de quantidade de parcelas suppliercard. | OPERACIONAL | — |
| PAGCHEQUEMORADIA | VARCHAR2(1) | Define se o cliente faz pagamento usando cheque moradia | OPERACIONAL | — |
| TIPOREMESSA | VARCHAR2(1) | Indica o tipo de simples remessa M-Manutenção B-Baixa de Item | OPERACIONAL | — |
| CODTRANSPAUTONOMO | NUMBER(10,0) | Indica o código do transportador autônomo | OPERACIONAL | — |
| VLTRANSPAUTONOMO | NUMBER(18,6) | indica o valor à pagar ao transportador autônomo | OPERACIONAL | — |
| TRANSPAUTONOMO | VARCHAR2(1) | Indica se o transporte foi realizar por um transportador autônomo | OPERACIONAL | — |
| GERARCPTRANSPAUNOTOMO | VARCHAR2(1) | Indica se irá gerar contas à pagar para o transportador autônomo | OPERACIONAL | — |
| CODFORNECTRANSPAUTONOMO | NUMBER(10,0) | Indica o código do transportador autônomo do frete | OPERACIONAL | — |
| CODCOBSEFAZ | VARCHAR2(4) | Código de cobrança da SEFAZ | OPERACIONAL | — |
| DIGITOVERIFICADORNFSE | VARCHAR2(100) | Digito Verificardor NFSE | OPERACIONAL | — |
| LINKNFSE | VARCHAR2(100) | Link de consulta NFSE | OPERACIONAL | — |
| PROTOCOLONFSE | VARCHAR2(16) | Protocolo NFSE | OPERACIONAL | — |
| SERIERPS | VARCHAR2(3) | Serie RPS | OPERACIONAL | — |
| NUMERORPS | NUMBER(10,0) | Numero RPS | OPERACIONAL | — |
| SITUACAONFSE | NUMBER(10,0) | Situacao NFSE | OPERACIONAL | — |
| NUMNOTANFSE | NUMBER(18,0) | Numero nota NFSE | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| VLTOTALFCPST | NUMBER(18,6) | Valor Total do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLTOTALFCPICMS | NUMBER(18,6) | Valor Total do Fundo de Combate a Pobreza ICMS | OPERACIONAL | — |
| VLFRETEOUTRASDESP | NUMBER(14,2) | Valor fixo da Taxa de Frete que será impresso na NF. | OPERACIONAL | — |
| VLTOTALNFCOMPOEMCTE | NUMBER(22,6) | Valor total das notas fiscais que compõem o conhecimento de frete | OPERACIONAL | — |
| DEDUZIRDESONERORGAOPUB | VARCHAR2(1) | Deduzir ICMS desonerado NF Licitação Orgãos Públicos | OPERACIONAL | — |
| TIPOCONTACORRENTE | VARCHAR2(1) | Tipo de conta corrente movimentada: RCA, Supervisor ou Gerente | OPERACIONAL | — |
| NUMEROPROCESSO | VARCHAR2(14) | Número do processo | OPERACIONAL | — |
| TIPOPROCESSO | VARCHAR2(1) | Tipo do processo | OPERACIONAL | — |
| CODIGOINDICATIVOSUSPENSAO | VARCHAR2(14) | Código Indicativo de Suspensão | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Código da Promoção Medicamento | OPERACIONAL | — |
| CODPLPAGETICO | NUMBER(4,0) | Código Plano Pagamento Etico | OPERACIONAL | — |
| CODPLPAGGENERICO | NUMBER(4,0) | Código Plano Pagamento Genérico | OPERACIONAL | — |
| VLPUNITMED | NUMBER(12,2) | Valor Total a Preço Unitário Medicamento | OPERACIONAL | — |
| MATERIALDECONSTRUCAO | VARCHAR2(1) | Identifica se o pedido foi feito pelo modulo 041 | OPERACIONAL | — |
| DEDUZIRICMSBASEPISCOFINS | VARCHAR2(1) | Deduzir valor do ICMS da base de cálculo do PIS/COFINS | OPERACIONAL | — |
| CODMUNINICTE | NUMBER(7,0) | Código do município de origem da prestação do serviço(Cte) | OPERACIONAL | — |
| CODMUNFIMCTE | NUMBER(7,0) | Código do município de destino da prestação do serviço(Cte) | OPERACIONAL | — |
| VLCREDICMSPRESUMIDO | NUMBER(12,2) | Valor de credito icms retido para ct-e | OPERACIONAL | — |
| DATACONSOLIDACAOPREFAT | DATE | Data consolidação Pré-Faturamento | OPERACIONAL | — |
| VERSAOLAYOUTNFE | VARCHAR2(5) | Versão do layout do arquivo na Sefaz | OPERACIONAL | — |
| OBSNFEFISCO | CLOB | Informações Adicionais de Interesse do Fisco | OPERACIONAL | — |
| PCT_ESTOQUE | VARCHAR2(1) | Gravar a efetivação da package de estoque | OPERACIONAL | — |
| PCT_CUSTO | VARCHAR2(1) | Gravar a efetivação do serviço de custo | OPERACIONAL | — |
| CODDEVEDORCTE | NUMBER(6,0) | Código do Tomador/Devedor de serviço informado na geração de CTE | OPERACIONAL | — |
| VLSERVICOFRETEAUTON | NUMBER(10,2) | Valor do serviço de frete autônomo | OPERACIONAL | — |
| VLBASEFRETEAUTON | NUMBER(10,2) | Valor da base de cálculo do frete autônomo | OPERACIONAL | — |
| ALIQICMFRETEAUTON | NUMBER(10,2) | Aliquota de ICMS do frete autônomo | OPERACIONAL | — |
| VLICMFRETEAUTON | NUMBER(10,2) | Valor de ICMS do frete autônomo | OPERACIONAL | — |
| CODFISCALFRETEAUTON | NUMBER(8,0) | Código fiscal utilizado no processo de frete autônomo | OPERACIONAL | — |
| CODMUNICIPFATGERADOR | NUMBER(10,0) | Código IBGE municipio fato gerador no processo de frete autônomo | OPERACIONAL | — |
| NUMNOTAPREF | NUMBER(18,0) | Número da NF da Prefeitura | OPERACIONAL | — |
| STBCR | NUMBER(18,6) | Total do ST BCR na nota fiscal | OPERACIONAL | — |
| SOMAREPASSEOUTRASDESPNF | VARCHAR2(1) | Se somou vlrepasse nas outras despesas | OPERACIONAL | — |
| NFIPIEMITIDA | VARCHAR2(1) | Define se NF-e de IPI já foi emitida | OPERACIONAL | — |
| APROVEITASTDEVFORNEC | VARCHAR2(1) | Aproveita ST NF na devolução a fornecedor | OPERACIONAL | — |
| INDICADORDESCONTO | VARCHAR2(1) | Indicador de desconto do PAFECF | OPERACIONAL | — |
| INDICADORACRESCIMO | VARCHAR2(1) | Indicador de acréscimo do PAFECF | OPERACIONAL | — |
| CODCOORDENADOR | NUMBER(10,0) | Código do Coordenador de Venda | OPERACIONAL | — |
| CODGERENTENACIONAL | NUMBER(4,0) | Gerente Nacional | OPERACIONAL | — |
| CODDIRETOR | NUMBER(4,0) | Diretor de Venda | OPERACIONAL | — |
| CODGERENTEREGIONAL | NUMBER(4,0) | Gerente Regional | OPERACIONAL | — |
| USASRVTERCEIROS | VARCHAR2(1) | Identifica se durante o faturamento o valor do parametro 4182 | OPERACIONAL | — |
| ENVIADASEMRESPOSTA | VARCHAR2(1) | Define se a nota foi enviada a Sefaz mas não houve resposta, utilizado para reprocessamento. | OPERACIONAL | — |
| IDSOFITVIEW | VARCHAR2(10) | Indica o código da receita na SofitView | OPERACIONAL | — |
| DTEXCLUSAOSOFITVIEW | TIMESTAMP(6) | Indica a data que a receita foi excluída na SofitView | OPERACIONAL | — |
| QRCODE | VARCHAR2(1000) | QRCODE PARA NF-e/CT-e | OPERACIONAL | — |
| PEDIDOAVARIA | VARCHAR2(1) | Identificador de Pedido de Avaria | OPERACIONAL | — |
| NUMTRANSENTCROSSDOCK | NUMBER(10,0) | Número Trans. Entrada Pedido Crossdocking | OPERACIONAL | — |
| CODPROFISSIONAL | NUMBER(6,0) | Código do profissional utilizado no pedido. | OPERACIONAL | — |
| NUMTRANSENTORIGTV10 | NUMBER(10,0) | Número da Transação de Entrada de Origem da Transferencia | OPERACIONAL | — |
| REDUZICMSDOCTE | VARCHAR2(1) | Campo indica se o valor de ICMS vou reduzido do valor total do CT-e | OPERACIONAL | — |
| VLJUROSPARCELAMENTO | NUMBER(18,2) | Valor de juros referente ao parcelamento do pagamento | OPERACIONAL | — |
| PCT_ESTOQUE_CANCELAMENTO | VARCHAR2(1) | Utilizou PKG Estoque para Cancelar | OPERACIONAL | — |
| PCT_CUSTO_CANCELAMENTO | VARCHAR2(1) | Utilizou PKG Custo para Cancelar | OPERACIONAL | — |
| NUMCIOT | VARCHAR2(20) | Número do controto do CIOT | OPERACIONAL | — |
| NFBRINDEZERADA | VARCHAR2(1) | NF Brinde com preço e impostos zerados | OPERACIONAL | — |
| NFBRINDE | VARCHAR2(1) | Nota de Brinde | OPERACIONAL | — |
| NUMSESSAOSAT | NUMBER(10,0) | Nún. sessão SAT, MFe,  Núm cNF NFC-e | OPERACIONAL | — |
| QTPALETE | NUMBER(10,0) | Campo utilizado para gravar quantidade de Palete do pedido | OPERACIONAL | — |
| TOTPESOPALETE | NUMBER(12,6) | Campo utilizado para gravar o peso do Palete do pedido | OPERACIONAL | — |
| CODIGONUMERICOCHAVE | VARCHAR2(8) | Código númerico que compoem a chave | OPERACIONAL | — |
| TIPOIMPRESSAO | VARCHAR2(1) | Tipo de impressão (retrato ou paisagem) | OPERACIONAL | — |
| DEDUZFUNCEPBASEPISCOFINS | VARCHAR2(1) | Deduzir valor do FUNCEP da Base de Cálculo do Pis/Cofins | OPERACIONAL | — |
| CNPJINTERMEDIADOR | VARCHAR2(20) | CNPJ do Intermediador da Transação | OPERACIONAL | — |
| DESCINTERMEDIADOR | VARCHAR2(60) | Nome do usuário ou identificação do perfil do vendedor no site do intermediador | OPERACIONAL | — |
| DESFEZKITCANC | VARCHAR2(1) | Flag que indica se foi desfeito o kit/cesta/tinta. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| DTEXPWMSSAAS | DATE | Data de integração da NF no WMS SaaS | OPERACIONAL | — |
| CALCDESONERACAOFATMEDICAM | VARCHAR2(1) | Calcular a Desoneração no Faturamento Farma/Hospitalar | OPERACIONAL | — |
| GERARCPCT | VARCHAR2(1) | Gerar Contas a Pagar Conhecimento de Transporte | OPERACIONAL | — |
| GERARCRCT | VARCHAR2(1) | Gerar Contas a Receber Conhecimento de Transporte | OPERACIONAL | — |
| NUMTRANSPAGDIGITAL | VARCHAR2(50) | Número identificador da transação | OPERACIONAL | — |
| GEROUGRNE | VARCHAR2(50) | Identificador para saber se gerou GRNE por códigos | OPERACIONAL | — |
| VOLTARESTOQUEFILIALVIRTUAL | VARCHAR2(1) | Indica se o estoque irá retornar para filial de venda | OPERACIONAL | — |
| VOLTARESTOQUEFILIALRETIRA | VARCHAR2(1) | Indica se o estoque irá retornar para filial retira | OPERACIONAL | — |
| IDEXTERNOCOLETAENTREGA | VARCHAR2(40) | Index de integração | OPERACIONAL | — |
| SITUACAOCOLETAENTREGA | VARCHAR2(40) | SITUACAO COLETA ENTREGA | OPERACIONAL | — |
| DTENTGACOLETAENTREGA | DATE | Data Entrada GA Coleta Entrega | OPERACIONAL | — |
| DTULTALTOCOLETAENTREGA | DATE | Data Ultima Alto Coleta Eentrega | OPERACIONAL | — |
| TIPOPRESTACAO | VARCHAR2(1) | Tipo de prestação de serviço para o CTe Simplificado | OPERACIONAL | — |
| CTESIMPLIFICADO | VARCHAR2(1) | Define se o CTe é Simplificado | OPERACIONAL | — |
| VLFRETETRANSPORTARNF | NUMBER(14,2) | Valor do frete para transportar as mercadoria da Nota Fiscal | OPERACIONAL | — |
| REJEITADOSEFAZ | VARCHAR2(1) | Indica se o rejeição da NFe é Local ou da SEFAZ | OPERACIONAL | — |
| INDVAREJO | NUMBER(1,0) | Indicação de nota do varejo | OPERACIONAL | — |
| TIPOORGAOPUB | VARCHAR2(2) | Tipo do Órgão Público. Preencher com: 0=Nenhum; 1=União; 2=Estado; 3=Distrito Federal ou 4=Município (Rotinas 202 e 302) | OPERACIONAL | — |
| PERCREDORGAOPUB | NUMBER(12,4) | Percentual de redução da alíquota IBS, CBS e IS para Órgão Público (Rotinas 202 e 302) | OPERACIONAL | — |
| TIPODOCUMENTO | VARCHAR2(1) | Tipo do documento para impressão da NF. | OPERACIONAL | — |
| VLTOTALIS | NUMBER(18,6) | Total do imposto seletivo | OPERACIONAL | — |
| TPENTEGOV | VARCHAR2(1) | Tipo de ente governamental | OPERACIONAL | — |
| PREDUTOR | NUMBER(7,4) | Percentual de redução de alíquota em compra governamental | OPERACIONAL | — |
| VLIBSMUN | NUMBER(15,2) | Valor total do IBS do Município | OPERACIONAL | — |
| VLIBSUF | NUMBER(15,2) | Valor total do IBS da UF | OPERACIONAL | — |
| VLCBS | NUMBER(15,2) | Valor total da CBS | OPERACIONAL | — |
| TIPONOTACREDDEB | VARCHAR2(2) | Destaque para tipo de Nota Débito e Crédito | OPERACIONAL | — |
| VLTOTALIBS | NUMBER(15,2) | Valor total de IBS | OPERACIONAL | — |
| VLTOTALCBS | NUMBER(15,2) | Valor total de CBS | OPERACIONAL | — |
| VBCICBSCBS | NUMBER(15,2) | Valor total da BC do IBS e da CBS | OPERACIONAL | — |
| IMPORTADOXML | VARCHAR2(1) | Identificador se o lançamento foi inserido por importação de xml | OPERACIONAL | — |
| VBCIBSCBS | NUMBER(15,2) | Valor total da BC do IBS e da CBS | OPERACIONAL | — |
| TPOPERGOV | NUMBER(1,0) | Tipo de operação com o ente governamental | OPERACIONAL | — |
| NFCREDITO | VARCHAR2(1) | Nota de Crédito | OPERACIONAL | — |
| TIPONFCREDITO | VARCHAR2(2) | Tipo NF Crédito | OPERACIONAL | — |
| CODSEFAZSAT | NUMBER(10,0) | Código retorno mensagens sefaz | OPERACIONAL | — |
| SAIDAREMESSAFULFILLMENT | VARCHAR2(1) | Identifica se a nota pertence a uma remessa fulfillment | OPERACIONAL | — |
| INFADFISCO | VARCHAR2(2000) | Informação do XML conteúdo da tag InfAdFisco | OPERACIONAL | — |
| ESTORNODECREDITO | VARCHAR2(1) | Estorna Créditos IBS/CBS | OPERACIONAL | — |
| CODOBSVENDA | NUMBER(6,0) | Codigo da Observacao da venda - PCOBSVENDA | OPERACIONAL | — |
| NUMNOTASERVICO | VARCHAR2(60) | Nº Nota Fiscal de Serviço | OPERACIONAL | — |
| CHAVENFSE | VARCHAR2(60) | Chave Nota Fiscal de Serviço | OPERACIONAL | — |
| ISUFEMIT | VARCHAR2(15) | Inscrição SUFRAMA do Emitente | OPERACIONAL | — |
| IMPXML | VARCHAR2(1) | Indica se NFe foi gerada a partir de importação direta de um arquivo XML. | OPERACIONAL | — |
| NUMTRANSVENDANFDEBITO | NUMBER(10,0) | Transação de venda da nota de débito | OPERACIONAL | — |
| OPERCOMPGOV | VARCHAR2(1) | Operação compra governamental | OPERACIONAL | — |
| VERSAODOCFISCAL | VARCHAR2(30) | Versão do DocFiscal | OPERACIONAL | — |
| DTINICIOPROCNFE | DATE | Data e hora de início do processamento da NF-e. | OPERACIONAL | — |
| DTFIMPROCNFE | DATE | Data e hora de fim do processamento da NF-e. | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Notas válidas (não canceladas):** sempre filtre `N.DTCANCEL IS NULL`.
- **Faturamento líquido (padrão WinThor):**
  - Junção com itens: `JOIN PCMOV M ON N.NUMTRANSVENDA = M.NUMTRANSVENDA AND N.CODFILIAL = M.CODFILIAL` (e `LEFT JOIN PCMOVCOMPLE MC ON M.NUMTRANSITEM = MC.NUMTRANSITEM`).
  - Filtros usuais para excluir simples remessa, devoluções/transferências e operações não comerciais:
    ```sql
    WHERE N.DTCANCEL IS NULL
      AND M.CODOPER NOT IN ('SR', 'SO')
      AND NVL(N.TIPOVENDA, 'X') NOT IN ('SR', 'DF')
      AND N.CODFISCAL NOT IN (522, 622, 722, 532, 632, 732)
      AND N.CONDVENDA NOT IN (4, 8, 10, 13, 20, 98, 99)
    ```
  - **Bonificações:** identificadas tipicamente por `N.CONDVENDA IN (5, 6, 11, 12)` (ou `1, 14` quando há `M.PBONIFIC`).
  - **Datas:** trate `N.DTSAIDA` com `TRUNC(N.DTSAIDA)` ou `BETWEEN DATE '...' AND DATE '...'` conforme a granularidade desejada.

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
