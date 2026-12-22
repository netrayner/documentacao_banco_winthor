# 📊 Tabela: PCNFENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ESPECIE | VARCHAR2(2) | Espécie do documento fiscal | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Indica a serie.\|Campo do tipo caracter, de tamanho 3. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota | OPERACIONAL | — |
| DTEMISSAO | DATE | Data de emissão | OPERACIONAL | — |
| DTENT | DATE | Data da nota de entrada | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | OPERACIONAL | [PCFORNEC](../core/PCFORNEC.md) (lógica) |
| VLTOTAL | NUMBER(12,2) | Valor total do pedido | OPERACIONAL | — |
| CODCONT | NUMBER(10,0) | Código da conta contábil da despesa | CHAVE PRIMÁRIA (PK) | [PCCONTA](../financeiro/PCCONTA.md) (lógica) |
| CODFISCAL | NUMBER(8,0) | Código Fiscal | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| OBS | VARCHAR2(255) | Observação | OPERACIONAL | — |
| NUMVOL | NUMBER(12,0) | Número do volume | OPERACIONAL | — |
| TOTPESO | NUMBER(18,6) | Total de peso | OPERACIONAL | — |
| DTSAIDA | DATE | Data de saída | OPERACIONAL | — |
| DTDESCARGA | DATE | Sem descrição | OPERACIONAL | — |
| TIPODESCARGA | VARCHAR2(1) | Tipo de pedido de compra. | OPERACIONAL | — |
| CODDEVOL | NUMBER(4,0) | Código | OPERACIONAL | — |
| VLDESCFIN | NUMBER(14,2) | Valor do desconto financeiro | OPERACIONAL | — |
| NUMBONUS | NUMBER(10,0) | Descricao coluna NUMBONUS | OPERACIONAL | [PCBONUSC](PCBONUSC.md) (lógica) |
| CODMOTORISTADEVOL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Transação de entrada | CHAVE PRIMÁRIA (PK) | — |
| VLIPI | NUMBER(12,2) | Valor do IPI | OPERACIONAL | — |
| VLFRETE | NUMBER(12,2) | Valor do frete | OPERACIONAL | — |
| VLST | NUMBER(12,2) | Valor do ST, para quando o ST for agregado ao valor de outras despesas. | OPERACIONAL | — |
| VLDESCONTO | NUMBER(12,2) | Valor Desconto | OPERACIONAL | — |
| NUMTAB | NUMBER(4,0) | Número da tabela | OPERACIONAL | — |
| VLBASEIPI | NUMBER(14,2) | Valor base de IPI | OPERACIONAL | — |
| CONCILIACAO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| DTCONCIL | DATE | Campo para armazenar a data e hora de conciliação dos títulos. | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Filial Virtual | OPERACIONAL | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| CALCDESCARGA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TEMPOAPRO | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| TEMPODESCARGA | NUMBER(6,2) | Tempo que demorou para descarregar | OPERACIONAL | — |
| ESTCOMISSAORCA | VARCHAR2(1) | Indica se o item tem estorno de comissão ou não. | OPERACIONAL | — |
| NUMAPLIC | NUMBER(8,0) | Número da aplicação. | OPERACIONAL | — |
| UF | VARCHAR2(2) | UF do fornecedor. | OPERACIONAL | — |
| VLBASE | NUMBER(12,2) | Valor da base | OPERACIONAL | — |
| VLICMS | NUMBER(12,2) | Valor do ICMS | OPERACIONAL | — |
| VLISENTAS | NUMBER(12,2) | Valor Isentas | OPERACIONAL | — |
| VLOUTRAS | NUMBER(12,2) | Outros valores. | OPERACIONAL | — |
| ALIQUOTA | NUMBER(8,2) | Indica a alíquota de ICMS.\|Campo do tipo numérico, de tamanho 7, com 2 casas decimais. | OPERACIONAL | — |
| BASEICST | NUMBER(18,6) | Valor Base de Substituição de Tributação. | OPERACIONAL | — |
| CODUSURDEVOL | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMIDF | VARCHAR2(30) | Número IDF | OPERACIONAL | — |
| NUMFORMULARIO | NUMBER(10,0) | Número do formulário. | OPERACIONAL | — |
| DATAEXPARQOL | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCEXPARQOL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMSELONF | NUMBER(10,0) | Número do selo da NF | OPERACIONAL | — |
| DTSELOFISCAL | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código Funcionário. | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| VLTOTGER | NUMBER(12,2) | Valor total. | OPERACIONAL | — |
| NUMNOTAENTFUTURA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMNEGOCIACAO | NUMBER(12,0) | Numero da negociação de importação. | OPERACIONAL | — |
| LOTEDIGITADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| GERANFVENDA | VARCHAR2(1) | Informa se o número da nota foi gerado automatico. | OPERACIONAL | — |
| GERANFDEVCLI | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| HORALANC | VARCHAR2(2) | Hora de entrega | OPERACIONAL | — |
| MINUTOLANC | VARCHAR2(2) | Minuto do lançamento. | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | ROTINA QUE GRAVOU A INFORMACAO | OPERACIONAL | — |
| EQUIPLANC | VARCHAR2(64) | Equipamento Lançamento | OPERACIONAL | — |
| FUNCLANC | VARCHAR2(30) | Funcionário logado que alterou o registro | OPERACIONAL | — |
| DTWMS | DATE | Data de gravação do WMS. | OPERACIONAL | — |
| NFENTREGAFUTURA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLBONIFIC | NUMBER(12,2) | Valor de bonificação | OPERACIONAL | — |
| PERBASEREDOUTRASDESP | NUMBER(8,2) | Contém o percentual de redução para despesas acessórias (se houver). | OPERACIONAL | — |
| PERDESCFIN | NUMBER(12,6) | Mesmo campo gravado no pedido, que é replicado durante a devolução do cliente. | OPERACIONAL | — |
| VLSISCOMEX | NUMBER(18,6) | Valor referente a despesas com SISCOMEX | OPERACIONAL | — |
| VLADUANEIRA | NUMBER(18,6) | Valor referente a despesas aduaneiras | OPERACIONAL | — |
| VLOUTRASDESPIMP | NUMBER(18,6) | Valor referente a outras despesas de importação | OPERACIONAL | — |
| CODEXPORTADOR | NUMBER(6,0) | Indica o código de exportador. | OPERACIONAL | — |
| NUMTRANSBENEFIC | NUMBER(10,0) | Indica número da transação de entrada de beneficiamento no registro da nota de devolução de remessa para beneficiamento. | OPERACIONAL | — |
| ENTRADATIPOI | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMTRANSORIGEM | NUMBER(10,0) | Numero transacao origem | OPERACIONAL | — |
| NUMENTMEX | NUMBER(10,0) | Campo de sequencia fiscal voltada para entradas de mercadoria no México. | OPERACIONAL | — |
| NSU | NUMBER(15,0) | NSU (número sequencial único) que deve ser gerado e impresso em todas as notas fiscais (entrada e saída). Esta informação é referente a legislação de Santa Catarina. | OPERACIONAL | — |
| DTNSU | DATE | Data e hora de geração do NSU, que deve ser impresso em todas as notas fiscais (entrada e saída). | OPERACIONAL | — |
| VLVERBACMV | NUMBER(18,6) | Indica o valor total da verba CMV registrado na nota fiscal de saída. \|Campo do tipo numérico, de tamanho 18, com 6 casas decimais. | OPERACIONAL | — |
| CODROTINADESBLOQUEIO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| VLVERBACMVCLI | NUMBER(18,6) | Indica o valor total da verba CMV registrado na nota fiscal de saída. | OPERACIONAL | — |
| NUMDIIMPORTACAO | VARCHAR2(40) | Campo utilizado para armazenar o número do documento de importação. | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(45) | Chave NFE | OPERACIONAL | — |
| SITUACAONFE | NUMBER(10,0) | Situação NFE | OPERACIONAL | — |
| PROTOCOLONFE | VARCHAR2(20) | Descricao coluna PROTOCOLONFE | OPERACIONAL | — |
| DTHORANFE | DATE | Data e hora da NFE | OPERACIONAL | — |
| PERCALTERCUSTOENT | NUMBER(8,4) | Percentual para alterar o custo da mercadoria na entrada. | OPERACIONAL | — |
| NUMLOTENFE | VARCHAR2(15) | Número de Lote da Nota Fiscal Eletrônica. | OPERACIONAL | — |
| EMISSAOPROPRIA | VARCHAR2(1) | Indica se a emissão da nota de entrada é propria ou de terceiros. | OPERACIONAL | — |
| TIPOEMISSAO | VARCHAR2(1) | Tipo de emissão da NFE (Normal, Contingência, SCAN). | OPERACIONAL | — |
| ENVIADA | VARCHAR2(1) | Indica se em caso de contingência, já enviou para o SEFAZ. | OPERACIONAL | — |
| USAINTEGRACAOWMS | VARCHAR2(1) | Usa integração WMS | OPERACIONAL | — |
| ENVIADANFE | VARCHAR2(1) | NF-e já enviada ao cliente. | OPERACIONAL | — |
| DTVENCSTFORANF | DATE | Indica a data vencimento. | OPERACIONAL | — |
| VLTOTALFRETEFOB | NUMBER(12,2) | Indica o valor total do frete FOB. | OPERACIONAL | — |
| PESOFRETEFOB | NUMBER(18,6) | Indica o peso do frete FOB. | OPERACIONAL | — |
| BLOQUEIOEDICAO | VARCHAR2(1) | Bloquear pedido para edição. | OPERACIONAL | — |
| CODENTVEICULO | NUMBER(10,0) | Código de entrada do veículo. | OPERACIONAL | — |
| DTTERMINOCIAP | DATE | Data do termino do CIAP. | OPERACIONAL | — |
| CODRECEITARECOLHIM | VARCHAR2(10) | Código da receita. | OPERACIONAL | — |
| DTENVIOWMS | DATE | Campo para gravar a data, hora e minutos que a nota fiscal foi enviada ao WMS. | OPERACIONAL | — |
| NUMSEQENVIO | NUMBER(4,0) | Campo para gravar o número de seqüência dos arquivos enviado. | OPERACIONAL | — |
| CODFUNCEXPINTWMS | NUMBER(8,0) | Campo para indicar código do funcionário que exportou arquivos para a Integração MWS. \|Campo do tipo numérico, de tamanho 8, sem casas decimais. | OPERACIONAL | — |
| CODFUNCENVIO | NUMBER(8,0) | Campo para indicar código do funcionário que exportou arquivos para a Integração MWS. \|Campo do tipo numérico, de tamanho 8, sem casas decimais. | OPERACIONAL | — |
| OBS1 | VARCHAR2(120) | Indica observação com relação ao recebimento de mercadoria. | OPERACIONAL | — |
| OBS2 | VARCHAR2(120) | Indica observação com relação ao recebimento de mercadoria. | OPERACIONAL | — |
| NUMOP | NUMBER(8,0) | Indica o numero da ordem de produção. | OPERACIONAL | — |
| TIPONOTAFISCALBRINDE | VARCHAR2(1) | Campo que indica se os itens da nota é brinde. | OPERACIONAL | — |
| UFDESEMBARACO | VARCHAR2(2) | Indica o local desembaraço. | OPERACIONAL | — |
| LOCALDESEMBARACO | VARCHAR2(30) | Indica o local desembaraço. | OPERACIONAL | — |
| DATADIIMPORTACAO | DATE | Indica a data de importação. | OPERACIONAL | — |
| NUMPARCDEVOL | NUMBER(4,0) | Indica a quantidade de parcelas da devolução. | OPERACIONAL | — |
| TENTATIVAENVIONFE | NUMBER(4,0) | Indica a quantidade de tentativas de envio da nota fiscal a SEFAZ. | OPERACIONAL | — |
| FORNECEDOR | VARCHAR2(60) | Razão social do fornecedor. | OPERACIONAL | — |
| CGC | VARCHAR2(18) | CNPJ do fornecedor. | OPERACIONAL | — |
| IE | VARCHAR2(15) | IE do fornecedor. | OPERACIONAL | — |
| TIPOFJ | VARCHAR2(1) | Tipo pessoa do cliente (quando devolucao). | OPERACIONAL | — |
| TIPOFORNEC | VARCHAR2(1) | Tipo do fornecedor (industria / comercio). | OPERACIONAL | — |
| PERCPISRED | NUMBER(5,2) | % Redução PIS. | OPERACIONAL | — |
| CODPAIS | NUMBER(6,0) | Código do País. | OPERACIONAL | — |
| DESCPAIS | VARCHAR2(60) | Descrição do País. | OPERACIONAL | — |
| CGCFILIAL | VARCHAR2(14) | CNPJ da filial. | OPERACIONAL | — |
| IEFILIAL | VARCHAR2(20) | IE da filial. | OPERACIONAL | — |
| UFFILIAL | VARCHAR2(2) | UF da filial. | OPERACIONAL | — |
| CODFORFILIAL | NUMBER(6,0) | Cód. Fornecedor para a filial. | OPERACIONAL | — |
| AGREGARSTPRODSINTEGRA | VARCHAR2(1) | Indica se agrega o ST no produto (Sintegra). | OPERACIONAL | — |
| TIPOALIQOUTRASDESP | VARCHAR2(1) | Tipo de tributação do frete e despesas. | OPERACIONAL | — |
| CODCONTFOR | NUMBER(10,0) | Cod.Conta para fornecedor. | OPERACIONAL | — |
| CODCONTFRE | NUMBER(10,0) | Cod.Conta para frete. | OPERACIONAL | — |
| TIPOFRETECIFFOB | VARCHAR2(1) | Tipo de frete (CIF/FOB). | OPERACIONAL | — |
| REVENDA | VARCHAR2(1) | Se fornecedor revende, sim ou não. | OPERACIONAL | — |
| INDUSTRIALOCAL | VARCHAR2(1) | Se fornecedor tem industria local. | OPERACIONAL | — |
| IESUBSTTRIBUT | VARCHAR2(20) | IE como substituto tributário na UF. | OPERACIONAL | — |
| UFCODIGO | VARCHAR2(2) | Código da UF. | OPERACIONAL | — |
| HISTORICO | VARCHAR2(1) | Se gerou ou não histórico. | OPERACIONAL | — |
| CODPROFISSIONAL | NUMBER(6,0) | Indica o código do profissional que a mencadoria esta sendo entregue. | OPERACIONAL | — |
| CODFORNECFRETE | NUMBER(8,0) | Indica o código da transportadora. | OPERACIONAL | — |
| VLTOTALIPI | NUMBER(12,2) | Indica o valor do IPI na nota fiscal. | OPERACIONAL | — |
| MODELO | VARCHAR2(2) | Identifica o modelo do documento fiscal. | OPERACIONAL | — |
| CONSIDERAIPINOFRETEFOB | VARCHAR2(1) | Verifica se o valor do IPI entrar ou não na base do Frete FOB para distribuição entre os itens | OPERACIONAL | — |
| PERCICMSFRETEFOBST | NUMBER(12,4) | Idinca o percentual de icms frete fob a ser utilizado como crédito no calculo do ST fora da nf ou BCR. | OPERACIONAL | — |
| CODFUNCENVIOWMS | NUMBER(8,0) | Campo para indicar código do funcionário que exportou arquivos para a Integração MWS. | OPERACIONAL | — |
| VLCREDPIS | NUMBER(18,6) | Indica o valor total de crédito de PIS na NF. | OPERACIONAL | — |
| VLCREDCOFINS | NUMBER(18,6) | Indica o valor total de crédito de COFINS na NF. | OPERACIONAL | — |
| NUMTRANSVENDAORIG | NUMBER(10,0) | Indica a transação original de entrada consignação. | OPERACIONAL | — |
| DTLANCTO | DATE | Indica a data da inclusão do lançamento. | OPERACIONAL | — |
| NUMNOTAVENDA | NUMBER(10,0) | Indica o número da NF de venda. | OPERACIONAL | — |
| DTEMISSAONFVENDA | DATE | Indica a data da emissão da NF. | OPERACIONAL | — |
| SERIENFVENDA | VARCHAR2(3) | Indica a serie da NF de venda. | OPERACIONAL | — |
| CODFORNECNF | NUMBER(6,0) | Indica o código do fornecedor da NF. | OPERACIONAL | — |
| PROTOCOLONFECAN | VARCHAR2(20) | Indica o protocolo de cancelamento da NF-e. | OPERACIONAL | — |
| PROTOCOLONFEAUTO | VARCHAR2(20) | Indica o protocolo de autorizaçãoda NF-e. | OPERACIONAL | — |
| NUMVIAS | NUMBER(4,0) | Indica o numero de vias impressas. | OPERACIONAL | — |
| ENDERECO | VARCHAR2(40) | Indica o endereço do fornecedor. | OPERACIONAL | — |
| BAIRRO | VARCHAR2(40) | Indica o bairro do fornecedor. | OPERACIONAL | — |
| MUNICIPIO | VARCHAR2(30) | Indica a cidade do fornecedor. | OPERACIONAL | — |
| CEP | VARCHAR2(9) | Indica o CEP do fornecedor. | OPERACIONAL | — |
| NUMTRANSVENDATROCA | NUMBER(10,0) | Indica o numero da transação a qual ocorreu a troca. | OPERACIONAL | — |
| CONSUMIDORFINAL | VARCHAR2(1) | Indica consumidor final. | OPERACIONAL | — |
| CODMUNICIPIO | NUMBER(10,0) | Indica o código municipio. | OPERACIONAL | — |
| CODCONTABFORNEC | NUMBER(12,0) | Indica o código contabil. | OPERACIONAL | — |
| ATACADISTA | VARCHAR2(1) | Indica se e atacadista. | OPERACIONAL | — |
| CODIBGE | NUMBER(10,0) | Indica o código IBGE. | OPERACIONAL | — |
| CODFISCALFRETE | NUMBER(4,0) | Indica o CFOP do frete. | OPERACIONAL | — |
| PERCICMFRETE | NUMBER(4,2) | Indica a aliquota do ICMS frete. | OPERACIONAL | — |
| CODFISCALOUTRASDESP | NUMBER(4,0) | Indica o CFOP das despesas. | OPERACIONAL | — |
| ALIQICMOUTRASDESP | NUMBER(4,2) | Indica a aliquota do ICMS das despesas. | OPERACIONAL | — |
| ESPECIEVOLUME | VARCHAR2(100) | Indica a espécie do volume. | OPERACIONAL | — |
| SIMPLESNACIONAL | VARCHAR2(1) | Indica optante pelo simples nacional. | OPERACIONAL | — |
| TOTDIFALIQUOTAS | NUMBER(14,2) | Total do diferencial de alíquotas. | OPERACIONAL | — |
| OBSNFE | CLOB | Observações da NF-e. | OPERACIONAL | — |
| NUMLIVRO_ENTRADA | VARCHAR2(10) | Número do livro de entrada do registro da nota. | OPERACIONAL | — |
| FOLHALIVRO_ENTRADA | NUMBER(5,0) | Folha do livro de entrada do registro da nota. | OPERACIONAL | — |
| DTHORARECIBODPEC | DATE | Data e hora do recibo DPEC. | OPERACIONAL | — |
| VLSEGURO | NUMBER(12,2) | Indica o valor do seguro. | OPERACIONAL | — |
| VLDESPDENTRONF | NUMBER(12,2) | Indica o Valor outras despesas na NF. | OPERACIONAL | — |
| DTHORAAUTORIZACAOSEFAZ | DATE | Indica a hora que foi autorizado no sefaz. | OPERACIONAL | — |
| RECIBONFE | VARCHAR2(20) | Indica o recibo de envio de lote. | OPERACIONAL | — |
| LOTEDPEC | VARCHAR2(20) | Indica o número do lote dpec. | OPERACIONAL | — |
| RECIBODPEC | VARCHAR2(20) | Indica o recibo de envio de lote dpec. | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(1) | Indica o ambiente em que foi enviada a nota. | OPERACIONAL | — |
| PROTOCOLOCANCELAMENTO | VARCHAR2(20) | Indica o número do protocolo de cancelamento. | OPERACIONAL | — |
| DTHORACANCELAMENTOSEFAZ | DATE | Indica a data e hora em que foi cancelada no sefaz. | OPERACIONAL | — |
| TOTPESOLIQ | NUMBER(18,6) | Total do peso líquido dos proudtos  informados na nota fiscal. | OPERACIONAL | — |
| UTILIZAOUTDESPCALCSUFRAMA | VARCHAR2(1) | Utiliza outras despesa para calculo do desconto SUFRAMA. | OPERACIONAL | — |
| DTA_HORAENVIOSEFAZ | DATE | Data e hora do envio do cte ao sefaz. | OPERACIONAL | — |
| AMBIENTENFE | VARCHAR2(1) | Ambiente nfe. | OPERACIONAL | — |
| CONSSTNFPISCOFINS | VARCHAR2(1) | Considerar o ST Nota fiscal no PIS/COFINS. | OPERACIONAL | — |
| REMESSAUNICA | VARCHAR2(1) | Remessa única | OPERACIONAL | — |
| POSSECODFORNEC | NUMBER(6,0) | Código Fornecedor da empresa que está de posse da mercadoria. | OPERACIONAL | — |
| CONFERIDO | VARCHAR2(1) | Nota Fiscal Conferida. | OPERACIONAL | — |
| JUSTIFICATIVACONTIGENCIA | VARCHAR2(256) | Motivo da entrada de contigência. | OPERACIONAL | — |
| DTAHORAENTRADACONTIGENCIA | DATE | Data e Hora da entrada de contigência. | OPERACIONAL | — |
| CONSUMIUNUMNFE | VARCHAR2(1) | Se já tem um número de Nfe para o registro. | OPERACIONAL | — |
| DESPESASRATEADA | VARCHAR2(1) | Informar se o frete e outras despesas foram rateados nos itens | OPERACIONAL | — |
| CALCDESPFINPRAZOPGTO | VARCHAR2(1) | Calcular vendor por prazo de pagamento | OPERACIONAL | — |
| RATEIOPESOLIQ | VARCHAR2(1) | Informa que o rateio vai ser por peso líquido | OPERACIONAL | — |
| TOTALPESOLIQDI | NUMBER(12,4) | Peso líquido total da DI | OPERACIONAL | — |
| USAOUTRASDESPSEGUROPISCOFINS | VARCHAR2(1) | Somar outras despesas e seguros na base PIS/COFINS | OPERACIONAL | — |
| DTEXPORTACAOWMS | DATE | Data  e hora de exportação | OPERACIONAL | — |
| DTIMPORTACAOWMS | DATE | Data  e hora de importação | OPERACIONAL | — |
| EMAILDEST | VARCHAR2(100) | E-mail do destinatário | OPERACIONAL | — |
| TELEFONE | VARCHAR2(20) | Telefone do destinatário | OPERACIONAL | — |
| FINALIDADENFE | VARCHAR2(1) | Finalidade NF-e | OPERACIONAL | — |
| SERIEORIGINAL | VARCHAR2(3) | SERIE ORIGINAL DA NOTA FISCAL ELETRONICA | OPERACIONAL | — |
| USACREDPISCOFINSENTBONIFIC | VARCHAR2(1) | Utiliza crédito PIS/COFINS na entrada bonificada | OPERACIONAL | — |
| OBSPISCOFINS | VARCHAR2(500) | Observação da tributação de PIS/COFINS | OPERACIONAL | — |
| SITDOCPISCOFINS | VARCHAR2(2) | Situação do Documento do PIS/COFINS | OPERACIONAL | — |
| VLBASEPIS | NUMBER(18,6) | Valor da Base do PIS | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Alíquota do PIS | OPERACIONAL | — |
| VLBASECOFINS | NUMBER(18,6) | Valor da Base do COFINS | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Alíquota do COFINS | OPERACIONAL | — |
| DEDFRETECIFCREDPRESICMS | VARCHAR2(1) | Considera frete FOB no calculo da base PIS/COFINS | OPERACIONAL | — |
| CODIGOCLASSECONSUMOENERGIA | VARCHAR2(2) | Código da Classe de Consumo de Energia. | OPERACIONAL | — |
| TIPOLIGACAOENERGIA | VARCHAR2(1) | Tipo de Ligação de Energia. | OPERACIONAL | — |
| CODIGOGRUPOTENSAOENERGIA | VARCHAR2(2) | Código do Grupo de Tensão de Energia. | OPERACIONAL | — |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código da Situação Tributária do PIS/COFINS. | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Valor do PIS na Nota Fiscal. | OPERACIONAL | — |
| VLCOFINS | NUMBER(18,6) | Valor do COFINS na Nota Fiscal. | OPERACIONAL | — |
| NUMEROEND | VARCHAR2(6) | Número do Logradouro do Fornecedor. | OPERACIONAL | — |
| VLPEDAGIO | NUMBER(12,2) | Valor total do pedágio. | OPERACIONAL | — |
| CHAVECTE | VARCHAR2(44) | Chave CTE | OPERACIONAL | — |
| MARCAVOLUME | VARCHAR2(40) | Marca do container | OPERACIONAL | — |
| NUMVOLUME | VARCHAR2(20) | Numeração do container | OPERACIONAL | — |
| SOMARVLOUTRASDESPADUANEIRAS | VARCHAR2(1) | Somar valor outras despesas e despesas aduaneiras no DANFE. | OPERACIONAL | — |
| NFEXTEMPORANEA | VARCHAR2(1) | Informar se a nota fiscal é extemporanea ou não | OPERACIONAL | — |
| UTILIZAIPICALCICMS | VARCHAR2(1) | Utiliza IPI no calculo de ICMS | OPERACIONAL | — |
| NUMCONTRATO | NUMBER(8,0) | NÚmero do contrato de comodato | OPERACIONAL | — |
| NUMOS | NUMBER(8,0) | Campo para armazenar o número da ordem de serviço que gerou a NF. | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Marcação se o registro foi exportado | OPERACIONAL | — |
| WMSCODFUNCIGNORA | NUMBER(8,0) | Funcionário que ignorou WMS | OPERACIONAL | — |
| WMSIGNORADO | VARCHAR2(1) | WMS Ignorado | OPERACIONAL | — |
| VLIRRF | NUMBER(12,2) | Valor de IRRF\tValor de IRRF | OPERACIONAL | — |
| VLSESTSENAT | NUMBER(12,2) | Valor de VLSESTSENAT\tValor de VLSESTSENAT | OPERACIONAL | — |
| VLISS | NUMBER(12,2) | INC\tValor de VLISS\tValor de VLISS | OPERACIONAL | — |
| VLINSS | NUMBER(12,2) | INC\tValor de VLINSS\tValor de VLINSS | OPERACIONAL | — |
| VLCSRF | NUMBER(12,2) | INC\tValor de VLCSRF\tValor de VLCSRF | OPERACIONAL | — |
| OBSLIVROFISCAL | VARCHAR2(500) | Observação | OPERACIONAL | — |
| MOVESTOQUEIMPORT | VARCHAR2(1) | Utiliza estoque em Trânsito na entrada Importação | OPERACIONAL | — |
| FECHAMENTOCEAUTOMATICO | VARCHAR2(1) | Fechamento automático do controle de embarque | OPERACIONAL | — |
| TIPOTRIBENTIMP | VARCHAR2(1) | Tipo de tributação na entrada de importação | OPERACIONAL | — |
| CALCBASEICMSALIQREDENTIMP | VARCHAR2(1) | Calcular base de ICMS com alíquota reduzida na entrada de importação | OPERACIONAL | — |
| INCLUIRIMPOSTOSNFTRANSPIMP | VARCHAR2(1) | Incluir impostos no preço da mercadoria NF de transporte importação | OPERACIONAL | — |
| CONSIDERARIIPUNIT | VARCHAR2(1) | Considerar o imposto de importação no preço unitário do produto DANFE | OPERACIONAL | — |
| ENVIADOEMAILCANCELADO | VARCHAR2(1) | ENVIADO EMAIL CANCELADO | OPERACIONAL | — |
| PLACAVEICULO | VARCHAR2(10) | Placa do veículo | OPERACIONAL | — |
| UFVEICULO | VARCHAR2(2) | UF do veículo | OPERACIONAL | — |
| NATOPERNFE | VARCHAR2(60) | Natureza de operação da NF-e do estorno. | OPERACIONAL | — |
| MOTESTORNONFE | VARCHAR2(250) | Observação do motivo da geração da NF-e de estorno. | OPERACIONAL | — |
| CALCCREDICMS | VARCHAR2(1) | Calcular custo com crédito de ICMS | OPERACIONAL | — |
| CALCCREDPISCOFINS | VARCHAR2(1) | Calcular custo com crédito de PIS/COFINS | OPERACIONAL | — |
| CALCCREDICMCUSTOCONT | VARCHAR2(1) | Calcular crédito de ICMS no custo contábil | OPERACIONAL | — |
| CALCCREDPISCUSTOCONT | VARCHAR2(1) | Calcular crédito de PIS/COFINS no custo contábil | OPERACIONAL | — |
| DTPROXATU | DATE | Data para a proxima atualização do custo financeiro | OPERACIONAL | — |
| PRAZO | NUMBER(6,0) | Prazo medio | OPERACIONAL | — |
| REBAIXACUSTOCOMDESCFIN | VARCHAR2(1) | Calcular custo com descontofinanceiro | OPERACIONAL | — |
| DEVSIMBOLICA | VARCHAR2(1) | Devolução simbólica | OPERACIONAL | — |
| DTEMISSAOPRODRURAL | DATE | Data de emissão NF produtor rural | OPERACIONAL | — |
| MODELOPRODRURAL | VARCHAR2(2) | Modelo da NF produtor rural | OPERACIONAL | — |
| SERIEPRODRURAL | VARCHAR2(3) | Serie da NF produtor rural | OPERACIONAL | — |
| NUMNOTAPRODRURAL | NUMBER(10,0) | Numero da NF produtor rural | OPERACIONAL | — |
| CHAVENFEPRODRURAL | VARCHAR2(45) | Chave da Nfe produtor rural | OPERACIONAL | — |
| TIPOEMISSAOCTE | VARCHAR2(2) | Tipo Emissão Ct-e | OPERACIONAL | — |
| DTEMISSAODECLARACAO | DATE | Data de emissão da declaração emitida pelo tomador do Ct-e, quando este não for contribuinte | OPERACIONAL | — |
| SOMARPISCOFINSVLOUTRASDESPIMP | VARCHAR2(1) | Incluir PIS/COFINS no valor de Outras Despesas DANFe Importação | OPERACIONAL | — |
| NORMAREGESPECIAL | VARCHAR2(250) | Norma Especifica (Regime Especial) | OPERACIONAL | — |
| USADRAWBACK | VARCHAR2(1) | Usa regime DrawBack Suspensão | OPERACIONAL | — |
| CONSSTGUIAPISCOFINS | VARCHAR2(1) | Considera ST Guia Base do PISCOFINS. | OPERACIONAL | — |
| SITUACAONFEORIG | NUMBER(10,0) | Situação NFe Original. | OPERACIONAL | — |
| DTCANCEL | DATE | Data de Cancelamento | OPERACIONAL | — |
| GERARBCRNFE | VARCHAR2(1) | Gerar ICMS ST BCR | OPERACIONAL | — |
| OBSAUTORIDEVOL | VARCHAR2(200) | Observação de Autorização de Devolução. | OPERACIONAL | — |
| AGREGASTVLMERC | VARCHAR2(1) | Agregar valor de ST ao valor da mercadoria. | OPERACIONAL | — |
| NOMESEGURADORA | VARCHAR2(30) | Nome da Seguradora. | OPERACIONAL | — |
| NUMEROAPOLICE | VARCHAR2(20) | Número da Apolice do Seguro | OPERACIONAL | — |
| NUMEROAVERBACAO | VARCHAR2(40) | Número da Averbação do Seguro. | OPERACIONAL | — |
| RESPSEGURO | NUMBER(1,0) | Responsável pelo seguro. | OPERACIONAL | — |
| IMPORTADOXML | VARCHAR2(1) | Informa se a entrada é importada de xml | OPERACIONAL | — |
| VERSAOROTINA | VARCHAR2(20) | Versão da rotina gerarou os dados | OPERACIONAL | — |
| SITUACAOCTE | NUMBER(10,0) | Situação Cte | OPERACIONAL | — |
| PROTOCOLOCTE | VARCHAR2(20) | Protocolo Cte | OPERACIONAL | — |
| RECIBOCTE | VARCHAR2(20) | Recibo Cte | OPERACIONAL | — |
| NUMLOTECTE | VARCHAR2(15) | Número do lote do Cte | OPERACIONAL | — |
| TIPOEMBALAGEMPEDIDO | VARCHAR2(1) | Tipo de embalagem V = Venda, M = Master | OPERACIONAL | — |
| EMITENFSIMBOLICACONSIG | VARCHAR2(1) | Emite Nota Fiscal Devolução Simbólica de Consignação | OPERACIONAL | — |
| ALTCUSTOENTREMESSA | VARCHAR2(1) | Calcula Custo na entrada tipo R (Remessa) | OPERACIONAL | — |
| CALCPISCOFINSFRETEFOBCSTPROD | VARCHAR2(1) | Define Tributação de PIS/COFINS do Frete FOB pelo CST do produto. | OPERACIONAL | — |
| CALCICMSFRETEFOBCSTPROD | VARCHAR2(1) | Define Tributação de ICMS do Frete FOB pelo CST do produto. | OPERACIONAL | — |
| CODVIA | NUMBER(10,0) | Código da via de transporte | OPERACIONAL | — |
| CODPROJETO | NUMBER(6,0) | Código do Projeto. Cadastrado na 607 e usado na 631,749 e 3402. | OPERACIONAL | — |
| NFEEMIAVUSEF | VARCHAR2(1) | Nfe de Emissão Avulsa SEFAZ | OPERACIONAL | — |
| CODPRODNFAJUSTE | VARCHAR2(60) | Código de produto para NF-e de ajuste | OPERACIONAL | — |
| DESCRICAOPRODNFAJUSTE | VARCHAR2(120) | Descrição do produto paa NF ajuste | OPERACIONAL | — |
| NCMNFAJUSTE | VARCHAR2(8) | NCM para item de NF de ajuste | OPERACIONAL | — |
| UNIDADENFAJUSTE | VARCHAR2(6) | Unidade de medida para NF de ajuste | OPERACIONAL | — |
| OBSNFAJUSTE | VARCHAR2(1000) | Observação complementar para NF de ajuste | OPERACIONAL | — |
| VLTOTBRUTOPRODAJUSTE | NUMBER(18,2) | Valor total bruto para NF de ajuste | OPERACIONAL | — |
| NUMTRANSINTEGRACAO | VARCHAR2(40) | Número de transação de integração | OPERACIONAL | — |
| NUMPEDPRINC | NUMBER(8,0) | Número do pedido de compra principal | OPERACIONAL | — |
| TIPOMOVGARANTIA | NUMBER(3,0) | Define qual tipo de movimentação de garantia a nota representa. | OPERACIONAL | — |
| RESULTADOLAUDO | VARCHAR2(1) | Resultado Laudo | OPERACIONAL | — |
| IDTIPOPRESENCA | VARCHAR2(2) | Identificação do tipo de presença | OPERACIONAL | — |
| UTILIZAOUTDESPNFBASEST | VARCHAR2(1) | Considerar o valor Outras Despesas NF + Seguro na base de calculo ST | OPERACIONAL | — |
| DTVENCSTGUIA | DATE | Data vencimento ST GUIA | OPERACIONAL | — |
| ORIGEMFRETE | VARCHAR2(1) | Origem do percentual de Frete | OPERACIONAL | — |
| TIPOOPERCIAP | VARCHAR2(1) | Tipo de operação referente documento fiscal do CIAP | OPERACIONAL | — |
| CONSUMIUNUMCTE | VARCHAR2(1) | Consumiu numeração de Cte | OPERACIONAL | — |
| TENTATIVAENVIOCTE | NUMBER(10,0) | Tentativa de envio do Cte | OPERACIONAL | — |
| SITUACAONFEEPEC | NUMBER(3,0) | Situação Nfe EPEC | OPERACIONAL | — |
| PROTOCOLONFEEPEC | VARCHAR2(20) | Protocolo de autorização EPEC | OPERACIONAL | — |
| DATAHORAREGISTROEPEC | DATE | Data e hora de registro do EPEC | OPERACIONAL | — |
| TIPOPRESENCAADQUIRINTE | VARCHAR2(1) | Indica o tipo de presença do comprador no estabelecimento no momento da operação | OPERACIONAL | — |
| ALIQISSRET | NUMBER(12,4) | Alíquota do ISSQN Retido | OPERACIONAL | — |
| CODFISCALISS | NUMBER(4,0) | CFPS - Código Fiscal de Prestação de Serviço | OPERACIONAL | — |
| CONSFRETEFOBBASESTNF | VARCHAR2(1) | Considera Frete FOB base ST NF | OPERACIONAL | — |
| GERACPICMSIMPORTACAO | VARCHAR2(1) | Gerar contas a pagar icms importação | OPERACIONAL | — |
| GERARPCLANCICMSANTECIP | VARCHAR2(1) | Gerar contas a pagar do ICMS Antecipado | OPERACIONAL | — |
| GERARPCLANCSTGUIAENT | VARCHAR2(1) | Gerar contas a pagar do ST Guia | OPERACIONAL | — |
| VLBASECALCRETENCAOISS | NUMBER(18,6) | Valor da Base de Cálculo de retenção ISS | OPERACIONAL | — |
| VLCONTABILISS | NUMBER(18,6) | Valor Contábil ISS | OPERACIONAL | — |
| VLISENTASISS | NUMBER(18,6) | Valor de isentas ISS | OPERACIONAL | — |
| VLISSRETIDOTOMADOR | NUMBER(18,6) | Valor do ISS Retido Tomador | OPERACIONAL | — |
| NOTADUPLIQUESVC | VARCHAR2(1) | Validar as notas quando elas forem enviadas em ambiente de SVC. Quando a nota for duplicada o campo deverá ser preenchido | OPERACIONAL | — |
| NUMTRANSENTDEPENDENTE | NUMBER(10,0) | Transação de nota de entrada dependente | OPERACIONAL | — |
| NUMTRANSVENDADEPENDENTE | NUMBER(10,0) | Transação de nota de saida dependente | OPERACIONAL | — |
| ROTINACAD | VARCHAR2(48) | Gravar a rotina que inseriu o registro na PCNFENT | OPERACIONAL | — |
| CONTRIBUINTE | VARCHAR2(1) | Identifica quando o fornecedor é contribuinte | OPERACIONAL | — |
| NUMVIASGNRE | NUMBER(4,0) | Número de impressões da nota na GNRE | OPERACIONAL | — |
| QTDEREPROCNFE | NUMBER(4,0) | Número de impressões da nota na GNRE | OPERACIONAL | — |
| GERARDIFALIDECNOVO | VARCHAR2(1) | Gerar Diferencial de Alíquota com nova sistemática de cálculo Decreto 8.915/15 art. 65 inciso III | OPERACIONAL | — |
| VINCULARDOCUMENTOCT | VARCHAR2(1) | Vincular Documento Nfe com o Cte para cálculo de frete no CIAP | OPERACIONAL | — |
| NUMTRANSORIGEMCT | NUMBER(10,0) | Número de Transação de origem do Cte vinculado com a Nfe para cálculo do CIAP | OPERACIONAL | — |
| CODFORNECFUNRURAL | NUMBER(6,0) | Código fornecedor funrural | OPERACIONAL | — |
| CALCFUNRURAL | VARCHAR2(1) | Calcula contas a pagar separado funrural | OPERACIONAL | — |
| CONSCAPATAZIAICMS | VARCHAR2(1) | Considera Capatazia na base de ICMS | OPERACIONAL | — |
| TRANSFDEP | VARCHAR2(1) | Define se a NF é uma nota de transferência para o depósito fechado | OPERACIONAL | — |
| RESTRINGIRCREDICMSTV10 | VARCHAR2(1) | Restringir credito de ICMS nas entradas TV9 e TV10 | OPERACIONAL | — |
| DEDUZIRSUFRAMAALIQEXT | VARCHAR2(1) | Deduzir Suframa Créd. ICMS Aliq. Ext. ST | OPERACIONAL | — |
| GERARVLDEPRECCREDIM | VARCHAR2(1) | Gerar valor a depreciar deduzido valor do Crédito Imobilizado | OPERACIONAL | — |
| DTVENCARREC | DATE | Data do Vencimento | OPERACIONAL | — |
| TIPODOCARRECGNRE | VARCHAR2(1) | Tipo de documento - GNRE ou Documento Arrecadação | OPERACIONAL | — |
| UFBENEFICIARIA | VARCHAR2(2) | Unidade Federação beneficiária | OPERACIONAL | — |
| NUMDOCARREC | VARCHAR2(255) | Número do documento de arrecadação | OPERACIONAL | — |
| CODAUTENTICACAO | VARCHAR2(255) | Código de autenticação | OPERACIONAL | — |
| VLDOCARRECADACAO | NUMBER(20,6) | Valor do documento de arrecadação | OPERACIONAL | — |
| DTPAGARREC | DATE | Data do Pagamento | OPERACIONAL | — |
| TIPOVIATRANSPORTE | NUMBER(10,0) | Tipo de via de transporte da mercadoria | OPERACIONAL | — |
| QTDEREPROCCTE | NUMBER(6,0) | Quantidade de reprocessamento CT-e | OPERACIONAL | — |
| OBSDESACORDOCTE | VARCHAR2(256) | Observação do evento de prestação de desacordo do Cte | OPERACIONAL | — |
| PROTOCOLODESACORDOCTE | VARCHAR2(20) | Protocolo do evento de prestação de desacordo do Cte | OPERACIONAL | — |
| DTHORADESACORDOCTE | DATE | Data hora do evento de prestação de desacordo do Cte | OPERACIONAL | — |
| ATUALIZOUCUSTOCONT | VARCHAR2(1) | Indica se o custo contábil foi atualizado na Nota N | OPERACIONAL | — |
| PERCIRRF | NUMBER(12,4) | Alíquota de IRRF | OPERACIONAL | — |
| PERCISS | NUMBER(12,4) | Alíquota de ISS | OPERACIONAL | — |
| PERCCSRF | NUMBER(12,4) | Alíquota de CSRF | OPERACIONAL | — |
| PERCINSS | NUMBER(12,4) | Alíquota de INSS | OPERACIONAL | — |
| CODCONTSERV | NUMBER(10,0) | Código conta de NF Serviço | OPERACIONAL | — |
| GERARNFCOMPLEOUTROSCUSTOS | VARCHAR2(1) | Gerar NF complementar de outros custos | OPERACIONAL | — |
| CALCREDPISSERVICO | VARCHAR2(1) | Calcula crédito de PIS/COFINS no custo de NF serviço | OPERACIONAL | — |
| CALCREDPISSERVICOCONT | VARCHAR2(1) | Calcula crédito de PIS/COFINS no custo contábil de NF serviço | OPERACIONAL | — |
| CONSIPICALCICMSANT | VARCHAR2(1) | Considera IPI no cálculo do ICMS antecipado | OPERACIONAL | — |
| MOTIVO | VARCHAR2(30) | Motivo da Devolução | OPERACIONAL | — |
| USAMULTUNIDITEM | VARCHAR2(1) | Usa multimplas unidades (Master ou Venda) por item no pedido de compra | OPERACIONAL | — |
| DEDUZIRCREDITOOUTORGADOCUSTO | VARCHAR2(1) | Deduzir crédito ST Outorgado do custo | OPERACIONAL | — |
| UTICREDICMSFRETEFOBCUSTOCONT | VARCHAR2(1) | Calcula custo contabil com crédito ICMS Frete FOF | OPERACIONAL | — |
| USADEBCREDOPERLOG | VARCHAR2(1) | Utilizar déb./créd. de conta corrente de Operador Logístico | OPERACIONAL | — |
| CONSIDEREFILIALDEPCALCCUSTOENT | VARCHAR2(1) | Calcular custo na entrada de mercadoria utilizando estoque deposito terceiro | OPERACIONAL | — |
| VALORTV1 | NUMBER(18,6) | Valor da devolução de produtos não bonificados | OPERACIONAL | — |
| VALORBNFTV1 | NUMBER(18,6) | Valor da devolução de produtos bonificados | OPERACIONAL | — |
| VALORCREDITODEV | NUMBER(18,6) | Valor do crédito criado na devolução | OPERACIONAL | — |
| CSTICMSNFAJUSTE | VARCHAR2(3) | Código de situação tributária de ICMS para nota do tipo ajuste | OPERACIONAL | — |
| CSTPISCOFINSNFAJUSTE | NUMBER(3,0) | Código de situação tributária de PIS/COFINS para nota do tipo ajuste | OPERACIONAL | — |
| DERRUBARCARGA | VARCHAR2(1) | Define se derrubou carga(Sim ou Não) | OPERACIONAL | — |
| ENTRADAINSERVIVEL | VARCHAR2(1) | Indica que a entrada é para produtos inserviveis | OPERACIONAL | — |
| VLTOTALFCPST | NUMBER(18,6) | Valor Total do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLTOTALFCPICMS | NUMBER(18,6) | Valor Total do Fundo de Combate a Pobreza ICMS | OPERACIONAL | — |
| RETORNOTV13 | VARCHAR2(1) | Gravar SIM neste campo se o parametro "Devolver Simples Remessa TV13/Totalidade", da filial que gerou a nota de devolução estiver igual a SIM. | OPERACIONAL | — |
| DEDUZIRSUFRAMADIFALIQ | VARCHAR2(1) | Deduzir Suframa Diferença de Alíquotas | OPERACIONAL | — |
| DEDUZIRDESONERORGAOPUB | VARCHAR2(1) | Deduzir ICMS desonerado NF Licitação Orgãos Públicos | OPERACIONAL | — |
| CONSIDERARSTGUIADIFPRECO | VARCHAR2(1) | Considerar ST Guia para calculo da diferença de preço entrada de mercadoria | OPERACIONAL | — |
| DEDUZIRICMSBASEPISCOFINS | VARCHAR2(1) | Deduzir valor do ICMS da base de cálculo do PIS/COFINS | OPERACIONAL | — |
| CODMUNINICTE | NUMBER(7,0) | Código do município de origem da prestação do serviço(Cte) | OPERACIONAL | — |
| CODMUNFIMCTE | NUMBER(7,0) | Código do município de destino da prestação do serviço(Cte) | OPERACIONAL | — |
| VERSAOLAYOUTNFE | VARCHAR2(5) | Versão do layout do arquivo na Sefaz | OPERACIONAL | — |
| CALCFRETEPORITEM | VARCHAR2(1) | Considera Frete FOB por Item | OPERACIONAL | — |
| OBSNFEFISCO | CLOB | Informações Adicionais de Interesse do Fisco | OPERACIONAL | — |
| PCT_ESTOQUE | VARCHAR2(1) | Gravar a efetivação da package de estoque | OPERACIONAL | — |
| PCT_CUSTO | VARCHAR2(1) | Gravar a efetivação do serviço de custo | OPERACIONAL | — |
| DETENTORREGESPECIAL | CHAR(1) | Detentor de Regime Especial | OPERACIONAL | — |
| PERCACRESCIMOCUSTOREAL | NUMBER(12,4) | Acréscimo no custo real entrada de mercadoria | OPERACIONAL | — |
| PERCACRESCIMOCUSTOFIN | NUMBER(12,4) | Acréscimo no custo financeiro entrada de mercadoria | OPERACIONAL | — |
| CUSTOZEROCUSCONTBONIFIC | VARCHAR2(1) | Considera custo contabil zero mercadoria bonificada | OPERACIONAL | — |
| CANCELARPRODUCAO | VARCHAR2(1) | CANCELAR PRODUÇÃO TINTOMÉTRICO | OPERACIONAL | — |
| DEDUZIRFCPICMSDOFCPST | VARCHAR2(1) | Deduzir o FCP ICMS do valor do FCP ST | OPERACIONAL | — |
| CONSIDERARPAUTAZEROSTGUIA | VARCHAR2(1) | Considerar pauta zero para cálculo do ST Guia | OPERACIONAL | — |
| CALCCREDICMSBASEREDUZIDA | VARCHAR2(1) | Utiliza crédito de ICMS sobre base reduzida | OPERACIONAL | — |
| CODSERVISS | VARCHAR2(4) | Código Serviço ISS | OPERACIONAL | — |
| REMESSACOMBENEFIC | VARCHAR2(1) | Retorno de remessa com Entrada de Beneficiamento | OPERACIONAL | — |
| CONSPOLITICATRIBUTNOTAH | VARCHAR2(1) | Considera o politica comercial e tributação da nota H na nota J | OPERACIONAL | — |
| CONTAEORDEMBONIFICADA | VARCHAR2(1) | Entrada de conta e ordem bonificada | OPERACIONAL | — |
| ENTRADACONSERTOGARANTIA | VARCHAR2(1) | Indica se a entrada é para conserto de garantia | OPERACIONAL | — |
| UTILIZAPRECOPERSNFIMP | VARCHAR2(1) | Define se útiliza o calculo personalizado para o preço do produto | OPERACIONAL | — |
| PRECOPERSNFIMP_AFRMM | VARCHAR2(1) | Define se o AFRMM vai ser considerado no preço do produto | OPERACIONAL | — |
| PRECOPERSNFIMP_FRETE | VARCHAR2(1) | Define se útiliza o calculo personalizado para o preço do produto | OPERACIONAL | — |
| QRCODE | VARCHAR2(1000) | QRCODE PARA NF-e/CT-e | OPERACIONAL | — |
| CROSSDOCKING | VARCHAR2(1) | Indica que é uma entada para crossdocking | OPERACIONAL | — |
| CODENDENTCLI | NUMBER(6,0) | Campo que informa o endereço de entrega utilizado na nota de saida | OPERACIONAL | — |
| VLCARGACTE | NUMBER(22,6) | Valor Carga Cte | OPERACIONAL | — |
| DTMANIFDEST | DATE | Data de manifestação do documento | OPERACIONAL | — |
| PERCREDBASEPISCOFINSFRETE | NUMBER(12,4) | Percentual de redução da base para o calculo pis/cofins Frete | OPERACIONAL | — |
| PCT_ESTOQUE_CANCELAMENTO | VARCHAR2(1) | Utilizou PKG Estoque para Cancelar | OPERACIONAL | — |
| PCT_CUSTO_CANCELAMENTO | VARCHAR2(1) | Utilizou PKG Custo para Cancelar | OPERACIONAL | — |
| PCT_RECALC_TRIBUT | VARCHAR2(1) | Gravar a efetivação do Recálculo de Tributação | OPERACIONAL | — |
| PCT_RECALC_PISCOFINS | VARCHAR2(1) | Gravar a efetivação do Recálculo de PisCofins | OPERACIONAL | — |
| ORIGEMCUSTOTRANSF | VARCHAR2(1) | Define a origem do custo tranferência | OPERACIONAL | — |
| CALCCREDFUNCEPCONT | VARCHAR2(1) | Calcular credito FUNCEP (FCP ICMS) Contabil | OPERACIONAL | — |
| CALCCREDFUNCEP | VARCHAR2(1) | Calcular credito FUNCEP (FCP ICMS) Gerencial | OPERACIONAL | — |
| NFBRINDE | VARCHAR2(1) | Nota de Brinde | OPERACIONAL | — |
| CODIGONUMERICOCHAVE | VARCHAR2(8) | Código númerico que compoem a chave | OPERACIONAL | — |
| TIPOIMPRESSAO | VARCHAR2(1) | Tipo de impressão (retrato ou paisagem) | OPERACIONAL | — |
| ZERARALIQICMSPRESUMIDO | VARCHAR2(1) | Zerar Alíquota ICMS PRESUMIDO para produto Bonificado | OPERACIONAL | — |
| DEDUZIRIPIBASEDIFALIQ | VARCHAR2(1) | Deduzir IPI da base Diferencial Alíquota | OPERACIONAL | — |
| CONSFRETEFOBBASEDIFALIQ | VARCHAR2(1) | Deduzir IPI da base Diferencial Alíquota | OPERACIONAL | — |
| DEDUZFUNCEPBASEPISCOFINS | VARCHAR2(1) | Deduzir valor do FUNCEP da Base de Cálculo do Pis/Cofins | OPERACIONAL | — |
| NUMEMPENHO | VARCHAR2(40) | Numero do Empenho | OPERACIONAL | — |
| ALIMENTAFUNDOMULTIFILIAL | VARCHAR2(1) | Campo que ira definir o momento de que o fundo multifilial sera alimentado | OPERACIONAL | — |
| CNPJINTERMEDIADOR | VARCHAR2(20) | CNPJ do Intermediador da Transação | OPERACIONAL | — |
| DESCINTERMEDIADOR | VARCHAR2(60) | Nome do usuário ou identificação do perfil do vendedor no site do intermediador | OPERACIONAL | — |
| APLICAVERBAREBCUSTO | VARCHAR2(1) | Indica se utiliza aplicação de verba para rebaixa de custo | OPERACIONAL | — |
| APLICVERBAREBCUSTO | VARCHAR2(1) | Campo para gravar o histórico do parâmetro da rotina 202. | OPERACIONAL | — |
| NFDEVOLMAISNEG | VARCHAR2(1) | Flag que marca se foi devolução oriunda do processo MAIS NEGOCIO | OPERACIONAL | — |
| SULFRAMA | VARCHAR2(15) | Inscrição estadual sulframa | OPERACIONAL | — |
| USAICMSENTPROD | VARCHAR2(1) | UTILIZA A TRIBUTACAO CADASTRADA NA 212 | OPERACIONAL | — |
| SOMAICMSDIFTOTIMP | VARCHAR2(1) | SOMA O ICMS DIFERIDO AO TOTAL NA IMPORTAÇÃO | OPERACIONAL | — |
| SOMAVLDENTRONFCUSTOCONTTV10 | VARCHAR2(1) | Define se será somado os valores dentro da nota, ao custocont ao realizar um TV10 ou TV 9 | OPERACIONAL | — |
| ORIGEMCUSTOCONTTRANSF | VARCHAR2(1) | Define a origem do custocont na tranferência | OPERACIONAL | — |
| SOMAVLFORANFCUSTOCONTTV10 | VARCHAR2(1) | Define se será somado os valores fora da nota, ao custocont ao realizar um TV10 ou TV 9 | OPERACIONAL | — |
| CODCONTASTGUIAENT | NUMBER(10,0) | Cod.Conta para gerar despesa do ST Guia | OPERACIONAL | — |
| CODCONTATFCPGUIAENT | NUMBER(10,0) | Cod.Conta para gerar despesa do FCP ST Guia | OPERACIONAL | — |
| CODPRACA | NUMBER(6,0) | Código da praça que é cadastrado na rotina 572 | OPERACIONAL | [PCPRACA](../core/PCPRACA.md) (lógica) |
| DEDUZICMSSTBCRSEMST | VARCHAR2(1) | Considera ICMS e ST BCR para calculo dos custos sem ST | OPERACIONAL | — |
| VOLTARESTOQUEFILIALVIRTUAL | VARCHAR2(1) | Indica se o  estoque irá retornar para filial de venda | OPERACIONAL | — |
| VOLTARESTOQUEFILIALRETIRA | VARCHAR2(1) | Indica se o estoque irá retornar para filial retira | OPERACIONAL | — |
| GERARC500ENERGIA | VARCHAR2(1) | Gerar C500 com modelo 55  Sped Contribuições rotina 1097 | OPERACIONAL | — |
| ZERARPISCOFINSIMPXML | VARCHAR2(1) | Zerar os valores do PIS e COFINS na importação de XML de produtos que são para consumo | OPERACIONAL | — |
| IDEXTERNOCOLETAENTREGA | VARCHAR2(40) | Index de integração | OPERACIONAL | — |
| DTULTALTOCOLETAENTREGA | DATE | Data Ultima Alto Coleta Eentrega | OPERACIONAL | — |
| DTENTGACOLETAENTREGA | DATE | Data Entrega Coleta Entrega | OPERACIONAL | — |
| SITUACAOCOLETAENTREGA | VARCHAR2(40) | SITUACAO COLETA ENTREGA | OPERACIONAL | — |
| REJEITADOSEFAZ | VARCHAR2(1) | Indica se o rejeição da NFe é Local ou da SEFAZ | OPERACIONAL | — |
| TIPOORGAOPUB | VARCHAR2(2) | Tipo do Órgão Público. Preencher com: 0=Nenhum; 1=União; 2=Estado; 3=Distrito Federal ou 4=Município (Rotinas 202 e 302) | OPERACIONAL | — |
| PERCREDORGAOPUB | NUMBER(12,4) | Percentual de redução da alíquota IBS, CBS e IS para Órgão Público (Rotinas 202 e 302) | OPERACIONAL | — |
| VLPISRETIDO | NUMBER(12,2) | Valor PIS Retido | OPERACIONAL | — |
| VLCOFINSRETIDO | NUMBER(12,2) | Valor COFINS Retido | OPERACIONAL | — |
| TIPOFATURAMENTONFSERVICO | VARCHAR2(1) | Tipo do faturamento NFs de Serviço | OPERACIONAL | — |
| FINALIDADENFSERVICO | VARCHAR2(1) | Finalidade NFs de Serviço | OPERACIONAL | — |
| CODMUNNFSERVICO | NUMBER(7,0) | Código do IBGE NFs de Serviço | OPERACIONAL | — |
| DEDUZIRCAPATAZIABASEII | VARCHAR2(1) | DEDUZIR CAPATAZIA DA BASE II | OPERACIONAL | — |
| DEDUZIRCAPATAZIABASEPISCOFINS | VARCHAR2(1) | DEDUZIR CAPATAZIA BASE PIS/COFINS | OPERACIONAL | — |
| DEDUZIRICMSDIFBASEICMSATECIP | VARCHAR2(1) | Deduzir ICMS Diferido da Base do ICMS Antecipado | OPERACIONAL | — |
| UTILIZATOTALPERSNFIMP | VARCHAR2(1) | Define se utiliza o cálculo personalizado para o valor total da nota de importação (tipo N). O valor total será gravado na movimentação conforme configuração destes parâmetros. | OPERACIONAL | — |
| VLTOTALPERSNFIMPDEDUCOES | VARCHAR2(1) | Define se o Vl. Deduções vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPFRETE | VARCHAR2(1) | Define se o Vl. Frete vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPSEGURO | VARCHAR2(1) | Define se o Vl. Seguro vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPCAPATAZIA | VARCHAR2(1) | Define se o Vl. Capatazia vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPSISCOMEX | VARCHAR2(1) | Define se o Vl. Siscomex vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPDESPADUAN | VARCHAR2(1) | Define se o Vl. Despesas Aduaneiras vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPAFRMM | VARCHAR2(1) | Define se o Vl. AFRMM vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPANTIDAMPING | VARCHAR2(1) | Define se o Vl. Antidamping vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPACRESCIMOS | VARCHAR2(1) | Define se o Vl. Acréscimos vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPII | VARCHAR2(1) | Define se o Vl. II vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPIPI | VARCHAR2(1) | Define se o Vl. IPI vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPICMS | VARCHAR2(1) | Define se o Vl. ICMS vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPST | VARCHAR2(1) | Define se o Vl. ST vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPCREDPIS | VARCHAR2(1) | Define se o Vl. Crédito de PIS vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPCREDCOFINS | VARCHAR2(1) | Define se o Vl. Crédito de COFINS vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPFECOPICMS | VARCHAR2(1) | Define se o Vl. Fecop ICMS vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLTOTALPERSNFIMPFECOPST | VARCHAR2(1) | Define se o Vl. Fecop ST vai ser considerado no cálculo do valor total em notas de importação (tipo N) | OPERACIONAL | — |
| VLFRETENACIONAL | NUMBER(12,2) | Valor do Frente em Território Nacional | OPERACIONAL | — |
| VLSEGURONACIONAL | NUMBER(12,2) | Valor do Seguro em Território Nacional | OPERACIONAL | — |
| INFFRETESEGURONOTAN | VARCHAR2(1) | Informar Frete ou Seguro Nacional na Nota de Nacionalização | OPERACIONAL | — |
| DEDUZIRCBSCUSTOREAL | VARCHAR2(1) | DEDUZIR CBS PARA CALCULO DO CUSTOREAL | OPERACIONAL | — |
| DEDUZIRCBSCUSTOCONT | VARCHAR2(1) | DEDUZIR CBS PARA CALCULO DO CUSTOCONT | OPERACIONAL | — |
| DEDUZIRCBSCUSTOREP | VARCHAR2(1) | DEDUZIR CBS PARA CALCULO DO CUSTOREP | OPERACIONAL | — |
| DEDUZIRCBSCUSTOFIN | VARCHAR2(1) | DEDUZIR CBS PARA CALCULO DO CUSTOFIN | OPERACIONAL | — |
| DEDUZIRCBSCUSTOREALSEMST | VARCHAR2(1) | DEDUZIR CBS PARA CALCULO DO CUSTOREALSEMST | OPERACIONAL | — |
| DEDUZIRCBSCUSTOFINSEMST | VARCHAR2(1) | DEDUZIR CBS PARA CALCULO DO CUSTOFINSEMST | OPERACIONAL | — |
| DEDUZIRCBSCUSTOREALLIQ | VARCHAR2(1) | DEDUZIR CBS PARA CALCULO DO CUSTOREALLIQ | OPERACIONAL | — |
| DEDUZIRCBSCUSTOFISCAL | VARCHAR2(1) | DEDUZIR CBS PARA CALCULO DO CUSTOFISCAL | OPERACIONAL | — |
| DEDUZIRIBSCUSTOREAL | VARCHAR2(1) | DEDUZIR IBS PARA CALCULO DO CUSTOREAL | OPERACIONAL | — |
| DEDUZIRIBSCUSTOCONT | VARCHAR2(1) | DEDUZIR IBS PARA CALCULO DO CUSTOCONT | OPERACIONAL | — |
| DEDUZIRIBSCUSTOREP | VARCHAR2(1) | DEDUZIR IBS PARA CALCULO DO CUSTOREP | OPERACIONAL | — |
| DEDUZIRIBSCUSTOFIN | VARCHAR2(1) | DEDUZIR IBS PARA CALCULO DO CUSTOFIN | OPERACIONAL | — |
| DEDUZIRIBSCUSTOREALSEMST | VARCHAR2(1) | DEDUZIR IBS PARA CALCULO DO CUSTOREALSEMST | OPERACIONAL | — |
| DEDUZIRIBSCUSTOFINSEMST | VARCHAR2(1) | DEDUZIR IBS PARA CALCULO DO CUSTOFINSEMST | OPERACIONAL | — |
| DEDUZIRIBSCUSTOREALLIQ | VARCHAR2(1) | DEDUZIR IBS PARA CALCULO DO CUSTOREALLIQ | OPERACIONAL | — |
| DEDUZIRIBSCUSTOFISCAL | VARCHAR2(1) | DEDUZIR IBS PARA CALCULO DO CUSTOFISCAL | OPERACIONAL | — |
| DEDUZIRISCUSTOREAL | VARCHAR2(1) | DEDUZIR IS PARA CALCULO DO CUSTOREAL | OPERACIONAL | — |
| DEDUZIRISCUSTOCONT | VARCHAR2(1) | DEDUZIR IS PARA CALCULO DO CUSTOCONT | OPERACIONAL | — |
| DEDUZIRISCUSTOREP | VARCHAR2(1) | DEDUZIR IS PARA CALCULO DO CUSTOREP | OPERACIONAL | — |
| DEDUZIRISCUSTOFIN | VARCHAR2(1) | DEDUZIR IS PARA CALCULO DO CUSTOFIN | OPERACIONAL | — |
| DEDUZIRISCUSTOREALSEMST | VARCHAR2(1) | DEDUZIR IS PARA CALCULO DO CUSTOREALSEMST | OPERACIONAL | — |
| DEDUZIRISCUSTOFINSEMST | VARCHAR2(1) | DEDUZIR IS PARA CALCULO DO CUSTOFINSEMST | OPERACIONAL | — |
| DEDUZIRISCUSTOREALLIQ | VARCHAR2(1) | DEDUZIR IS PARA CALCULO DO CUSTOREALLIQ | OPERACIONAL | — |
| DEDUZIRISCUSTOFISCAL | VARCHAR2(1) | DEDUZIR IS PARA CALCULO DO CUSTOFISCAL | OPERACIONAL | — |
| VLTOTALBASEIS | NUMBER(18,6) | Total da base de cálculo do imposto seletivo | OPERACIONAL | — |
| VLTOTALIS | NUMBER(18,6) | Total do imposto seletivo | OPERACIONAL | — |
| SOMATOTALNF_IS | VARCHAR2(1) | Define se irá somar o valor do IS no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| TPENTEGOV | VARCHAR2(1) | Tipo de ente governamental | OPERACIONAL | — |
| PREDUTOR | NUMBER(7,4) | Percentual de redução de alíquota em compra governamental | OPERACIONAL | — |
| VLIBSMUN | NUMBER(15,2) | Valor total do IBS do Município | OPERACIONAL | — |
| VLIBSUF | NUMBER(15,2) | Valor total do IBS da UF | OPERACIONAL | — |
| VLCBS | NUMBER(15,2) | Valor total da CBS | OPERACIONAL | — |
| VLIBS | NUMBER(15,2) | Valor imposto ibs geral | OPERACIONAL | — |
| TIPONOTACREDDEB | VARCHAR2(2) | Destaque para tipo de Nota Débito e Crédito | OPERACIONAL | — |
| VLTOTALIBS | NUMBER(15,2) | Valor total de IBS | OPERACIONAL | — |
| VLTOTALCBS | NUMBER(15,2) | Valor total de CBS | OPERACIONAL | — |
| VBCICBSCBS | NUMBER(15,2) | Valor total da BC do IBS e da CBS | OPERACIONAL | — |
| VBCIBSCBS | NUMBER(13,2) | Valor total da BC do IBS e da CBS | OPERACIONAL | — |
| TPOPERGOV | NUMBER(1,0) | Tipo de operação com o ente governamental | OPERACIONAL | — |
| NFCREDITO | VARCHAR2(1) | Nota de crédito | OPERACIONAL | — |
| TIPONFCREDITO | VARCHAR2(2) | Tipo NF Crédito | OPERACIONAL | — |
| SOMAICMSTV10 | VARCHAR2(1) | Somar o valor do ICMS no custo do produto na entrada TV10 | OPERACIONAL | — |
| TRANSFTV10 | VARCHAR2(1) | EXIBE SE A ENTRADA É UMA TRANSFERÊNCIA TV10 | OPERACIONAL | — |
| ENTRADAREMESSAFULFILLMENT | VARCHAR2(1) | Identifica se a nota pertence a uma remessa fulfillment | OPERACIONAL | — |
| ESTORNODECREDITO | VARCHAR2(1) | Indica estorno Créditos IBS/CBS | OPERACIONAL | — |
| PAGCHEQUEMORADIA | VARCHAR2(1) | Define se a devolução foi oriunda de NFe usando pagamento usando cheque moradia | OPERACIONAL | — |
| CONSACRCUSTOCONTIMP | VARCHAR2(1) | Considerar Acréscimo Custo no custo médio contábil na importação | OPERACIONAL | — |
| NUMNOTASERVICO | VARCHAR2(60) | Nº Nota Fiscal de Serviço | OPERACIONAL | — |
| CHAVENFSE | VARCHAR2(60) | Chave Nota Fiscal de Serviço | OPERACIONAL | — |
| NUMREGEXP | NUMBER(12,0) | Número do Registro de Exportação | OPERACIONAL | — |
| ISUFEMIT | VARCHAR2(15) | Inscrição SUFRAMA do Emitente | OPERACIONAL | — |
| IMPXML | VARCHAR2(1) | Indica se NFe foi gerada a partir de importação direta de um arquivo XML. | OPERACIONAL | — |
| VERSAODOCFISCAL | VARCHAR2(30) | Versão do DocFiscal | OPERACIONAL | — |
| DTINICIOPROCNFE | DATE | Data e hora de início do processamento da NF-e. | OPERACIONAL | — |
| DTFIMPROCNFE | DATE | Data e hora de fim do processamento da NF-e. | OPERACIONAL | — |
| DEDUZIRSTBCRTV10 | VARCHAR2(1) | Deduzir ICMS e ST BCR (Retido Anteriormente) na entrada TV10 - Gravação no momento do lançamento da nota. | OPERACIONAL | — |
| CONSCREDREDUTORCUSTOBNF | VARCHAR2(1) | Considera crédito de impostos como redutor de custo em entradas bonificadas | OPERACIONAL | — |
| ENTBRINDEBNFSEMVERBA | VARCHAR2(1) | Ntrada bonificada de brinde sem verba vinculada (S/N) - Preenchido do pedido no momento da entrada | OPERACIONAL | — |
| ENTBRINDEBNFSEMVERBA_202 | VARCHAR2(1) | Configuração do fornecedor (Rot. 202) no momento da geração da entrada - brinde em BNF sem verba vinculada | OPERACIONAL | — |
| ENTBRINDEBNFSEMVERBA_220 | VARCHAR2(1) | Configuração do pedido (Rot. 220) no momento da geração da entrada - brinde em BNF sem verba vinculada | OPERACIONAL | — |
| CON_REBAIXACUSTOCONT_ENTNORMAL | VARCHAR2(1) | Define se a bonificação em dinheiro deve reduzir o custo contábil/fiscal na entrada normal. O valor é copiado do pedido para preservar a configuração vigente na sua criação. | OPERACIONAL | — |
| CONTROLASALDONFCOMP | VARCHAR2(1) | Coluna de log para gravar o valor do parametro CONTROLASALDONFCOMP na hora de gravar a PCNFENT | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Notas não canceladas:** verifique `NVL(E.OBS, 'X') <> 'NF CANCELADA'` além de `M.DTCANCEL IS NULL` na `PCMOV`.
- **Devoluções de venda (para abater do faturamento):**
  - Ligação com os itens e com a nota de saída original:
    ```sql
    FROM PCNFENT E
    JOIN PCESTCOM EC ON E.NUMTRANSENT = EC.NUMTRANSENT
    JOIN PCMOV M ON EC.NUMTRANSENT = M.NUMTRANSENT
    LEFT JOIN PCNFSAID S ON EC.NUMTRANSVENDA = S.NUMTRANSVENDA
    ```
  - Filtros padrão de devolução de cliente:
    ```sql
    WHERE M.CODOPER = 'ED'
      AND M.DTCANCEL IS NULL
      AND E.TIPODESCARGA IN ('6', '7', 'T')
      AND NVL(E.CODFISCAL, 0) IN (131, 132, 231, 232, 199, 299)
      AND NVL(E.TIPOMOVGARANTIA, -1) = -1
      AND NVL(E.OBS, 'X') <> 'NF CANCELADA'
    ```

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
