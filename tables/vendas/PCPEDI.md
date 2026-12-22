# 📊 Tabela: PCPEDI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido | CHAVE PRIMÁRIA (PK) | [PCPEDC](PCPEDC.md) (lógica) |
| DATA | DATE | Data do registro/movimento | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | [PCCLIENT](../core/PCCLIENT.md) (lógica) |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCPRODUT](../core/PCPRODUT.md) (lógica) |
| CODUSUR | NUMBER(4,0) | Código do RCA (vendedor) | OPERACIONAL | [PCUSUARI](../core/PCUSUARI.md) (lógica) |
| QT | NUMBER(20,6) | Quantidade | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Preço de venda | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Preço tabela | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do carregamento | OPERACIONAL | [PCCARREG](PCCARREG.md) (lógica) |
| POSICAO | VARCHAR2(2) | Posição / status do registro | OPERACIONAL | — |
| ST | NUMBER(18,6) | Valor do ST. | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(18,6) | Valor do custo financeiro | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(18,6) | Valor do custo real | OPERACIONAL | — |
| PERCOM | NUMBER(8,4) | Percentual de comissão | OPERACIONAL | — |
| PERDESC | NUMBER(18,6) | Percentual de desconto | OPERACIONAL | — |
| QTFALTA | NUMBER(20,6) | Qtde. Falta | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número sequencial | CHAVE PRIMÁRIA (PK) | — |
| TIPOPESO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCOMTAB | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERDESCTAB | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| CODMOTNAOCOMPRA | NUMBER(6,0) | Código do motivo de não compra. | OPERACIONAL | — |
| VLDESCCUSTOCMV | NUMBER(12,4) | Valor desconto custo CMV | OPERACIONAL | — |
| QTSEPARADA | NUMBER(20,6) | Quantidade separada | OPERACIONAL | — |
| QTVENDAEMB | NUMBER(12,3) | Quantidade venda embralagem | OPERACIONAL | — |
| PVENDAEMB | NUMBER(18,6) | Preço de venda embalagem | OPERACIONAL | — |
| VLOUTROS | NUMBER(16,3) | Valor de outras despesas | OPERACIONAL | — |
| QTEMBALAGEM | NUMBER(12,3) | Quantidade embalagem | OPERACIONAL | — |
| PVENDAEMBALAGEM | NUMBER(18,6) | Preço de venda embalagem | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Cód.Auxiliar do produto. | OPERACIONAL | — |
| VLCUSTOREP | NUMBER(18,6) | Valor do custo de reposição | OPERACIONAL | — |
| VLCUSTOCONT | NUMBER(18,6) | Valor do custo contábil | OPERACIONAL | — |
| CODCERTIFIC | NUMBER(8,0) | Código do certificado. | OPERACIONAL | — |
| PVENDABASE | NUMBER(18,6) | Preço de venda base | OPERACIONAL | — |
| NOMECONCORRENTE | VARCHAR2(60) | Nome do concorrente. | OPERACIONAL | — |
| PRECO | NUMBER(10,2) | Preço do concorrente. | OPERACIONAL | — |
| PRAZO | VARCHAR2(40) | Prazo do concorrente. | OPERACIONAL | — |
| QTNAOCOMPRA | NUMBER(18,6) | Quantidade não comprada. | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Código da filial retira | OPERACIONAL | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| NUMTIRA | NUMBER(10,0) | Indica o o número de tira. | OPERACIONAL | — |
| CODFUNCSEP | NUMBER(8,0) | Cod. Do separador | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| VLDESCSUFRAMA | NUMBER(18,6) | Valor desconto suframa | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Indica o número do lote ao qual o produto pertence. | OPERACIONAL | — |
| VLDESCREPASSE | NUMBER(12,12) | Valor desconto repasse. | OPERACIONAL | — |
| REFCOR | VARCHAR2(20) | Referencia cor do produto. | OPERACIONAL | — |
| CODFUNCCONF | NUMBER(8,0) | Indica o código do funcionário que realizou a conferência. | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| DATACONF | DATE | DATA DA CONFERENCIA | OPERACIONAL | — |
| VLDESCICMISENCAO | NUMBER(18,6) | Valor descontro ICMS isento. | OPERACIONAL | — |
| QTORIGINAL | NUMBER(20,6) | Qtde. original do grupo | OPERACIONAL | — |
| VLDESCFORNEC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLFRETE | NUMBER(18,6) | Valor do frete | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Valor do IPI | OPERACIONAL | — |
| QTORIG | NUMBER(20,6) | Qtde. original | OPERACIONAL | — |
| QTSEPARARUN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTSEPARARCX | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Código do ST | OPERACIONAL | [PCTRIBUT](../fiscal/PCTRIBUT.md) (lógica) |
| VLDESCFIN | NUMBER(18,6) | Valor do desconto financeiro | OPERACIONAL | — |
| PERCIPI | NUMBER(12,4) | Percentual de IPI | OPERACIONAL | — |
| IVA | NUMBER(8,4) | Valor do IVA, que será informada quando o ST for agregado ao valor de outras despesas | OPERACIONAL | — |
| ALIQICMS1 | NUMBER(8,4) | Alíquota de ICMS Interna. | OPERACIONAL | — |
| ALIQICMS2 | NUMBER(8,4) | Alíquota de ICMS Externa. | OPERACIONAL | — |
| PAUTA | NUMBER(8,4) | Valor de pauta. | OPERACIONAL | — |
| PERCBASERED | NUMBER(8,4) | Percentual de Base de Redução. | OPERACIONAL | — |
| VLDESCCOM | NUMBER(18,6) | Valor desconto de comissão | OPERACIONAL | — |
| PERDESCCOM | NUMBER(12,4) | Percentual de desconto comercial. | OPERACIONAL | — |
| PERDESCFIN | NUMBER(12,4) | Mesmo campo gravado no pedido, que é replicado durante o faturamento. | OPERACIONAL | — |
| VLBONIFIC | NUMBER(18,6) | Valor de bonificação | OPERACIONAL | — |
| PERBONIFIC | NUMBER(12,4) | Percentual de bonificação | OPERACIONAL | — |
| PORIGINAL | NUMBER(18,6) | Preço original | OPERACIONAL | — |
| VLREBAIXACMV | NUMBER(18,6) | Valor verba do fornecedor para rebaixa do CMV. | OPERACIONAL | — |
| NUMAPLIC | NUMBER(8,0) | Número da aplicação. | OPERACIONAL | — |
| PERFRETECMV | NUMBER(8,4) | Percentual frete CMV | OPERACIONAL | — |
| VLDESCRODAPE | NUMBER(18,6) | Valor desconto rodapé | OPERACIONAL | — |
| STCLIENTEGNRE | NUMBER(18,6) | Valor ST para cliente com GNRE. | OPERACIONAL | — |
| IMPRIME | VARCHAR2(1) | Indica se imprime o item ou não. | OPERACIONAL | — |
| COMPLEMENTO | VARCHAR2(40) | Complemento | OPERACIONAL | — |
| CUSTOFINEST | NUMBER(18,6) | Valor custo financeiro estoque. | OPERACIONAL | — |
| PERCBASEREDSTFONTE | NUMBER(8,4) | Percentual base reduzida ST cliente fonte. | OPERACIONAL | — |
| PERCBASEREDST | NUMBER(8,4) | Percentual da base reduzida ST. | OPERACIONAL | — |
| PERDESCCUSTO | NUMBER(8,4) | Percentual desconto custo. | OPERACIONAL | — |
| CODICMTAB | NUMBER(8,4) | Código ICM tributação tabela. | OPERACIONAL | — |
| TXVENDA | NUMBER(8,6) | Taxa de venda | OPERACIONAL | — |
| PERCOM2 | NUMBER(8,4) | Indica a comissão do primeiro profissional. | OPERACIONAL | — |
| PERCOM3 | NUMBER(8,4) | Indica a comissão do segundo profissional. | OPERACIONAL | — |
| PERCISS | NUMBER(8,4) | Percentual de ISS de serviço de transporte | OPERACIONAL | — |
| VLISS | NUMBER(18,6) | Valor ISS | OPERACIONAL | — |
| NUMTRANSWMS | NUMBER(10,0) | Numero de transação gerada no WMS. | OPERACIONAL | — |
| CODPROMOCAO | VARCHAR2(10) | Código da promoção. | OPERACIONAL | — |
| PRAZOMEDIO | NUMBER(4,0) | Prazo médio | OPERACIONAL | — |
| LOCALIZACAO | VARCHAR2(40) | Descricao coluna LOCALIZACAO | OPERACIONAL | — |
| VLREPASSE | NUMBER(18,6) | Valor Repasse | OPERACIONAL | — |
| PBONIFIC | NUMBER(18,6) | Preço bonificação | OPERACIONAL | — |
| PERCVENDA | NUMBER(5,2) | Indica o percentual negociado na venda. | OPERACIONAL | — |
| VLDESCPISSUFRAMA | NUMBER(18,6) | Valor desconto PIS suframa | OPERACIONAL | — |
| CODDEGUSTACAO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| QTLOCALIZADA | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| PERDESCFLEX | NUMBER(18,6) | Percentual de desconto Flex | OPERACIONAL | — |
| VLDESCFLEX | NUMBER(18,6) | Valor desconto Flex | OPERACIONAL | — |
| PERREDCOMISS | NUMBER(18,6) | Percentual de redução comissão. | OPERACIONAL | — |
| VLREDCOMISS | NUMBER(18,6) | Valor da redução comissão. | OPERACIONAL | — |
| TIPODESCAPLICADO | VARCHAR2(2) | Tipo desconto aplicado. | OPERACIONAL | — |
| PBASERCA | NUMBER(18,6) | Preço base RCA. | OPERACIONAL | — |
| PESOBRUTO | NUMBER(7,3) | Peso Bruto | OPERACIONAL | — |
| NUMVERBAREBCMV | NUMBER(6,0) | Número da verba CMV | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Indica a condição de venda. | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagamento | OPERACIONAL | [PCPLPAG](../core/PCPLPAG.md) (lógica) |
| EANCODPROD | NUMBER(14,0) | EAN Cód. Prod. | OPERACIONAL | — |
| BRINDE | VARCHAR2(1) | Brinde. | OPERACIONAL | — |
| PERCOMSUP | NUMBER(8,4) | Percentual de comissão do supervisor | OPERACIONAL | — |
| PERREDCOMISSSUP | NUMBER(18,6) | Percentual de redução comissão por supervisor | OPERACIONAL | — |
| VLREDCOMISSSUP | NUMBER(18,6) | Valor redução comissão supervisor | OPERACIONAL | — |
| BASEICST | NUMBER(18,6) | Valor Base de Substituição de Tributação. | OPERACIONAL | — |
| NUMOP | NUMBER(8,0) | Indica o numero da ordem de produção. | OPERACIONAL | — |
| QTCX | NUMBER(14,6) | Quantidade caixa | OPERACIONAL | — |
| QTPECAS | NUMBER(14,6) | Quantidade de peças | OPERACIONAL | — |
| CODECF | VARCHAR2(4) | Cód.de tributação do ECF . | OPERACIONAL | — |
| LETRACOMISS | VARCHAR2(2) | Código classificação tipo comissão. | OPERACIONAL | — |
| VLACRESCRODAPE | NUMBER(18,6) | Valor acrescimo rodapé. | OPERACIONAL | — |
| NUMCONFERENCIA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| PERDESCISENTOICMS | NUMBER(4,2) | Percentual desconto isento ICMS. | OPERACIONAL | — |
| PERCOMPROF | NUMBER(6,2) | Percentual comissão profissional. | OPERACIONAL | — |
| NUMCARAUX | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PVENDA1 | NUMBER(18,6) | Valor do preço a vista, para realização de cálculo de comissão sobre preço a vista. | OPERACIONAL | — |
| PERCAGREGADORST | NUMBER(8,4) | Valor do preço a vista, para realização de cálculo de comissão sobre preço a vista. \ | OPERACIONAL | — |
| VLVERBACMVCLI | NUMBER(18,6) | Indica o valor da verba CMV calculado a partir do % de verba e aplicado sobre o preço de venda do produto. Este valor será adicionado ao CMV. | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(18,6) | Valor de Outras Despesas Rateadas no Item. | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Exportado servidor | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Data de exportação do servidor | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Data de importação do servidor principal. | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Importado do servidor | OPERACIONAL | — |
| CODVASILHAME | NUMBER(6,0) | Código do Vasilhame associado ao Produto. | OPERACIONAL | — |
| QTAPANHA | NUMBER(20,6) | Usado na separação via Coletor de Dados na rotina 947. | OPERACIONAL | — |
| QTUNITCX | NUMBER(8,2) | Quantidade unitária por caixa. Rotina 316. Quantidade, Unidade Master. | OPERACIONAL | — |
| TRUNCARITEM | VARCHAR2(1) | Para correção de diferenças de truncamento/arredondamento no subtotal do item das impressoras fiscais. | OPERACIONAL | — |
| ABASTECIDO | VARCHAR2(1) | ABASTECIDO | OPERACIONAL | — |
| QTIMEDIATA | NUMBER(16,3) | Quantidade de Entrega Imediata. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código do Funcionário que Incluiu o Item. | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| ROTINALANC | NUMBER(6,0) | Código da Rotina que sofreu alteração. | OPERACIONAL | — |
| DTLANC | DATE | Data da inclusão do Item no Pedido. | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código do Funcionário que Alterou o Item. | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| ROTINAULTLALTER | NUMBER(6,0) | Código da Rotina que sofreu alteração. | OPERACIONAL | — |
| DTULTLALTER | DATE | Data daAlteração do Item no Pedido. | OPERACIONAL | — |
| CODFUNCALTERACAOOS | NUMBER(8,0) | Código do funcionário que alterou a OS. | OPERACIONAL | — |
| DTALTERACAOOS | DATE | Data/Hora de alteração da OS . | OPERACIONAL | — |
| QTPENDOS | NUMBER(10,4) | Quantidade pendente de itens da O.S. | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Valor da diferença de aliquotas. | OPERACIONAL | — |
| BASEDIFALIQUOTAS | NUMBER(18,6) | Base da diferença entre alíquotas. | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(8,4) | Percentual de diferença de tributação. | OPERACIONAL | — |
| GERAGNRE_CNPJCLIENTE | VARCHAR2(1) | Campo para definir se a GNRE será paga pelo cliente. | OPERACIONAL | — |
| PRODDESCRICAOCONTRATO | VARCHAR2(300) | Indica a descrição do produto no contrato. | OPERACIONAL | — |
| NUMOS | NUMBER(15,0) | Número da O.S. | OPERACIONAL | — |
| DTINICIALSEP | DATE | Inicio de separação de O.S. | OPERACIONAL | — |
| DTFINALSEP | DATE | Fim de separação de O.S. | OPERACIONAL | — |
| DATACONFFIM | DATE | Fim de conferência de O.S. | OPERACIONAL | — |
| SITUACAOOS | NUMBER(2,0) | Situação da O.S. | OPERACIONAL | — |
| NUMVIASOS | NUMBER(3,0) | Vias emitidas da O.S. | OPERACIONAL | — |
| DTINICIALPEND | DATE | Inicio de pendência de O.S. | OPERACIONAL | — |
| DTFINALPEND | DATE | Fim de pendência de O.S. | OPERACIONAL | — |
| CODFUNCPEND | NUMBER(8,0) | Conferente de pendência da O.S. | OPERACIONAL | — |
| DTLIBOS | DATE | Liberação da O.S. | OPERACIONAL | — |
| CODFUNCLIBOS | NUMBER(8,0) | Responsável por liberar O.S. | OPERACIONAL | — |
| LOCALIZACAOOS | VARCHAR2(60) | Localização de carrinhos da O.S. | OPERACIONAL | — |
| NUMOSORIGEM | NUMBER(15,0) | Número de OS Original. | OPERACIONAL | — |
| PERDESCPOLITICA | NUMBER(8,2) | Percentual de desconto aplicado em política de desconto por valor de pedido. | OPERACIONAL | — |
| PVENDAANTERIOR | NUMBER(18,6) | Preço anterior a aplicação de política de desconto por valor de pedido. | OPERACIONAL | — |
| TIPOENTREGA | VARCHAR2(2) | Tipo de entrega do produto. | OPERACIONAL | — |
| TVBONIF | NUMBER(2,0) | Indica que tipo de venda será o brinde. | OPERACIONAL | — |
| CODIGOBRINDE | NUMBER(6,0) | Indica o código do brinde. | OPERACIONAL | — |
| CODFUNCAJUSTEOS | NUMBER(8,0) | Indica o código do funcionário que efetuou ajuste de O.S. | OPERACIONAL | — |
| DTAJUSTEOS | DATE | Indica a data de ajuste de O.S. | OPERACIONAL | — |
| POLITICAPRIORITARIA | VARCHAR2(1) | Indica se a política prioritária foi utilizada por item. | OPERACIONAL | — |
| TIPOCALCULOST | VARCHAR2(1) | Indica a forma que o ST foi calculado. | OPERACIONAL | — |
| QTUNITEMB | NUMBER(18,6) | Indica a quantidade uitaria da embalagem. | OPERACIONAL | — |
| VLFRETE_RATEIO | NUMBER(18,6) | Indica o valor do frete no raterio. | OPERACIONAL | — |
| VLOUTRAS_RATEIO | NUMBER(18,6) | Indica o valor de outras despesas no rateio. | OPERACIONAL | — |
| BASEICST_ANT_RATEIO | NUMBER(18,6) | Indica o valor da base de ST antes do rateio de frete e outras despesas. | OPERACIONAL | — |
| ST_ANT_RATEIO | NUMBER(18,6) | Indica o valor do ST antes do rateio de frete e outras despesas. | OPERACIONAL | — |
| ST_DIF_RATEIO | NUMBER(18,6) | Indica o valor da diferença de ST antes do rateio de frete e outras despesas. | OPERACIONAL | — |
| VLVERBACMV | NUMBER(18,6) | Valor verba fornecedor para redução CMV. | OPERACIONAL | — |
| CODFUNCCONF2 | NUMBER(8,0) | Indica o código funcionário conferente 2. | OPERACIONAL | — |
| TIPOSEPARACAO | VARCHAR2(1) | Indica o tipo de separação. | OPERACIONAL | — |
| NUMVOLUMESCONFERENCIA | NUMBER(4,0) | Indica a quantidade de volumes confereido de itens. | OPERACIONAL | — |
| ROTINA | VARCHAR2(40) | Indica o nome da rotina. | OPERACIONAL | — |
| PERCDESCPIS | NUMBER(12,4) | Indica o % de desconto PIS aplicado na venda. | OPERACIONAL | — |
| PERCDESCCOFINS | NUMBER(12,4) | Indica o % de desconto COFINS aplicado na venda. | OPERACIONAL | — |
| VLDESCREDUCAOPIS | NUMBER(24,6) | Indica o valor de desconto PIS aplicado na venda.. | OPERACIONAL | — |
| VLDESCREDUCAOCOFINS | NUMBER(24,6) | Indica valor de desconto COFINS aplicado na venda. | OPERACIONAL | — |
| PERCOM4 | NUMBER(8,4) | Indica a comissão do terceiro profissional. | OPERACIONAL | — |
| NUMETIQUETA | NUMBER(6,0) | Indica o número da etiqueta do produto quando definido como frios. | OPERACIONAL | — |
| DTGERACAOOS | DATE | Indica a data de geração da OS. | OPERACIONAL | — |
| CODFUNCALTLOTE | NUMBER(8,0) | Indica o funcionário responsável por alterar o lote do item do pedido | OPERACIONAL | — |
| PRECOFVBRUTO | NUMBER(18,6) | Preço bruto/Negociado FV. | OPERACIONAL | — |
| ALTERNATIVO | VARCHAR2(10) | Alternativa da formula de tinta. | OPERACIONAL | — |
| SIGLAQUALIDADE | VARCHAR2(10) | Sigla da qualidade da tinta. | OPERACIONAL | — |
| VOLUMEDESEJADO | NUMBER(12,4) | Volume de tinta vendido. | OPERACIONAL | — |
| CODBASE | VARCHAR2(40) | Código da base vendida. | OPERACIONAL | — |
| CODFORMULA | VARCHAR2(20) | Código da formula vendida. | OPERACIONAL | — |
| USADEBCREDRCABRIND | VARCHAR2(1) | Gerar débito ou crédito para o RCA no pedido brinde. | OPERACIONAL | — |
| CODDESCONTO | NUMBER(8,0) | Código da política de desconto. | OPERACIONAL | — |
| CODCOMBO | NUMBER(10,0) | Código da política de combo. | OPERACIONAL | — |
| DTENTREGA | DATE | Data Entrega Futura - Encomenda. | OPERACIONAL | — |
| MOVIMENTACONTACORRENTERCA | VARCHAR2(1) | Movimenta conta corrente RCA. | OPERACIONAL | — |
| IDPATRIMONIO | VARCHAR2(75) | Identificação patrimonial. | OPERACIONAL | — |
| VLREDPVENDASIMPLESNA | NUMBER(18,6) | Valor de redução no preço de venda para cliente Simples Nacional. | OPERACIONAL | — |
| VLREDCMVSIMPLESNAC | NUMBER(18,6) | Valor red. cmv simples nacional. | OPERACIONAL | — |
| PERDESCFOB | NUMBER(5,2) | Percentual de Desconto FOB. | OPERACIONAL | — |
| PRECOMAXCONSUM | NUMBER(18,6) | Preço máximo consumidor | OPERACIONAL | — |
| DESCPRECOFAB | NUMBER(18,6) | Desconto Preço de Fábrica | OPERACIONAL | — |
| ROTINALANCULTALT | VARCHAR2(48) | Rotina que gravou o registro | OPERACIONAL | — |
| NUMCAIXA | VARCHAR2(10) | Numero da caixa | OPERACIONAL | — |
| PERCICM | NUMBER(12,4) | Alíquota de ICMS | OPERACIONAL | — |
| CODCONTRATO | NUMBER(6,0) | Descrição produto Danfe | OPERACIONAL | — |
| PRODDESCRICAODANFE | VARCHAR2(500) | Descrição produto Danfe | OPERACIONAL | — |
| IDVENDA | NUMBER(6,0) | Identificação de Venda | OPERACIONAL | — |
| PERCDESCINDUSTRIA | NUMBER(18,6) | % desconto industria | OPERACIONAL | — |
| PERDESCBOLETO | NUMBER(18,6) | Percentual do Desconto do Produto que será concedido no Boleto | OPERACIONAL | — |
| CODLINHAPRAZO | NUMBER(6,0) | Código Linha Prazo | OPERACIONAL | — |
| STPBASERCA | NUMBER(18,6) | Valor do ST na base RCA | OPERACIONAL | — |
| STPTABELA | NUMBER(18,6) | Valor do ST no preço de  Tabela | OPERACIONAL | — |
| QTLITRAGEM | NUMBER(18,6) | Quantidade em litragem do produto | OPERACIONAL | — |
| BONIFIC | VARCHAR2(1) | INFORMAR SE O PRODUTO É BONIFICAÇÃO OU NÃO | OPERACIONAL | — |
| RP_IMEDIATA | VARCHAR2(1) | Retirada Posterior Imediata | OPERACIONAL | — |
| GRUPOFATURAMENTO | VARCHAR2(2) | GRUPO FATURAMENTO | OPERACIONAL | — |
| PARTICIPAGIRO | VARCHAR2(1) | Participa Giro | OPERACIONAL | — |
| QTUN | NUMBER(16,0) | Quantidade em unidades de venda | OPERACIONAL | — |
| VLIPIOUTRAS | NUMBER(18,6) | Esse atributo serve para armazenar o valor do ipi para devolução simbolica. | OPERACIONAL | — |
| PERCIPIOUTRAS | NUMBER(18,6) | Esse atributo serve para armazenar o valor do ipi para devolução simbolica. | OPERACIONAL | — |
| VLDESCABATIMENTO | NUMBER(18,6) | Valor do desconto referente ao abatimento. | OPERACIONAL | — |
| PERCDESCABATIMENTO | NUMBER(18,6) | Percentual de desconto referente ao abatimento | OPERACIONAL | — |
| QTRESERVANT | NUMBER(20,6) | Quantidade reservada do item | OPERACIONAL | — |
| VLDESCBOLETO | NUMBER(18,6) | Valor do Desconto do Boleto | OPERACIONAL | — |
| NUMSEQITEMCONTRATO | NUMBER(6,0) | Número da Sequência do Item no Contrato | OPERACIONAL | — |
| NUMLISTA | NUMBER(6,0) | Número da Lista de Presente | OPERACIONAL | — |
| ROTINALANCBRINDE | NUMBER(6,0) | Rotina Lançamento de Brinde | OPERACIONAL | — |
| SUGESTAO | VARCHAR2(1) | Informa se o item foi sugestão de venda | OPERACIONAL | — |
| CODEMITENTEITEMPEDIDO | NUMBER(8,0) | Código emite item pedido | OPERACIONAL | — |
| PERDESCINICOMISS | NUMBER(12,6) | Perc. Desc. Inicial Faixa Comissão. | OPERACIONAL | — |
| PERDESCFIMCOMISS | NUMBER(12,6) | Perc. Desc. Final Faixa Comissão. | OPERACIONAL | — |
| CONCEDERMAIORCOMISSREG | VARCHAR2(1) | Conceder maior Comissão das Faixas. | OPERACIONAL | — |
| VLSUBTOTITEM | NUMBER(18,2) | Valor total do item do pedido. | OPERACIONAL | — |
| PERDESCNEGOCIADO | NUMBER(18,6) | Percentudal de desconto negociado | OPERACIONAL | — |
| FORMANEGOCIACAO | VARCHAR2(1) | Forma de negociação | OPERACIONAL | — |
| PERDESCAVISTA | NUMBER(18,6) | Percentual de desconta à vista | OPERACIONAL | — |
| NEGOCIACAOPOSTERIOR | VARCHAR2(1) | Negociação Posterior | OPERACIONAL | — |
| CODPRECOFIXO | NUMBER(18,6) | Código preço fixo | OPERACIONAL | — |
| VLACRESFRETEKG | NUMBER(12,6) | Valor de acréscimo Frete (kG) | OPERACIONAL | — |
| STATUSSUCATA | NUMBER(1,0) | Status Sucata | OPERACIONAL | — |
| PTABELAAUTPECAS | NUMBER(18,6) | Preço de tabela para auto peças. | OPERACIONAL | — |
| GRPREGRABRINDE | NUMBER(6,0) | Grade brinde. | OPERACIONAL | — |
| NUMITEMPED | NUMBER(8,0) | NÚMERO DO ITEM NO XML DA NOTA FISCAL. | OPERACIONAL | — |
| VLITEMTRIBUTOS | NUMBER(18,6) | Valor dos impostos do item. | OPERACIONAL | — |
| PERCTRIBUTOS | NUMBER(4,2) | Percentual a ser calculado sobre o item. | OPERACIONAL | — |
| TOTALIZADORALIQUOTA | VARCHAR2(10) | Totalizador alíquotas. | OPERACIONAL | — |
| PERDESCPAUTA | NUMBER(18,6) | PERCENTUAL DE DESCONTO UTILIZADO NA PAUTA | OPERACIONAL | — |
| ORIGEMST | VARCHAR2(1) | Origem do cálculo de ST | OPERACIONAL | — |
| VLDESCSOCIOTORCEDOR | NUMBER(18,2) | Desconto Sóscio Torcedor | OPERACIONAL | — |
| INICIOINTERVALODESCQUANT | NUMBER(10,4) | Inicio Intervalo Desconto por Qtde | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Código da Promoção Medicamento | OPERACIONAL | — |
| NUMRECOPI | NUMBER(20,0) | Número sujeito ao controle de papel imune | OPERACIONAL | — |
| NUMERORECOPI | VARCHAR2(20) | Número sujeito ao controle de papel imune | OPERACIONAL | — |
| UNIDADE | VARCHAR2(2) | Unidade da fórmula de tinta | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(50) | Nome do Ambiente | OPERACIONAL | — |
| TAXACASOMOEDAREAL | NUMBER(12,6) | Taxa caso a moeda escolhida seja o real. | OPERACIONAL | — |
| CODMOEDAESTRAGEIRA | NUMBER(6,0) | Guarda código da moeda estrageira no momento da venda | OPERACIONAL | — |
| VLRMOEDAESTRAGEIRA | NUMBER(18,6) | Guarda valor da conversão do real para moeda extrangeira | OPERACIONAL | — |
| QTDIASENTREGAITEM | NUMBER(4,0) | Qtde de dias para entregar o produto sem estoque | OPERACIONAL | — |
| PERCIPIECF | NUMBER(12,4) | Percentual de IPI | OPERACIONAL | — |
| VLIPIECF | NUMBER(18,6) | Valor do IPI | OPERACIONAL | — |
| BASEIPIECF | NUMBER(18,6) | Base de cálculo do IPI | OPERACIONAL | — |
| USAUNIDADEMASTER | VARCHAR2(1) | Indica se o produto foi gravado para respeitar a quantidade master ou não. | OPERACIONAL | — |
| DTINICIOPROMOLOTE | DATE | Data Inicio da promoção | OPERACIONAL | — |
| DTFIMPROMOLOTE | DATE | Data Fim da promoção | OPERACIONAL | — |
| QT_SEPARADAMANIF | NUMBER(20,6) | Quantidade separada | OPERACIONAL | — |
| CODCONTROLEVASILHAME | NUMBER(8,0) | Código de controle do vasilhame | OPERACIONAL | — |
| CODVASILHAMEECF | NUMBER(8,0) | Código do vasilhame | OPERACIONAL | — |
| QTSAIDAVASILHAME | NUMBER(8,0) | Quantidade de saída de vasilhames | OPERACIONAL | — |
| QTVENDIDAVASILHAME | NUMBER(8,0) | Quantidade de vasilhames vendidos | OPERACIONAL | — |
| VLACRESCVASILHAME | NUMBER(18,6) | Valor total de acrescímo de vasilhames | OPERACIONAL | — |
| PVENDAVASILHAME | NUMBER(18,6) | Preço unitário de acrescíemo por vasilhame | OPERACIONAL | — |
| PERCREDALIQIPI | NUMBER(18,6) | Percentual de Redução da Alíquota de IPI | OPERACIONAL | — |
| CORTE | VARCHAR2(1) | Indica se o item sofreu corte | OPERACIONAL | — |
| NUMSERIESAT | VARCHAR2(13) | Número de série equipamento SAT | OPERACIONAL | — |
| CODDESCONTOBASERCA | NUMBER(8,0) | Código do desconto que movimentou o preço base rca. | OPERACIONAL | — |
| CODPRODCESTA | NUMBER(6,0) | Código do produto cesta Kit Aberto | OPERACIONAL | — |
| NUMSEQCESTABASICA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| ORIGEMDEPRECO | CLOB | Sem descrição | OPERACIONAL | — |
| CODINDICEMULTIPLICADOR | NUMBER(6,0) | código indice multiplicador de serviço | OPERACIONAL | — |
| PVENDALIQ | NUMBER(18,6) | preço líquido | OPERACIONAL | — |
| VLBASEPART_DESATIVADO | NUMBER(18,6) | Valor da base de calculo na Uf de destino | OPERACIONAL | — |
| ALIQFCPPART_DESATIVADO | NUMBER(18,6) | Percentual do FUNCEP | OPERACIONAL | — |
| ALIQICMSPART_DESATIVADO | NUMBER(18,6) | Percentual de ICMS na UF Destino | OPERACIONAL | — |
| VLFCPPART | NUMBER(18,6) | Valor do FUNCEP | OPERACIONAL | — |
| VLICMSPART | NUMBER(18,6) | Valor do ICMS Interestadual para a UF Destino | OPERACIONAL | — |
| VLACRESPART_DESATIVADO | NUMBER(18,6) | Valor a ser acrescido ao Preço s/imposto(Valor ICMS + ValorFuncep) | OPERACIONAL | — |
| PERCPROVPART | NUMBER(5,2) | Percentual provisório de partilha de ICMS | OPERACIONAL | — |
| VLICMSDIFALIQPART | NUMBER(22,6) | Valor de ICMS do diferencial de aliquota da partilha de ICMS | OPERACIONAL | — |
| PERCBASEREDPART | NUMBER(5,2) | Redução aplicada na base de Partilha no pedido | OPERACIONAL | — |
| VLICMSPARTDEST | NUMBER(18,6) | Valor de icms partilha na UF destino | OPERACIONAL | — |
| VLBASEPARTDEST | NUMBER(18,6) | Valor da base de calculo na Uf de destino | OPERACIONAL | — |
| ALIQFCP | NUMBER(18,6) | Aliquota de FCP (fundo de combate a pobreza) | OPERACIONAL | — |
| ALIQINTERNADEST | NUMBER(18,6) | Aliquota de ICMS interna na UF de destino | OPERACIONAL | — |
| VLICMSPARTREM | NUMBER(18,6) | Valor do ICMS de partilha para UF remetente | OPERACIONAL | — |
| ALIQINTERORIGPART | NUMBER(18,6) | Valor de ICMS da UF de origem | OPERACIONAL | — |
| VLIPIPTABELA | NUMBER(18,6) | Valor de IPI relativo ao preço de tabela | OPERACIONAL | — |
| VLIPIPBASERCA | NUMBER(18,6) | Valor de IPI relativo ao preço base RCA | OPERACIONAL | — |
| VLICMSPARTPTABELA | NUMBER(18,6) | Valor ICMS Partilha relativo ao preço de tabela | OPERACIONAL | — |
| VLICMSPARTPBASERCA | NUMBER(18,6) | Valor ICMS Partilha relativo ao preço base RCA | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Código Cest | OPERACIONAL | — |
| QTDIFPESO | NUMBER(18,6) | Diferença entre o peso pedido e o peso real do item. | OPERACIONAL | — |
| MARGEMMIN | NUMBER(18,2) | Margem de lucratividade mínima | OPERACIONAL | — |
| NUMPEDRAS | NUMBER(10,0) | Número do Pedido de Rastreabilidade | OPERACIONAL | — |
| NUMSEQRAS | NUMBER(10,0) | Número de Sequência de Rastreabilidade | OPERACIONAL | — |
| VLBASEPART | NUMBER(18,6) | Valor da base de calculo na Uf de destino | OPERACIONAL | — |
| ALIQFCPPART | NUMBER(18,6) | Percentual do FUNCEP | OPERACIONAL | — |
| ALIQICMSPART | NUMBER(18,6) | Percentual de ICMS na UF Destino | OPERACIONAL | — |
| VLACRESPART | NUMBER(18,6) | Valor a ser acrescido ao Preço s/imposto(Valor ICMS + ValorFuncep) | OPERACIONAL | — |
| ORIGMERCTRIB | VARCHAR2(1) | Código de origem da mercadoria para geração da situação tributária | OPERACIONAL | — |
| CODFIGVENDATRIANGULAR | NUMBER(4,0) | Define o código da figura tributaria para venda triangular | OPERACIONAL | — |
| NUMOSSERVICO | NUMBER(6,0) | numero da ordem de serviço | OPERACIONAL | — |
| CODBARRABALANCA | VARCHAR2(100) | Código de barra enviado pela balança | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Define o CFOP do item no pedido | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Define o CST do item no pedido | OPERACIONAL | — |
| VERSAOSERVICOPARTILHA | VARCHAR2(10) | Versão do servido de ICMS Partilha | OPERACIONAL | — |
| VLTOTSERVICO | NUMBER(12,6) | VALOR TOTAL DO SERVIÇO DO PRODUTO NO PEDIDO | OPERACIONAL | — |
| PRODUZIR_TINTA | VARCHAR2(1) | Produzir Tinta Manipulada | OPERACIONAL | — |
| QTMINATACVENDA | NUMBER(18,6) | Qt. Min de Atacado do produto durante a venda | OPERACIONAL | — |
| TIPODESCATACVENDA | VARCHAR2(1) | Tipo de desconto de atacado utilizado na venda | OPERACIONAL | — |
| CODDESCONTOSIMULADOR | NUMBER(8,0) | Indica o código do desconto de simulador no item | OPERACIONAL | — |
| PRODIMPORTADOPEPS | VARCHAR2(1) | Produto Importado PEPS | OPERACIONAL | — |
| NUMTRANSENTPEPS | NUMBER(10,0) | Transação de Entrada PEPS | OPERACIONAL | — |
| PTABELAFABRICAZFM | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Indica o código do supervisor por item | OPERACIONAL | [PCSUPERV](../core/PCSUPERV.md) (lógica) |
| VLDESCCARCACA | NUMBER(18,6) | Desconto concedido na venda com a promessa de entrega de carcaça | OPERACIONAL | — |
| DEVOLUCAOCARCACA | VARCHAR2(1) | Identifica se existe promessa de devolução de carcaça ou não | OPERACIONAL | — |
| NUMCHAVEEXP | VARCHAR2(44) | Número da Chave de acesso da Nfe recebida para exportação | OPERACIONAL | — |
| NUMDRAWBACK | NUMBER(11,0) | Número do ato concessório do Drawback | OPERACIONAL | — |
| NUMREGEXP | NUMBER(12,0) | Número do registro de Exportação | OPERACIONAL | — |
| CODOFERTA | NUMBER(6,0) | Código da oferta programada utilizado na venda. | OPERACIONAL | — |
| CNPJFABRICANTE | VARCHAR2(18) | CNPJ do fabricante da mercadoria. | OPERACIONAL | — |
| FABRICANTE | VARCHAR2(60) | Nome do fabricante da mercadoria | OPERACIONAL | — |
| INDESCALARELEVANTE | VARCHAR2(1) | Defini se a mercadoria é de escala relevante. | OPERACIONAL | — |
| CODBENEFICIOFISCAL | VARCHAR2(10) | Codigo beneficio fiscal fonecido para o item | OPERACIONAL | — |
| CODAGREGACAO | VARCHAR2(20) | Código de agregação do produto | OPERACIONAL | — |
| FATCONVCOMBO | NUMBER(18,6) | Indica o fator de conversão informado para inclusão do combo | OPERACIONAL | — |
| TIPOCOMBO | VARCHAR2(1) | Identifica se o compo 'A - Ativando campanha ' ou 'C - Combo Contínuo' | OPERACIONAL | — |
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
| BRINDEVAREJO | VARCHAR2(1) | BRINDE DA ROTINA 2046 | OPERACIONAL | — |
| UTILIZOUMOTORCALCULO | VARCHAR2(1) | Indica se o produto teve o seu cálculo de impostos feitos pelo motor de cálculo | OPERACIONAL | — |
| PGLP | NUMBER(7,4) | Percentual GLP derivado de petróleo | OPERACIONAL | — |
| PGNN | NUMBER(7,4) | Percentual Gás natural nacional | OPERACIONAL | — |
| PGNI | NUMBER(7,4) | Percentual gás natural importado | OPERACIONAL | — |
| VPART | NUMBER(23,10) | Deve ser informado neste campo o valor por quilograma sem ICMS. | OPERACIONAL | — |
| ANP | NUMBER(9,0) | Código do produto na Agência Nacional de Petróleo | OPERACIONAL | — |
| DESCANP | VARCHAR2(95) | Descrição do Produto na Agência Nacional de Petróleo | OPERACIONAL | — |
| NUMSEQITEMBRINDE | NUMBER(20,0) | NÚMERO SEQUENCIAL DO ITEM QUE ORIGINOU O BRINDE | OPERACIONAL | — |
| QTORIGTV8 | NUMBER(22,6) | Quantidade orignal do pedido de venda TV8 | OPERACIONAL | — |
| CUPOMDESCONTO | VARCHAR2(50) | Cupom de desconto motor de oferta varejo | OPERACIONAL | — |
| CODCUPOMDESCONTO | VARCHAR2(15) | Cod. Cupom de desconto motor de oferta varejo | OPERACIONAL | — |
| BAIXAQTFRENTELOJA | VARCHAR2(1) | Identifica baixa de estoque na loja ou no deposito | OPERACIONAL | — |
| CODMAQUINA | NUMBER(4,0) | CÓDIGO DA MÁQUINA | OPERACIONAL | — |
| NUMVERBACAMPANHA | NUMBER(8,0) | Nr. da verba atribuída a campanha. | OPERACIONAL | — |
| PERCCUSTFORNEC | NUMBER(12,4) | Percentual custeado pelo fornecedor. | OPERACIONAL | — |
| VLCUSTFORNEC | NUMBER(18,6) | Valor unitário custeado pelo fornecedor. | OPERACIONAL | — |
| CODPRECOCESTA | NUMBER(22,0) | Código do preço fixo da cesta básica. | OPERACIONAL | — |
| DTCONSOLIDACAOAUXPRO | DATE | Data de consolidação do estoque na PCAUXPRO | OPERACIONAL | — |
| IDREMESSAWEB | NUMBER(22,0) | id da remessa web quando pedido for multi remessa | OPERACIONAL | — |
| POSICAOCFAT | VARCHAR2(3) | Posição do Item na Trarnsferência CFAT (AF ou em nulo = Aguarda Iniciar processo Faturamento CFAT, SR = Gerou Saída da Filial Retira, EVE = Entrou na Filial Venda, SVE = Gerou Saída da Filial Venda, EVI = Entrou na Filial Virtual, F = Pedido foi faturado) | OPERACIONAL | — |
| REGIMEESPISENSTFONTE | VARCHAR2(1) | Regime Especial Isenção ST Fonte | OPERACIONAL | — |
| OBSERVACAOSTFONTE | VARCHAR2(2000) | Observação do ST Fonte | OPERACIONAL | — |
| CODCONFIGFUNCEPMED | NUMBER(4,0) | Código Config. FECP Farma | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código do Depósito da Filial de Venda | OPERACIONAL | — |
| CODFORMULACMV | VARCHAR2(200) | Código da fórmula do CMV | OPERACIONAL | — |
| FATORGRAMATURALICIT | NUMBER(30,16) | Fator da Gramatura | OPERACIONAL | — |
| NUMPEDCLI | VARCHAR2(15) | Número Pedido Cliente | OPERACIONAL | — |
| NUMLOTEPROMOCAOMED | VARCHAR2(15) | Lote da Promoção para indução do lote | OPERACIONAL | — |
| CODIGOINTEGRACAOWMS | VARCHAR2(20) | código da integração do WMS | OPERACIONAL | — |
| NUMVIASMAPASEPRI | NUMBER(3,0) | Número de vias para o mapa de separação dos itens com retira imediata. | OPERACIONAL | — |
| NUMEMPENHO | VARCHAR2(20) | Número do Empenho | OPERACIONAL | — |
| CODEDITAL | NUMBER(9,0) | Código do Edital | OPERACIONAL | — |
| LOTECONTRATO | VARCHAR2(10) | Lote do Item do edital | OPERACIONAL | — |
| PRECOSEMIMPOSTO | NUMBER(18,6) | Campo que define o preço sem imposto do item | OPERACIONAL | — |
| VLDESCCMVPROMOCAOMED | NUMBER(18,6) | Vl. Verba Fornec. Promocao | OPERACIONAL | — |
| BCSTRETANTERIOR | NUMBER(18,6) | Base de calculo do ST recolhido anteriormente | OPERACIONAL | — |
| VLICMSSUBSTITUTOANTERIOR | NUMBER(18,6) | Valor do ICMS substituto recolhido anteriormente | OPERACIONAL | — |
| VLICMSSTRETANTERIOR | NUMBER(18,6) | Valor do ST recolhido anteriormente | OPERACIONAL | — |
| NUMSEQORIG | NUMBER(20,0) | Sequência original para auxiliar no desdobramento na atribuição de lotes pela 930 | OPERACIONAL | — |
| USACASHBACK | VARCHAR2(1) | Indica que o % informado PERDESCBOLETO  é relacionado a CASHBACK. | OPERACIONAL | — |
| QBCMONORET | NUMBER(18,6) | Base mono ret | OPERACIONAL | — |
| ADREMICMSRET | NUMBER(18,6) | Icms retido | OPERACIONAL | — |
| VICMSMONORET | NUMBER(18,6) | Valor ICMS mono ret | OPERACIONAL | — |
| VLIPISUPENSO | NUMBER(18,6) | Valor de IPI Suspenso | OPERACIONAL | — |
| VLIISUSPENSO | NUMBER(18,6) | Valor de II Suspenso | OPERACIONAL | — |
| CODBENEFICIOFISCALCOMPLE | VARCHAR2(100) | Código do benefício fiscal complementar | OPERACIONAL | — |
| INDDEDUZDESONERACAO | NUMBER(1,0) | Identifica se houve ou não desoneração ( 0 -sem desoneração / 1 - com desoneração). | OPERACIONAL | — |
| QTCOMBOVIRTUAL | NUMBER(12,4) | Quantidade de Combo Utilizado da Campanha de Desconto | OPERACIONAL | — |
| CUSTOULTENTFISCAL | NUMBER(18,3) | Custo Patrimonial | OPERACIONAL | — |
| CODIGOTRIBUTACAOIS | NUMBER(10,0) | Código da tributação IS cadastrada na rotina 4000 PCTRIBUTACAO. | OPERACIONAL | — |
| CSTIS | VARCHAR2(3) | Código de Situação Tributária do Imposto Seletivo E | OPERACIONAL | — |
| CCLASSTRIBIS | VARCHAR2(6) | Código de Classificação Tributária do Imposto Seletivo | OPERACIONAL | — |
| VLBASEIS | NUMBER(23,10) | Valor da Base de Cálculo do Imposto Seletivo | OPERACIONAL | — |
| ALIQIS | NUMBER(18,6) | Alíquota do Imposto Seletivo | OPERACIONAL | — |
| ALIQESPECIFICAIS | NUMBER(7,4) | Alíquota específica por unidade de medida apropriada | OPERACIONAL | — |
| VLIS | NUMBER(18,6) | Valor do Imposto Seletivo | OPERACIONAL | — |
| CODIGOTRIBUTACAOCBSIBS | NUMBER(10,0) | Código da figura tributária na Rotina 4000 | OPERACIONAL | — |
| CSTIBSCBS | VARCHAR2(3) | CST de IBS e CBS | OPERACIONAL | — |
| CCLASSTRIBIBSCBS | VARCHAR2(6) | CClassTrib IBS e CBS | OPERACIONAL | — |
| VLBASEIBSCBS | NUMBER(23,10) | Base CBS | OPERACIONAL | — |
| IBSUF | NUMBER(7,4) | Alíquota do IBS de competência das UF | OPERACIONAL | — |
| PDIFIBSUF | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| VDIFIBSUF | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PREDALIQIBSUF | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| PALIQEFETIBSUF | NUMBER(7,4) | Alíquota Efetiva do IBS de competência das UF que será aplicada a Base de Cálculo | OPERACIONAL | — |
| VIBSUF | NUMBER(23,10) | Valor do IBS de competência da UF | OPERACIONAL | — |
| PIBSMUN | NUMBER(7,4) | Alíquota do IBS de competência do município | OPERACIONAL | — |
| PDIFIBSMUN | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| VDIFIBSMUN | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PREDALIQIBSMUN | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| PALIQEFETIBSMUN | NUMBER(7,4) | Alíquota Efetiva do IBS de competência do Município que será aplicada a Base de Cálculo | OPERACIONAL | — |
| VIBSMUN | NUMBER(23,10) | Valor do IBS de competência do Município | OPERACIONAL | — |
| ALIQCBS | NUMBER(18,6) | Alíquota CBS | OPERACIONAL | — |
| PDIFCBS | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| VDIFCBS | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PREDALIQCBS | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| PALIQEFETCBS | NUMBER(7,4) | Alíquota Efetiva da CBS que será aplicada a Base de Cálculo | OPERACIONAL | — |
| VLCBS | NUMBER(23,10) | Valor da CBS | OPERACIONAL | — |
| CSTTRIBREG | VARCHAR2(3) | Código de Situação Tributária do IBS e CBS | OPERACIONAL | — |
| CCLASSTRIBREG | VARCHAR2(6) | Código de Classificação Tributária do IBS e CBS | OPERACIONAL | — |
| PALIQEFETREGIBSUF | NUMBER(7,4) | Valor da alíquota do IBS da UF | OPERACIONAL | — |
| VTRIBREGIBSUF | NUMBER(23,10) | Valor do Tributo do IBS da UF | OPERACIONAL | — |
| ALIQEFETREGIBSMUN | NUMBER(7,4) | Valor da alíquota do IBS do Município | OPERACIONAL | — |
| VTRIBREGIBSMUN | NUMBER(23,10) | Valor do Tributo do IBS do Município | OPERACIONAL | — |
| PALIQEFETREGCBS | NUMBER(7,2) | Valor da alíquota da CBS | OPERACIONAL | — |
| VTRIBREGCBS | NUMBER(23,10) | Valor do Tributo da CBS | OPERACIONAL | — |
| PIBSUFCOMPRAGOV | NUMBER(7,4) | Alíquota do IBS de competência do Estado para compra governamental | OPERACIONAL | — |
| VIBSUFCOMPRAGOV | NUMBER(23,10) | Valor do Tributo do IBS da UF calculado  para compra governamental | OPERACIONAL | — |
| PIBSMUNCOMPRAGOV | NUMBER(7,4) | Alíquota do IBS de competência do Município para compra governamental | OPERACIONAL | — |
| VIBSMUNCOMPRAGOV | NUMBER(23,10) | Valor do Tributo do IBS do Município calculado para compra governamental | OPERACIONAL | — |
| PCBGCOMPRAGOV | NUMBER(7,4) | Alíquota da CBS para compra governamental | OPERACIONAL | — |
| VCBSCOMPRAGOV | NUMBER(23,10) | Valor do Tributo da CBS calculado para compra governamental | OPERACIONAL | — |
| PERDESCMAXCAMPANHA | NUMBER(18,6) | Percentual máximo da política utilizada | OPERACIONAL | — |
| PERDESCCAMPANHA | NUMBER(18,6) | Percentual informado pelo usuário | OPERACIONAL | — |
| PBASECAMPANHA | NUMBER(18,6) | Preço de venda aplicado caso não houvesse nenhuma política | OPERACIONAL | — |
| PRECOFIXOCAMPANHA | NUMBER(18,6) | Preço de venda partindo da política da 357, sem outra política de desconto | OPERACIONAL | — |
| ALIQIBS | NUMBER(23,10) | Aliquota para calculo do valor IBS | OPERACIONAL | — |
| BASECBS | NUMBER(18,6) | Valor base para calculo do valor CBS | OPERACIONAL | — |
| BASEIBS | NUMBER(18,6) | Valor base para calculo do valor IBS | OPERACIONAL | — |
| BASEIS | NUMBER(18,6) | Valor base para calculo do valor IS | OPERACIONAL | — |
| VLIBS | NUMBER(18,6) | Valor do imposto IBS | OPERACIONAL | — |
| CODCBS | NUMBER(10,0) | Código da tributação do imposto CBS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| CODIBS | NUMBER(10,0) | Código da tributação do imposto IBS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| CODIS | NUMBER(10,0) | Código da tributação do imposto IS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| VLCBSPTABELA | NUMBER(18,6) | Valor do imposto CBS aplicado no preço de tabela | OPERACIONAL | — |
| VLIBSPTABELA | NUMBER(18,6) | Valor do imposto IBS aplicado no preço de tabela | OPERACIONAL | — |
| VLISPTABELA | NUMBER(18,6) | Valor do imposto IS aplicado no preço de tabela | OPERACIONAL | — |
| VLCBSPBASERCA | NUMBER(18,6) | Valor do imposto CBS aplicado no preço base do RCA | OPERACIONAL | — |
| VLIBSPBASERCA | NUMBER(18,6) | Valor do imposto IBS aplicado no preço base do RCA | OPERACIONAL | — |
| VLISPBASERCA | NUMBER(18,6) | Valor do imposto IS aplicado no preço base do RCA | OPERACIONAL | — |
| PRECOUTILIZADONFE | VARCHAR2(1) | Preço a ser utilizado | OPERACIONAL | — |
| PERMITIRCUMULATIVIDADEVERBACMV | VARCHAR2(1) | Indica que se item, ao ser processado, estava com o parâmetro S ou N para uso de Cumulatividade de Verbas. | OPERACIONAL | — |
| VENDAPBM | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CPFRESPTECNICOAGRIGOLA | VARCHAR2(11) | CPF Responsável Técnico Agrícola | OPERACIONAL | — |
| NUMRECEITUARIOAGRICOLA | VARCHAR2(30) | Número Receituário Agrícola | OPERACIONAL | — |
| CPFRESPTECNICOAGRICOLA | VARCHAR2(11) | CPF Responsável Técnico Agrícola | OPERACIONAL | — |
| RETORNO_SERVICO_CBS | CLOB | Retorno CBS | OPERACIONAL | — |
| RETORNO_SERVICO_IBS | CLOB | Retorno IBS | OPERACIONAL | — |
| RETORNO_SERVICO_IS | CLOB | Retorno IS | OPERACIONAL | — |
| VLBASEIPI | NUMBER(18,6) | Valor base de IPI | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Relacionamentos principais:**
  - Cabeçalho do pedido: `PCPEDI.NUMPED = PCPEDC.NUMPED`
  - Produto: `PCPEDI.CODPROD = PCPRODUT.CODPROD` (peso/volume total do item: `NVL(PCPRODUT.VOLUME, 0) * NVL(PCPEDI.QT, 0)`)
  - Carregamento: `PCPEDI.NUMCAR = PCCARREG.NUMCAR`
- **Quantidades e preços:** `QT` > 0 indica quantidade pedida válida; evite somar itens de pedidos cancelados juntando com `PCPEDC` (`DTCANCEL IS NULL`).

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
