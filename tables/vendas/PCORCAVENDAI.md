# 📊 Tabela: PCORCAVENDAI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMORCA | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade do item no orçamento.. | OPERACIONAL | — |
| PVENDA | NUMBER(19,6) | Sem descrição | OPERACIONAL | — |
| PTABELA | NUMBER(19,6) | Sem descrição | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| POSICAO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| ST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCOM | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERDESC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTFALTA | NUMBER(20,6) | Quantidade da falta do item no orçamento. | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| TIPOPESO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCOMTAB | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERDESCTAB | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| NUMEROETIQIMPRESSA | NUMBER(1,0) | Sem descrição | OPERACIONAL | — |
| REFCOR | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| MARGEM | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| PERDESCAUX | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| PVENDABASE | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| IVA | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| ALIQICMS1 | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| ALIQICMS2 | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PAUTA | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERCBASERED | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| VLDESCCOM | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERDESCCOM | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERDESCFIN | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLBONIFIC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERBONIFIC | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLDESCFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOFINEST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERFRETECMV | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| VLDESCRODAPE | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCBASEREDST | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERCBASEREDSTFONTE | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| COMPLEMENTO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| PERCISS | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| VLISS | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCIPI | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Sem descrição | OPERACIONAL | — |
| LOCALIZACAO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| CODPROMOCAO | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| PRAZOMEDIO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| VLDESCICMISENCAO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLREPASSE | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| PERCVENDA | NUMBER(5,2) | Indica o percentual negociado na venda. | OPERACIONAL | — |
| VLDESCPISSUFRAMA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PORIGINAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOCONT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERDESCFLEX | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLDESCFLEX | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERREDCOMISS | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLREDCOMISS | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TIPODESCAPLICADO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| PBASERCA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PESOBRUTO | NUMBER(7,3) | Sem descrição | OPERACIONAL | — |
| VLVERBACMV | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| NUMVERBAREBCMV | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| PERCOMSUP | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERREDCOMISSSUP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLREDCOMISSSUP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTCX | NUMBER(14,6) | Quantidade de caixas. | OPERACIONAL | — |
| QTPECAS | NUMBER(14,6) | Quantidade de peças. | OPERACIONAL | — |
| PERDESCCUSTO | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| TXVENDA | NUMBER(8,6) | Sem descrição | OPERACIONAL | — |
| CODICMTAB | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERDESCISENTOICMS | NUMBER(4,2) | Sem descrição | OPERACIONAL | — |
| PERCOMPROF | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| ESCANIADO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMSEQFORMULA | NUMBER(20,0) | Sem descrição | OPERACIONAL | — |
| CODMAQUINA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CHAVEPRINCIPAL | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| CODFORMULA | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| CODPRODTINTA | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| CODBASE | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| VOLUMEDESEJADO | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| SIGLAQUALIDADE | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| ALTERNATIVO | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| PVENDA1 | NUMBER(18,6) | Valor do preço a vista, para realização de cálculo de comissão sobre preço a vista. | OPERACIONAL | — |
| PERCAGREGADORST | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| QTENTREGUE | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTENTREGUEAUX | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTIMEDIATA | NUMBER(16,3) | Quantidade de Entrega Imediata. | OPERACIONAL | — |
| QTPOSTERIOR | NUMBER(16,3) | Quantidade de Entrega Posterior. | OPERACIONAL | — |
| QTENTREGAR | NUMBER(16,3) | Quantidade a ser Entregue. | OPERACIONAL | — |
| QTRETIRA1 | NUMBER(16,3) | Quantidade a ser retirada na filial número 1. | OPERACIONAL | — |
| QTRETIRA2 | NUMBER(16,3) | Quantidade a ser retirada na filial número 2. | OPERACIONAL | — |
| QTRETIRA3 | NUMBER(16,3) | Quantidade a ser retirada na filial número 3. | OPERACIONAL | — |
| PRODDESCRICAOCONTRATO | VARCHAR2(300) | Indica a especificação do Contrato. | OPERACIONAL | — |
| GERAGNRE_CNPJCLIENTE | VARCHAR2(1) | Campo para definir se a GNRE será paga pelo cliente. | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Valor da diferença de aliquotas. | OPERACIONAL | — |
| BASEDIFALIQUOTAS | NUMBER(18,6) | Base da diferença entre alíquotas. | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(8,4) | Percentual de diferença de tributação. | OPERACIONAL | — |
| TIPOENTREGA | VARCHAR2(2) | Indica o tipo de entrega do Produto. (RP-Retira posterior/EN-Entrega Normal. | OPERACIONAL | — |
| PVENDAANTERIOR | NUMBER(18,6) | Indica o preço de venda anterior. | OPERACIONAL | — |
| PERDESCPOLITICA | NUMBER(8,2) | Indica o percentual de desconto política. | OPERACIONAL | — |
| VLDESCCUSTOCMV | NUMBER(12,4) | Valor desconto custo CMV. | OPERACIONAL | — |
| VLDESCSUFRAMA | NUMBER(18,6) | Valor desconto suframa. | OPERACIONAL | — |
| STCLIENTEGNRE | NUMBER(18,6) | Valor ST cliente GNRE. | OPERACIONAL | — |
| BRINDE | VARCHAR2(1) | Item de brinde. | OPERACIONAL | — |
| BASEICST | NUMBER(18,6) | Base de cálculo ST. | OPERACIONAL | — |
| LETRACOMISS | VARCHAR2(2) | Letra de comissão por lucratividade. | OPERACIONAL | — |
| EANCODPROD | NUMBER(14,0) | Código EAN item do contrato. | OPERACIONAL | — |
| VLVERBACMVCLI | NUMBER(18,6) | Valor verba CMV do cliente. | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | STATUS DO REGISTRO, INDICA SE O REGISTRO FOI EXPORTADO | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data de exportação do orçamento | OPERACIONAL | — |
| POLITICAPRIORITARIA | VARCHAR2(1) | Indica que a política de desconto é prioritária. | OPERACIONAL | — |
| QTUNITEMB | NUMBER(18,6) | Indica a quantidade uitaria da embalagem. | OPERACIONAL | — |
| TRUNCARITEM | VARCHAR2(1) | Indica se trunca o varlor total do item. | OPERACIONAL | — |
| PERCOM2 | NUMBER(8,4) | Indica a comissão do primeiro profissional. | OPERACIONAL | — |
| PERCOM3 | NUMBER(8,4) | Indica a comissão do segundo profissional. | OPERACIONAL | — |
| PERCOM4 | NUMBER(8,4) | Indica a comissão do terceiro profissional. | OPERACIONAL | — |
| TIPOMERC | VARCHAR2(2) | Tipo de Mercadoria. | OPERACIONAL | — |
| NUMSEQCESTA | NUMBER(20,0) | Número de sequência da cesta básica. | OPERACIONAL | — |
| CODDESCONTO | NUMBER(8,0) | Código da política de desconto. | OPERACIONAL | — |
| FATORPRECO | NUMBER(20,8) | Índice que se aplica ao preço de venda. | OPERACIONAL | — |
| PVENDAATAC | NUMBER(12,3) | Preço de Venda Atacado. | OPERACIONAL | — |
| QTMINIMAATACADO | NUMBER(18,6) | Quantidade Mínima de Atacado. | OPERACIONAL | — |
| PERCDESCQUANT | NUMBER(6,2) | Percentual de Desconto por Quantidade. | OPERACIONAL | — |
| PERCDESC_POLITICA | NUMBER(10,4) | Percentual por Política de Desconto. | OPERACIONAL | — |
| PRECOFIXO | NUMBER(18,6) | Preço Fixo. | OPERACIONAL | — |
| CODCOMBO | NUMBER(6,0) | Código da política de combo. | OPERACIONAL | — |
| VLREDPVENDASIMPLESNA | NUMBER(18,6) | Valor de redução no preço de venda para cliente Simples Nacional. | OPERACIONAL | — |
| VLREDCMVSIMPLESNAC | NUMBER(18,6) | Valor de redução no CMV para cliente Simples Nacional. | OPERACIONAL | — |
| CODOFERTAORIG | NUMBER(6,0) | Codigo da oferta | OPERACIONAL | — |
| STPBASERCA | NUMBER(18,6) | Valor de ST relativo ao preço base RCA | OPERACIONAL | — |
| STPTABELA | NUMBER(18,6) | Valor de ST relativo ao preço de tabela | OPERACIONAL | — |
| GRUPOFATURAMENTO | VARCHAR2(1) | Grupo Faturamento | OPERACIONAL | — |
| DTENTREGA | DATE | Data de entrega do item | OPERACIONAL | — |
| RP_IMEDIATA | VARCHAR2(1) | Retira posterior | OPERACIONAL | — |
| NUMSEQITEMCONTRATO | NUMBER(6,0) | Número da Sequência do Item no Contrato | OPERACIONAL | — |
| NUMLISTA | NUMBER(6,0) | Número da Lista de Presente | OPERACIONAL | — |
| PERDESCNEGOCIADO | NUMBER(18,6) | Percentudal de desconto negociado. | OPERACIONAL | — |
| FORMANEGOCIACAO | VARCHAR2(1) | Forma de negociação. | OPERACIONAL | — |
| PERDESCAVISTA | NUMBER(18,6) | Percentual de desconta à vista. | OPERACIONAL | — |
| NEGOCIACAOPOSTERIOR | VARCHAR2(1) | Negociação Posterior. | OPERACIONAL | — |
| CODEMITENTEITEMPEDIDO | NUMBER(8,0) | Código emite item pedido. | OPERACIONAL | — |
| CODPRECOFIXO | NUMBER(18,6) | Código preço fixo. | OPERACIONAL | — |
| VLACRESFRETEKG | NUMBER(12,6) | Valor de acréscimo Frete (kG). | OPERACIONAL | — |
| STATUSSUCATA | NUMBER(1,0) | Status Sucata. | OPERACIONAL | — |
| NUMORCAORIG | NUMBER(10,0) | Número orçamento de origem. | OPERACIONAL | — |
| NUMFICHAORIG | NUMBER(10,0) | Número da ficha de origem. | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matrícula. | OPERACIONAL | — |
| DTULTALTER | DATE | Data última alteração. | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(300) | Observação de Item da Ficha. | OPERACIONAL | — |
| BAIXADO | VARCHAR2(1) | Estado do orçamento como baixado ou não. | OPERACIONAL | — |
| PERDESCPAUTA | NUMBER(18,6) | Percentual de desconto utilizado para produtos com pauta. | OPERACIONAL | — |
| ORIGEMST | VARCHAR2(1) | Origem do cálculo de ST | OPERACIONAL | — |
| UNIDADE | VARCHAR2(2) | Unidade da fórmula de tinta | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(50) | Nome do Ambiente | OPERACIONAL | — |
| TAXACASOMOEDAREAL | NUMBER(12,6) | Taxa caso a moeda escolhida seja o real. | OPERACIONAL | — |
| CODMOEDAESTRAGEIRA | NUMBER(6,0) | Guarda código da moeda estrageira no momento da venda | OPERACIONAL | — |
| VLRMOEDAESTRAGEIRA | NUMBER(18,6) | Guarda valor da conversão do real para moeda extrangeira | OPERACIONAL | — |
| QTDIASENTREGAITEM | NUMBER(4,0) | Qtde de dias para entregar o produto sem estoque | OPERACIONAL | — |
| IMPRIMERESTAURANTE | VARCHAR2(1) | Embalagem permite impressão restaurante | OPERACIONAL | — |
| IMPRESSORESTAURANTE | VARCHAR2(1) | Status de impressão do item | OPERACIONAL | — |
| CODIMP | NUMBER(10,0) | Código da Impressora | OPERACIONAL | — |
| NUMSEQIMPRESSAO | NUMBER(6,0) | Sequência de impressão | OPERACIONAL | — |
| NUMITEMORCA | NUMBER(6,0) | Número item orçamento cliente. | OPERACIONAL | — |
| VLACRESCCOMPLEMENTO | NUMBER(18,6) | Valor de acréscimo do complemento. | OPERACIONAL | — |
| PERCREDALIQIPI | NUMBER(18,6) | % de Redução da Alíquota de IPI | OPERACIONAL | — |
| CODPRODCESTA | NUMBER(6,0) | Código do produto cesta Kit Aberto | OPERACIONAL | — |
| CODINDICEMULTIPLICADOR | NUMBER(6,0) | código indice multiplicador de serviço | OPERACIONAL | — |
| PVENDALIQ | NUMBER(18,6) | preço líquido | OPERACIONAL | — |
| VLBASEPARTDEST | NUMBER(18,6) | Valor da base de cálculo na UF de destino | OPERACIONAL | — |
| ALIQFCP | NUMBER(18,6) | Aliquota de FCP(Fundo de combate à pobreza) | OPERACIONAL | — |
| ALIQINTERNADEST | NUMBER(18,6) | Aliquota de ]ICMS interna na UF de destino | OPERACIONAL | — |
| VLFCPPART | NUMBER(18,6) | Valor do FUNCEP | OPERACIONAL | — |
| VLICMSPARTDEST | NUMBER(18,6) | Valor do ICMS interestadual para a UF destino | OPERACIONAL | — |
| VLICMSPART | NUMBER(18,6) | Valor de ICMS de partilha(valor que deverá ser utilizado para acrescer o valor do produto | OPERACIONAL | — |
| PERCPROVPART | NUMBER(5,2) | Percentual provisório de partilha de ICMS | OPERACIONAL | — |
| VLICMSDIFALIQPART | NUMBER(22,6) | Valor de ICMS do diferencial de aliquota da partilha de ICMS | OPERACIONAL | — |
| PERCBASEREDPART | NUMBER(5,2) | Redução aplicada na base de Partilha no orçamento | OPERACIONAL | — |
| VLICMSPARTREM | NUMBER(18,6) | Valor do ICMS de partilha para UF remetente | OPERACIONAL | — |
| ALIQINTERORIGPART | NUMBER(18,6) | Aliquota de  ICMS da UF de origem | OPERACIONAL | — |
| VLIPIPTABELA | NUMBER(18,6) | Valor de IPI relativo ao preço de tabela | OPERACIONAL | — |
| VLIPIPBASERCA | NUMBER(18,6) | Valor de IPI relativo ao preço base RCA | OPERACIONAL | — |
| VLICMSPARTPTABELA | NUMBER(18,6) | Valor ICMS Partilha relativo ao preço de tabela | OPERACIONAL | — |
| VLICMSPARTPBASERCA | NUMBER(18,6) | Valor ICMS Partilha relativo ao preço base RCA | OPERACIONAL | — |
| NUMITEMPED | NUMBER(10,0) | Número do Item no XML da NF | OPERACIONAL | — |
| BONIFIC | VARCHAR2(1) | Identificação do item bonificado | OPERACIONAL | — |
| OBS1 | VARCHAR2(400) | Observação 1 | OPERACIONAL | — |
| OBS2 | VARCHAR2(400) | Observação 2 | OPERACIONAL | — |
| PBONIFIC | NUMBER(18,6) | Valor do item bonificado | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | Última rotina que alterou a tabela | OPERACIONAL | — |
| CODMOTIVONAOATENDPROD | NUMBER(3,0) | CÓDIGO DO MOTIVO DO NÃO ATENDIMENTO DO ITEM DO ORÇAMENTO | OPERACIONAL | — |
| PERCDESCPIS | NUMBER(12,4) | Indica o % de pis | OPERACIONAL | — |
| VLDESCREDUCAOPIS | NUMBER(24,6) | indica o valor de desconto de PIS aplicado na venda | OPERACIONAL | — |
| PERCDESCCOFINS | NUMBER(12,4) | Indica o % de COFINS | OPERACIONAL | — |
| VLDESCREDUCAOCOFINS | NUMBER(24,6) | Indica o valor de desconto de COFINS aplicado na venda | OPERACIONAL | — |
| CODFIGVENDATRIANGULAR | NUMBER(4,0) | Define o código da figura tributaria para venda triangular | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Define o CFOP do item no orçamento | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Define o CST do item no orçamento | OPERACIONAL | — |
| VERSAOSERVICOPARTILHA | VARCHAR2(10) | Versão do servido de ICMS Partilha | OPERACIONAL | — |
| VLTOTSERVICO | NUMBER(22,6) | VALOR TOTAL DO SERVIÇO DO PRODUTO NO ORÇAMENTO | OPERACIONAL | — |
| PRODUZIR_TINTA | VARCHAR2(1) | Produzir Tinta Manipulada | OPERACIONAL | — |
| PROMOCAO | VARCHAR2(1) | Promoção | OPERACIONAL | — |
| DESCONSIDERARDESCATACADO | VARCHAR2(1) | Desconsiderar item no calculo de atacado. | OPERACIONAL | — |
| CODDESCONTOSIMULADOR | NUMBER(8,0) | Indica o código do desconto de simulador no item | OPERACIONAL | — |
| DTENTREGAMESA | DATE | Data de entrega da mesa | OPERACIONAL | — |
| CODFUNCENTREGAMESA | NUMBER(8,0) | funcionário de entrega da mesa | OPERACIONAL | — |
| PRODIMPORTADOPEPS | VARCHAR2(1) | Produto Importado PEPS | OPERACIONAL | — |
| NUMTRANSENTPEPS | NUMBER(10,0) | Transação de Entrada PEPS | OPERACIONAL | — |
| PTABELAFABRICAZFM | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| SERVIMP | NUMBER(10,0) | Código do Servidor de impressão | OPERACIONAL | — |
| ORIGMERCTRIB | VARCHAR2(1) | Código de origem da mercadoria para geração da situação tributária | OPERACIONAL | — |
| CODIMPSERVIMP | NUMBER(10,0) | Código do Servidor de impressão | OPERACIONAL | — |
| DTENVIOSERVCARGA | DATE | Data de envio para o servidor de carga | OPERACIONAL | — |
| DESCRICAOPAF | VARCHAR2(200) | Descrição de impressão Cupom | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| VLBASEFCPICMS | NUMBER(18,6) | Valor da base de calculo do Fundo de Combate a Pobreza | OPERACIONAL | — |
| VLBASEFCPST | NUMBER(18,6) | Valor de base de calculo do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLBCFCPSTRET | NUMBER(18,6) | Valor da base de calculo do FCP retido anteriormente por ST | OPERACIONAL | — |
| PERFCPSTRET | NUMBER(12,4) | Percentual do FCP retido anteriormente por Substituição Tributaria | OPERACIONAL | — |
| VLFCPSTRET | NUMBER(18,6) | Valor do FCP retido por Substituição Tributária | OPERACIONAL | — |
| PERFCPSN | NUMBER(12,4) | Aliquota aplicável de cálculo do crédito(SIMPLES NACIONAL) | OPERACIONAL | — |
| VLCREDFCPICMSSN | NUMBER(18,6) | Valor crédito do ICMS que pode ser aproveitado nos termos do art. 23 da LC 123 (SIMPLES NACIONAL) | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor Fecp. | OPERACIONAL | — |
| VLACRESCIMOFUNCEP | NUMBER(18,6) | Valor Acrescimo FUNCEP | OPERACIONAL | — |
| PERACRESCIMOFUNCEP | NUMBER(12,4) | Percentual Acrescimo FUNCEP | OPERACIONAL | — |
| ALIQICMSFECP | NUMBER(12,4) | Alíquota de ICMS Fecp. | OPERACIONAL | — |
| UTILIZOUMOTORCALCULO | VARCHAR2(1) | Indica se utilizou motor de calculo para calcular o preço de venda | OPERACIONAL | — |
| CODECF | VARCHAR2(6) | Aliquotas da ECF | OPERACIONAL | — |
| BAIXAQTFRENTELOJA | VARCHAR2(1) | Identifica baixa de estoque na loja ou no deposito | OPERACIONAL | — |
| NUMVERBACAMPANHA | NUMBER(8,0) | Nr. da verba atribuída a campanha. | OPERACIONAL | — |
| PERCCUSTFORNEC | NUMBER(12,4) | Percentual custeado pelo fornecedor. | OPERACIONAL | — |
| VLCUSTFORNEC | NUMBER(18,6) | Valor unitário custeado pelo fornecedor. | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(18,6) | Acréscimos no item | OPERACIONAL | — |
| VLACRESCRODAPE | NUMBER(18,6) | Acréscimos no rodapé | OPERACIONAL | — |
| CODIGOINTEGRACAOWMS | VARCHAR2(15) | Lote da Promoção para indução do lote | OPERACIONAL | — |
| NUMLOTEPROMOCAOMED | VARCHAR2(20) | Código da integração do WMS | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código do depósito informado para o orçamento durante a venda. | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Código da Promoção de Medicamentos | OPERACIONAL | — |
| NUMPEDCLI | VARCHAR2(15) | Número do pedido do cliente | OPERACIONAL | — |
| CODCONTRATO | NUMBER(6,0) | Código do contrato utilizado | OPERACIONAL | — |
| VLDESCCMVPROMOCAOMED | NUMBER(18,6) | Vl. Verba Fornec. Promocao | OPERACIONAL | — |
| BCSTRETANTERIOR | NUMBER(18,6) | Base de calculo do ST recolhido anteriormente | OPERACIONAL | — |
| VLICMSSUBSTITUTOANTERIOR | NUMBER(18,6) | Valor do ICMS substituto recolhido anteriormente | OPERACIONAL | — |
| VLICMSSTRETANTERIOR | NUMBER(18,6) | Valor do ST recolhido anteriormente | OPERACIONAL | — |
| PMPFMEDICAMENTO | NUMBER(18,6) | PMPF Medicamento | OPERACIONAL | — |
| QBCMONORET | NUMBER(18,6) | Base mono ret | OPERACIONAL | — |
| ADREMICMSRET | NUMBER(18,6) | Rem ICMS RET | OPERACIONAL | — |
| VICMSMONORET | NUMBER(18,6) | Valor ICMS Mono ret | OPERACIONAL | — |
| VLIPISUSPENSO | NUMBER(18,6) | Valor de IPI Suspenso | OPERACIONAL | — |
| VLIISUSPENSO | NUMBER(18,6) | Valor de II Suspenso | OPERACIONAL | — |
| QTCOMBOVIRTUAL | NUMBER(12,4) | Quantidade de Combo Utilizado da Campanha de Desconto | OPERACIONAL | — |
| PERDESCMAXCAMPANHA | NUMBER(18,6) | Percentual máximo da política utilizada | OPERACIONAL | — |
| PERDESCCAMPANHA | NUMBER(18,6) | Percentual informado pelo usuário | OPERACIONAL | — |
| PBASECAMPANHA | NUMBER(18,6) | Preço de venda aplicado caso não houvesse nenhuma política | OPERACIONAL | — |
| PRECOFIXOCAMPANHA | NUMBER(18,6) | Preço de venda partindo da política da 357, sem outra política de desconto | OPERACIONAL | — |
| ALIQCBS | NUMBER(23,10) | Aliquota para calculo do valor CBS\t | OPERACIONAL | — |
| ALIQIBS | NUMBER(23,10) | Aliquota para calculo do valor IBS | OPERACIONAL | — |
| ALIQIS | NUMBER(23,10) | Aliquota para calculo do valor IS | OPERACIONAL | — |
| BASECBS | NUMBER(23,10) | Valor base para calculo do valor CBS | OPERACIONAL | — |
| BASEIBS | NUMBER(23,10) | Valor base para calculo do valor IBS | OPERACIONAL | — |
| BASEIS | NUMBER(23,10) | Valor base para calculo do valor IS | OPERACIONAL | — |
| VLCBS | NUMBER(23,10) | Valor do imposto CBS | OPERACIONAL | — |
| VLIBS | NUMBER(23,10) | Valor do imposto IBS | OPERACIONAL | — |
| VLIS | NUMBER(23,10) | Valor do imposto IS | OPERACIONAL | — |
| CODCBS | NUMBER(10,0) | Código da tributação do imposto CBS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| CODIBS | NUMBER(10,0) | Código da tributação do imposto IBS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| CODIS | NUMBER(10,0) | Código da tributação do imposto IS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| VLCBSPTABELA | NUMBER(23,10) | Valor do imposto CBS aplicado no preço de tabela | OPERACIONAL | — |
| VLIBSPTABELA | NUMBER(23,10) | Valor do imposto IBS aplicado no preço de tabela | OPERACIONAL | — |
| VLISPTABELA | NUMBER(23,10) | Valor do imposto IS aplicado no preço de tabela | OPERACIONAL | — |
| VLCBSPBASERCA | NUMBER(23,10) | Valor do imposto CBS aplicado no preço base do RCA | OPERACIONAL | — |
| VLIBSPBASERCA | NUMBER(23,10) | Valor do imposto IBS aplicado no preço base do RCA | OPERACIONAL | — |
| VLISPBASERCA | NUMBER(23,10) | Valor do imposto IS aplicado no preço base do RCA | OPERACIONAL | — |
| NUMCCF | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CPFRESPTECNICOAGRIGOLA | VARCHAR2(11) | CPF Responsável Técnico Agrícola | OPERACIONAL | — |
| NUMRECEITUARIOAGRICOLA | VARCHAR2(30) | Número Receituário Agrícola | OPERACIONAL | — |
| CPFRESPTECNICOAGRICOLA | VARCHAR2(11) | CPF Responsável Técnico Agrícola | OPERACIONAL | — |
| RETORNO_SERVICO_CBS | CLOB | Retorno CBS | OPERACIONAL | — |
| RETORNO_SERVICO_IBS | CLOB | Retorno IBS | OPERACIONAL | — |
| RETORNO_SERVICO_IS | CLOB | Retorno IS | OPERACIONAL | — |
| VLBASEIPI | NUMBER(18,6) | Valor base de IPI | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
