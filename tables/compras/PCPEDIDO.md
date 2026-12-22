# 📊 Tabela: PCPEDIDO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(6,0) | Numero do pedido. | CHAVE PRIMÁRIA (PK) | [PCPEDC](../vendas/PCPEDC.md) (lógica) |
| DTEMISSAO | DATE | Data de emissao do pedido. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Codigo do fornecedor. | OPERACIONAL | [PCFORNEC](../core/PCFORNEC.md) (lógica) |
| VLTOTAL | NUMBER(12,2) | Valor total do pedido. | OPERACIONAL | — |
| DTPREVENT | DATE | Data de previsao de entrada. | OPERACIONAL | — |
| OBS | VARCHAR2(100) | Observacao linha 1. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial. | OPERACIONAL | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| TRANSPORTE | VARCHAR2(28) | Nome da transportadora. | OPERACIONAL | — |
| FRETE | VARCHAR2(1) | Tipo de frete. | OPERACIONAL | — |
| VLENTREGUE | NUMBER(12,2) | Valor entregue. | OPERACIONAL | — |
| OBS2 | VARCHAR2(100) | Observacao linha 2. | OPERACIONAL | — |
| OBS3 | VARCHAR2(100) | Observacao linha 3. | OPERACIONAL | — |
| VLVERBA | NUMBER(14,2) | Valor da verba. | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Codigo do comprador. | OPERACIONAL | — |
| ENTANTECIP | VARCHAR2(1) | Permite entrada antes da data de previsao de entrada. | OPERACIONAL | — |
| TIPOBONIFIC | VARCHAR2(2) | Tipo do pedido: Normal, bonificado, consignado, consumo proprio. | OPERACIONAL | — |
| VLPRODUTO | NUMBER(14,2) | Valor do produto. | OPERACIONAL | — |
| REBAIXARPR | VARCHAR2(1) | Se deve rebaixar o preco. | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Codigo da conta. | OPERACIONAL | [PCCONTA](../financeiro/PCCONTA.md) (lógica) |
| NUMBONIFIC | NUMBER(8,0) | Não utilizado. | OPERACIONAL | — |
| CODPLPAG | NUMBER(6,0) | Codigo do plano de pagamento rotina 256. | OPERACIONAL | [PCPLPAG](../core/PCPLPAG.md) (lógica) |
| TIPOVENC | VARCHAR2(1) | Tipo de vencimento (Faturamento, Embarque, Entrega, Emissao Pedido, Dia Fixo, Bonificado). | OPERACIONAL | — |
| DTFATUR | DATE | Data do faturamento. | OPERACIONAL | — |
| DTEMBARQUE | DATE | Data de embarque | OPERACIONAL | — |
| VLFRETE | NUMBER(12,2) | Valor do frete CIF. | OPERACIONAL | — |
| PRAZO1 | NUMBER(4,0) | Nao utilizado(Descontinuado). | OPERACIONAL | — |
| PRAZO2 | NUMBER(4,0) | Nao utilizado(Descontinuado). | OPERACIONAL | — |
| PRAZO3 | NUMBER(4,0) | Nao utilizado(Descontinuado). | OPERACIONAL | — |
| PRAZO4 | NUMBER(4,0) | Nao utilizado(Descontinuado). | OPERACIONAL | — |
| PRAZO5 | NUMBER(4,0) | Nao utilizado(Descontinuado). | OPERACIONAL | — |
| PRAZO6 | NUMBER(4,0) | Nao utilizado(Descontinuado). | OPERACIONAL | — |
| OBS4 | VARCHAR2(100) | Observacao linha 4. | OPERACIONAL | — |
| OBS5 | VARCHAR2(100) | Observacao linha 5. | OPERACIONAL | — |
| OBS6 | VARCHAR2(100) | Observacao linha 6. | OPERACIONAL | — |
| OBS7 | VARCHAR2(100) | Observacao linha 7. | OPERACIONAL | — |
| NUMVERBA | NUMBER(8,0) | Numero da verba em Mercadoria. | OPERACIONAL | — |
| NUMVERBABONIFIC | NUMBER(8,0) | Numero da verba em Mercadoria pedido bonificado. | OPERACIONAL | — |
| CALCIPICOMDESC | VARCHAR2(1) | Considera desconto para calculo do IPI. | OPERACIONAL | — |
| NUMVERBADIN | NUMBER(8,0) | Numero da verba em dinheiro. | OPERACIONAL | — |
| NUMNEGOCIACAO | NUMBER(12,0) | Numero da negociacao. | OPERACIONAL | — |
| PALETIZADO | VARCHAR2(1) | Tipo da carga paletizada. | OPERACIONAL | — |
| CALCIPICOMFRETENF | VARCHAR2(1) | Considera frete CIF para calculo do IPI. | OPERACIONAL | — |
| TIPOEMBALAGEMPEDIDO | VARCHAR2(1) | Tipo de embalagem: Master ou Venda. | OPERACIONAL | — |
| APLICAPERCFRETECAB | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCFRETE | NUMBER(7,4) | Porcentagem do frete CIF no pedido. | OPERACIONAL | — |
| DEDUZIRSUFRAMACALCCREDICM | VARCHAR2(1) | Deduzir SUFRAMA credito ICMS. | OPERACIONAL | — |
| CODFUNCLIBERA | NUMBER(8,0) | Codigo do funcionario que liberou o pedido (rotina 215). | OPERACIONAL | — |
| DTLIBERA | DATE | Data da liberacao do pedido utilizado na rotina 215. | OPERACIONAL | — |
| HORALIBERA | VARCHAR2(2) | Hora da liberacao do pedido utilizado na rotina 215. | OPERACIONAL | — |
| MINUTOLIBERA | VARCHAR2(2) | Minuto da liberacao utilizado na rotina 215. | OPERACIONAL | — |
| DEDUZIRSUFRAMACALCCREDPIS | VARCHAR2(1) | Deduzir SUFRAMA credito PIS/COFINS. | OPERACIONAL | — |
| UTILIZAOUTRASDESPCALCICMS | VARCHAR2(1) | Considera Outras despesas e Seguro para calculo do ICMS. | OPERACIONAL | — |
| CALCSUFRAMASOBREPLIQUIDO | VARCHAR2(1) | Deduzir descontos para calcular SUFRAMA. | OPERACIONAL | — |
| DEDUZIRSUFRAMABCSTALIQ1 | VARCHAR2(1) | Deduzir SUFRAMA BC ST aliquota interna. | OPERACIONAL | — |
| ALTERAPERCPRESUMIDO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| SOMAFRETEFOBNOSTFORANF | VARCHAR2(1) | Soma frete FOB no ST guia. | OPERACIONAL | — |
| CALCULAPISCOFINSCOMIPI | VARCHAR2(1) | Incluir IPI para calcular PIS/COFINS. | OPERACIONAL | — |
| DATAENVIOEDI | DATE | Data de envio EDI (rotina 2425). | OPERACIONAL | — |
| CODFUNCENVIOEDI | NUMBER(8,0) | Codigo do funcionario que enviou arquivo EDI (rotina 2425). | OPERACIONAL | — |
| INCPRODUTOMAISDEUMAVEZ | VARCHAR2(1) | Incluir o mesmo produto mais de uma vez. | OPERACIONAL | — |
| APLICAPERCDESCCOMCAB | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODFUNCINCLUSAO | NUMBER(8,0) | Codigo do funcionario da inclusao. | OPERACIONAL | — |
| CODFUNCALTERACAO | NUMBER(8,0) | Codigo do funcionario da alteracao. | OPERACIONAL | — |
| UTILIZAFRETECALCICMS | VARCHAR2(1) | Considera frete CIF para calculo do ICMS. | OPERACIONAL | — |
| NFIMPORTACAO | CHAR(1) | Numero da nota fiscal de importacao (rotina 3002). | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numero de transacao de venda. | OPERACIONAL | [PCNFSAID](../vendas/PCNFSAID.md) (lógica) |
| UTILIZAOUTRASDESPCALCIPI | VARCHAR2(1) | Utilizado na rotina 209 e 1301, caso o valor seja igual a "S" será utilizado o valor de outras despesas para cálculo de IPI. | OPERACIONAL | — |
| VLVERBAOUTRAS | NUMBER(12,2) | Valor de outras verbas. | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Codigo do funcionario. | OPERACIONAL | — |
| NUMVERBAOUTRAS | NUMBER(8,0) | Numero de outras verbas. | OPERACIONAL | — |
| UTILIZADESCCALCST | VARCHAR2(1) | Esse campo será utilizada pelas rotinas de pedido de compra, fornecedor e entrada de mercadoria quando esse campo possuir o valor igual a [S] os descontos comerciais serão utilizados Substituição Tributária (ST). | OPERACIONAL | — |
| IMPORTACAO | VARCHAR2(1) | Se o pedido foi importado (modulo 25). | OPERACIONAL | — |
| UTILIZADESCCALCICMS | VARCHAR2(1) | Esse campo será utilizada pelas rotinas de pedido de compra, fornecedor e entrada de mercadoria quando esse campo possuir o valor igual a [S] os descontos comerciais serão utilizados ICMS. | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Se o pedido ja foi exportado (modulo 25). | OPERACIONAL | — |
| CONSIPICALCBASEST | VARCHAR2(1) | Considera IPI para calculo da base ST. | OPERACIONAL | — |
| CONSIPICALCBASECREPRES | VARCHAR2(1) | Considera IPI para calculo da base de credito presumido. | OPERACIONAL | — |
| INCLUIRFRETECUSTOCPAGAR | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODMOEDA | NUMBER(6,0) | Codigo da moeda utilizada para digitar pedido de compra. | OPERACIONAL | [PCMOEDA](../core/PCMOEDA.md) (lógica) |
| COTACAO | NUMBER(18,6) | Valor da cotação escolhida para digitação do pedido de compra. | OPERACIONAL | — |
| EREABASTECIMENTO | VARCHAR2(1) | Indica se é de reabastecimento. | OPERACIONAL | — |
| CODPARCELA | NUMBER(6,0) | Código da Parcela. | OPERACIONAL | — |
| TIPODESCARGA | VARCHAR2(1) | Tipo do pedido (descarga). Se informado, será validado na entrada de mercadoria. | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | . \|Campo do tipo caracter, de tamanho 48. | OPERACIONAL | — |
| FUNCLANC | VARCHAR2(30) | . \|Campo do tipo caracter, de tamanho 30. | OPERACIONAL | — |
| DATALANC | DATE | . \|Campo do tipo data, com valor default SYSDATE\n\n. | OPERACIONAL | — |
| CALCIPICOMFRETEFOB | VARCHAR2(1) | Considera frete FOB para calculo do IPI. | OPERACIONAL | — |
| DTCOTACAO | DATE | Campo para armazenar a data da cotação do pedido de compra. | OPERACIONAL | — |
| TIPOFRETEFOB | VARCHAR2(2) | Indica o tipo do frete FOB. | OPERACIONAL | — |
| USAPERCICMSNAALIQEXTST | VARCHAR2(1) | Considera frete FOB para o calculo do ICMS antecipado. | OPERACIONAL | — |
| CONSFRETEFOBCALCICMSANTECIP | VARCHAR2(1) | Considera frete FOB para o calculo do ICMS antecipado. | OPERACIONAL | — |
| CODFORNECSTGUIA | NUMBER(6,0) | Indica o código fornecedor ST guia. | OPERACIONAL | — |
| ISENTOST | VARCHAR2(1) | Indica o fornecedor isento de ST. | OPERACIONAL | — |
| CODFORNECOUTRASDESP | NUMBER(6,0) | Indica o código do fornecedor de outras despesas. | OPERACIONAL | — |
| AUTOMATICO | VARCHAR2(1) | Indica se o pedido e automatico. | OPERACIONAL | — |
| UTILIZAICMSDIFZERADO | VARCHAR2(1) | Indica se utiliza ICMS diferido com alíquota zero. | OPERACIONAL | — |
| CALCSTGUIAALIQEXT | VARCHAR2(1) | Calcula ST guia alíquota externa. | OPERACIONAL | — |
| CALCPISCOFINSBASERED | VARCHAR2(1) | Indica o código da transportadora. | OPERACIONAL | — |
| CODFORNECFRETE | NUMBER(8,0) | Indica o código da transportadora. | OPERACIONAL | — |
| CALCULARIPIPESOLIQ | VARCHAR2(1) | Calcula IPI com base no peso líquido. | OPERACIONAL | — |
| CODPARCELASTGUIA | NUMBER(6,0) | Indica o código parcela ST guia. | OPERACIONAL | — |
| CODFILIALPRINC | VARCHAR2(2) | Número da filial principal pedido de compra. | OPERACIONAL | — |
| NUMPEDPRINC | NUMBER(10,0) | Número do pedido de compra principal. | OPERACIONAL | — |
| UTILIZAOUTDESPCALCSUFRAMA | VARCHAR2(1) | Utiliza outras despesa para calculo do desconto SUFRAMA. | OPERACIONAL | — |
| CONSSTNFPISCOFINS | VARCHAR2(1) | Considerar o ST Nota fiscal no PIS/COFINS. | OPERACIONAL | — |
| NUMTRANSENTN | NUMBER(10,0) | Número de transação tipo N | OPERACIONAL | — |
| CODVIA | NUMBER(10,0) | Código da via de transporte. | OPERACIONAL | — |
| CODFORNECRCA | NUMBER(6,0) | Código do representante comercial;. | OPERACIONAL | — |
| CODFORNECIMPORT | NUMBER(6,0) | Código do Fornecedor do tipo importador. | OPERACIONAL | — |
| CODFORNECFABRIC | NUMBER(6,0) | Código do Fornecedor do tipo fabricante. | OPERACIONAL | — |
| CODFORNECPROD | NUMBER(6,0) | Código do Fornecedor do tipo produtor. | OPERACIONAL | — |
| CODPAISORIGEM | NUMBER(6,0) | Código do país de origem. | OPERACIONAL | — |
| CODPAISPROC | NUMBER(6,0) | Código do país de procedência. | OPERACIONAL | — |
| CODPAISAQUISICAO | NUMBER(6,0) | Código do país de aquisição. | OPERACIONAL | — |
| INCOTERM | VARCHAR2(5) | Sigla Incoterm. | OPERACIONAL | — |
| ORCAMENTO | VARCHAR2(2) | valores possíveis "S" quando for um Pedido máster de importação; "N" quando não for; VALOR DEFAULT "N". | OPERACIONAL | — |
| IDPEDIDOMASTER | VARCHAR2(20) | Identificação Pedido Máster. | OPERACIONAL | — |
| PERCADIANTAMENTO | NUMBER(18,10) | Percentual sobre o valor total da compra que vai ser pago de modo antecipado. | OPERACIONAL | — |
| PERCAVISTA | NUMBER(18,10) | Percentual sobre o valor total da compra que vai ser pago de modo à vista. | OPERACIONAL | — |
| PERCAPRAZO | NUMBER(18,10) | Percentual sobre o valor total da compra que vai ser pago de modo a prazo. | OPERACIONAL | — |
| DTVENC | DATE | Data de vencimento da parte que vai ser paga a vista. | OPERACIONAL | — |
| CONFIRMADO | VARCHAR2(1) | Define se o pedido foi confirmado pelo fornecedor após a digitação web dos preços da cotação utilizada. | OPERACIONAL | — |
| CODTRANSITARIO | NUMBER(6,0) | Código do fornecedor do tipo Transitário. | OPERACIONAL | — |
| CODDESPACHANTE | NUMBER(6,0) | Código do fornecedor do tipo Despachante. | OPERACIONAL | — |
| CODSEGURADORA | NUMBER(6,0) | Código do fornecedor do tipo Seguradora. | OPERACIONAL | — |
| DTNACIONALIZACAO | DATE | Data de nacionalização efetiva da mercadoria. | OPERACIONAL | — |
| DTPREVEMBARQUE | DATE | Data de previsão de embarque | OPERACIONAL | — |
| DTPREVCHEGADA | DATE | Data de previsão chegada | OPERACIONAL | — |
| DTCHEGADA | DATE | Data de chegada | OPERACIONAL | — |
| LOCALEMBARQUE | VARCHAR2(200) | Local de embarque | OPERACIONAL | — |
| DTCOMPROVIMPORT | DATE | Data de emissão do comprovante de importação | OPERACIONAL | — |
| DTEMISSAOCONHECEMBARQ | DATE | Data de emissão do conhecimento de embarque | OPERACIONAL | — |
| NUMCONHECEMBARQ | VARCHAR2(20) | Número do conhecimento de embarque | OPERACIONAL | — |
| DTLEMISSAOLICENCAIMPORT | DATE | Data de emissão da licença de importação | OPERACIONAL | — |
| NUMLICENCAIMPORT | VARCHAR2(20) | Número da licença de importação | OPERACIONAL | — |
| DTVENCLICENCAIMPORT | DATE | Data de vencimento da licença de importação | OPERACIONAL | — |
| DTEMISSAOINVOCE | DATE | Data de emissão da fatura comercial. | OPERACIONAL | — |
| NUMINVOCE | VARCHAR2(20) | Número da fatura comercial | OPERACIONAL | — |
| CANALCONFERENCIA | NUMBER(2,0) | Canal de conferência da receita | OPERACIONAL | — |
| DTEMISSAODOCIMPORT | DATE | Data do documento de importação | OPERACIONAL | — |
| NUMDOCIMPORT | VARCHAR2(20) | Número do documento de importação | OPERACIONAL | — |
| CODPORTOCHEGADA | NUMBER(10,0) | Código do porto de chegada | OPERACIONAL | — |
| DTPREVNACIONALIZACAO | DATE | Data prevista para nacionalização | OPERACIONAL | — |
| CODPORTONACIONALIZACAO | NUMBER(10,0) | Código do porto de nacionalização | OPERACIONAL | — |
| CODTERMINALPORTUARIO | NUMBER(10,0) | Código do terminal portuário | OPERACIONAL | — |
| DTEMISSAOPASTA | DATE | Data de emissão da pasta/ processo | OPERACIONAL | — |
| NUMPASTA | VARCHAR2(20) | Número da pasta/processo | OPERACIONAL | — |
| IDCONTROLEEMBARQUE | VARCHAR2(20) | Identificação do controle de embarque | OPERACIONAL | — |
| CALCDESPFINPRAZOPGTO | VARCHAR2(1) | Calcular vendor por prazo de pagamento | OPERACIONAL | — |
| USAOUTRASDESPSEGUROPISCOFINS | VARCHAR2(1) | Somar outras despesas e seguros na base PIS/COFINS | OPERACIONAL | — |
| USACREDPISCOFINSENTBONIFIC | VARCHAR2(1) | Apresenta se o pedido utiliza crédito PIS/COFINS em entrada bonificada | OPERACIONAL | — |
| DTPREVPRIMEMBARQUE | DATE | Data de previsão do primeiro embarque. | OPERACIONAL | — |
| DTFECHACE | DATE | Data de fechamento do controle de embarque. | OPERACIONAL | — |
| OCORRENCIAS | CLOB | Texto geral registros de ocorrências | OPERACIONAL | — |
| MEIOTRANSPORTE | VARCHAR2(100) | Nome do meio de transporte | OPERACIONAL | — |
| DTPREVENTRADAESTOQUE | DATE | Data de previsão de entrada no estoque.. | OPERACIONAL | — |
| DTENTRADAESTOQUE | DATE | Data de entrada efetiva no estoque. | OPERACIONAL | — |
| CODPLPAGAVISTA | NUMBER(6,0) | Código do plano de pagamento para modalidade à vista. | OPERACIONAL | — |
| CODPLPAGADIANT | NUMBER(6,0) | Código do plano de pagamento para modalidade adiantamento. | OPERACIONAL | — |
| CONSMAIORICMSVLPAUTA | VARCHAR2(1) | Calcula ICMS sobre Vl.Pauta maior valor(Importação). | OPERACIONAL | — |
| DEDFRETECIFCREDPRESICMS | VARCHAR2(1) | Considera frete FOB no calculo da base PIS/COFINS | OPERACIONAL | — |
| TIPOVERBAOUTRAS | VARCHAR2(1) | Tipo de pagamento da verba outras | OPERACIONAL | — |
| COTACAOAVISTA | NUMBER(14,6) | Cotação da moeda estrangeira para pagamento a vista | OPERACIONAL | — |
| CODMOEDAAVISTA | NUMBER(6,0) | Código de moeda estrangeira para pagamento a vista | OPERACIONAL | — |
| DTCOTACAOAVISTA | DATE | Data da cotação da moeda estrangeira | OPERACIONAL | — |
| COTACAOPREVISTA | NUMBER(14,6) | Cotação prevista no momento da entrada | OPERACIONAL | — |
| CODMOEDACUSTO | NUMBER(6,0) | Código Moeda Estrangeira | OPERACIONAL | — |
| COTACAOCUSTO | NUMBER(16,6) | Cotação Moeda Estrangeira | OPERACIONAL | — |
| DTCOTACAOCUSTO | DATE | Data Cotação Moeda Estrangeira | OPERACIONAL | — |
| CODPORTOORIGEM | NUMBER(10,0) | Porto de origem de embarque | OPERACIONAL | — |
| CODCLIDEST | NUMBER(6,0) | Cliente destino do pedido | OPERACIONAL | — |
| CODFORNECNOTIF | NUMBER(6,0) | Fornecedor a ser notificado do embarque | OPERACIONAL | — |
| DOCIMPORTACAO | VARCHAR2(500) | Lista de documentos solicitados para embarque | OPERACIONAL | — |
| MODALIDADEPGTO | VARCHAR2(100) | Modalidade de pagamento | OPERACIONAL | — |
| GERACPPREV | VARCHAR2(1) | DEVE GERAR CONTAS A PAGAR PREVISTO | OPERACIONAL | — |
| UTILIZAIPICALCICMS | VARCHAR2(1) | Utiliza IPI no calculo de ICMS | OPERACIONAL | — |
| USADRAWBACK | VARCHAR2(1) | PIS/COFINS DrawBack | OPERACIONAL | — |
| MODALIDADEPGTOADIANT | VARCHAR2(100) | Descrição da modalidade de pagamento adiantamento | OPERACIONAL | — |
| MODALIDADEPGTOPRAZO | VARCHAR2(100) | Descrição da modalidade de pagamento a prazo | OPERACIONAL | — |
| NUMBONUS | NUMBER(6,0) | Numero do Bonus | OPERACIONAL | [PCBONUSC](PCBONUSC.md) (lógica) |
| DTEXPEDI | DATE | Data de Exportação para EDI | OPERACIONAL | — |
| CODDESPACHANTE2 | NUMBER(6,0) | Códido de fornecedor despachante Courier | OPERACIONAL | — |
| AVALIACAOVENDA | VARCHAR2(2) | Período de Avaliação de venda para calculo da sugestão de compra | OPERACIONAL | — |
| DIASAVALIACAOVENDA | NUMBER(4,0) | Período de Avaliação de venda para calculo da sugestão de compra | OPERACIONAL | — |
| NUMPROFORMA | VARCHAR2(20) | Número Proforma. | OPERACIONAL | — |
| CONSSTGUIAPISCOFINS | VARCHAR2(1) | Considera ST Guia Base do PISCOFINS. | OPERACIONAL | — |
| CODEDITAL | NUMBER(9,0) | Código do edital | OPERACIONAL | — |
| GERAPEDBONIFIC | VARCHAR2(1) | Gera Pedido Bonificado Automático | OPERACIONAL | — |
| DTLI | DATE | Data LI | OPERACIONAL | — |
| DTDIFLI | DATE | Data diferimento da LI | OPERACIONAL | — |
| DTENVIODESPACHANTE | DATE | Data de envio de documentos ao despachante | OPERACIONAL | — |
| DTZONASECUNDARIA | DATE | Data da chegada na zona secundária | OPERACIONAL | — |
| DTVISTORIAORGAOANUENTE | DATE | Data da vistoria do órgão anuente | OPERACIONAL | — |
| DTREGISTROCANAL | DATE | Data de registro do canal | OPERACIONAL | — |
| MULTIMPLOUNIDADEMASTER | VARCHAR2(1) | Calcula Sugestão em multiplos da Unidade Master | OPERACIONAL | — |
| CONSIDERAESTPENDSUGCOMPRA | VARCHAR2(1) | Considera estoque pendente de venda na sugestão de compra | OPERACIONAL | — |
| IMPORTADOXML | VARCHAR2(1) | Importado do xml | OPERACIONAL | — |
| UTILIZAOUTDESPNFBASEST | VARCHAR2(1) | Considerar o valor Outras Despesas NF + Seguro na base de calculo ST | OPERACIONAL | — |
| CODDOCIMP | NUMBER(6,0) | Código do documento de importação - Status | OPERACIONAL | — |
| CODPARCELADIFALIQ | NUMBER(6,0) | Código parcela Diferencial Alíquota | OPERACIONAL | — |
| CODPARCELAFRETEFOB | NUMBER(6,0) | Código parcela Frete FOB | OPERACIONAL | — |
| CODPARCELAOUTDESP | NUMBER(6,0) | Código parcela Outras Desp.Fora NF | OPERACIONAL | — |
| CODPARCICMSANTECIP | NUMBER(6,0) | Código parcela ICMS Antecipado | OPERACIONAL | — |
| CONSFRETEFOBBASESTNF | VARCHAR2(1) | Considera Frete FOB base ST NF | OPERACIONAL | — |
| GERACPPREVDESPFORANF | VARCHAR2(1) | Gera contas a pagar previsto para as despesas fora da NF. | OPERACIONAL | — |
| DTFECHACAMBIO | DATE | Data fechamento do câmbio na Importação | OPERACIONAL | — |
| TIPOUNIDADEMASTER | VARCHAR2(1) | Tipo da unidade master (por fornecedor ou produto) informada pelo usuario | OPERACIONAL | — |
| PERCVENDOR | NUMBER(12,4) | Percentual de vendor | OPERACIONAL | — |
| CALCFUNRURAL | VARCHAR2(1) | Indica se caluca o FUNRURAL de forma separada no contas a pagar. | OPERACIONAL | — |
| CODPARCELAFUNRURAL | NUMBER(6,0) | Indica o código de parcela do funrural. | OPERACIONAL | — |
| CODFORNECFUNRURAL | NUMBER(6,0) | Código fornecedor funrurall | OPERACIONAL | — |
| CONSCAPATAZIAICMS | VARCHAR2(1) | Considera capatazia cálculo ICMS (importação) | OPERACIONAL | — |
| DEDUZIRSUFRAMAALIQEXT | VARCHAR2(1) | Deduzir Suframa Créd. ICMS Aliq. Ext. ST | OPERACIONAL | — |
| ORIGEMESTOQUEMASTER | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| OBSBLOQUEIO | VARCHAR2(500) | Observação com o motivo do bloqueio | OPERACIONAL | — |
| CONSIPICALCICMSANT | VARCHAR2(1) | Considera IPI no cálculo do ICMS antecipado | OPERACIONAL | — |
| NUMPEDORIG | NUMBER(8,0) | Número do pedido de origem | OPERACIONAL | — |
| CODPARCELAORIGEM | NUMBER(6,0) | Cód. Parcela gravado origem | OPERACIONAL | — |
| TIPOVENCORIGEM | VARCHAR2(1) | Tipo vencimento origem | OPERACIONAL | — |
| CONSIDERADTVENCRET | VARCHAR2(1) | Considera data de vencimento retroativa | OPERACIONAL | — |
| CONSIDERADTVENCRETOR | VARCHAR2(1) | Considera data de vencimento retroativa origem | OPERACIONAL | — |
| USAMULTUNIDITEM | VARCHAR2(1) | Usa multimplas unidades (Master ou Venda) por item nopedido de compra | OPERACIONAL | — |
| DEDUZIRSUFRAMADIFALIQ | VARCHAR2(1) | Deduzir Suframa Diferença de Alíquotas | OPERACIONAL | — |
| DEDUZIRICMSBASEPISCOFINS | VARCHAR2(1) | Deduzir valor do ICMS da base de cálculo do PIS/COFINS | OPERACIONAL | — |
| DEDUZIRFCPICMSDOFCPST | VARCHAR2(1) | Deduzir o FCP ICMS do valor do FCP ST | OPERACIONAL | — |
| CONSIDERARPAUTAZEROSTGUIA | VARCHAR2(1) | Considerar pauta zero para cálculo do ST Guia | OPERACIONAL | — |
| CALCCREDICMSBASEREDUZIDA | VARCHAR2(1) | Utiliza crédito de ICMS sobre base reduzida | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(44) | Chave NFe do XML que gerou o pedido de compra | OPERACIONAL | — |
| CALCCREDFUNCEPCONT | VARCHAR2(1) | Calcular credito FUNCEP (FCP ICMS) Contabil | OPERACIONAL | — |
| CALCCREDFUNCEP | VARCHAR2(1) | Calcular credito FUNCEP (FCP ICMS) Gerencial | OPERACIONAL | — |
| ZERARALIQICMSPRESUMIDO | VARCHAR2(1) | Zerar Alíquota ICMS PRESUMIDO para produto Bonificado | OPERACIONAL | — |
| DEDUZIRIPIBASEDIFALIQ | VARCHAR2(1) | Deduzir IPI da base Diferencial Alíquota | OPERACIONAL | — |
| CONSFRETEFOBBASEDIFALIQ | VARCHAR2(1) | Deduzir IPI da base Diferencial Alíquota | OPERACIONAL | — |
| DEDUZFUNCEPBASEPISCOFINS | VARCHAR2(1) | Deduzir valor do FUNCEP da Base de Cálculo do Pis/Cofins | OPERACIONAL | — |
| APLICAVERBAREBCUSTO | VARCHAR2(1) | Indica se utiliza aplicação de verba para rebaixa de custo | OPERACIONAL | — |
| ALIMENTAFUNDOMULTIFILIAL | VARCHAR2(1) | Momento de que o fundo multifilial sera alimentado | OPERACIONAL | — |
| CODFORNECDIFALIQ | NUMBER(6,0) | Código do fornecedor das despesas com diferença de alíquotas | OPERACIONAL | — |
| CODFORNECICMSANT | NUMBER(6,0) | Código do fornecedor do ICMS de antecipação | OPERACIONAL | — |
| DESCREDICMSFCP3010 | VARCHAR2(1) | Desconsiderar %Red ICMS para cálculo do FCP ICMS na importação 3010 | OPERACIONAL | — |
| DEDUZIRCAPATAZIABASEII | VARCHAR2(1) | DEDUZIR CAPATAZIA DA BASE II | OPERACIONAL | — |
| DEDUZIRCAPATAZIABASEPISCOFINS | VARCHAR2(1) | DEDUZIR CAPATAZIA BASE PIS/COFINS | OPERACIONAL | — |
| DEDUZIRICMSDIFBASEICMSATECIP | VARCHAR2(1) | Deduzir ICMS Diferido da Base do ICMS Antecipado | OPERACIONAL | — |
| CROSSDOCKING | VARCHAR2(1) | Indica que é um pedido com entrada para crossdocking | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
