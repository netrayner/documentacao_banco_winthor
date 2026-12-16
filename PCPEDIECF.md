# 📊 Tabela: PCPEDIECF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| EXPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCCX | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXA | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| QT | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| ST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERDESC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTFALTA | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PORIGINAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCBASEREDSTFONTE | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCIPI | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCBASEREDST | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERFRETECMV | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(16,0) | Sem descrição | OPERACIONAL | — |
| PERCOM | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOCONT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| POSICAO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| POSICAORETORNO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODECF | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| VLDESCRODAPE | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLACRESCRODAPE | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCBASERED | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERCICM | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMREPOSICAO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| TRUNCARITEM | VARCHAR2(1) | Para correção de diferenças de truncamento/arredondamento no subtotal do item das impressoras fiscais. | OPERACIONAL | — |
| TIPOENTREGA | VARCHAR2(2) | Indica o tipo de entrega do produto. | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Indica o codigo da filial retira. | OPERACIONAL | — |
| CUSTOFINEST | NUMBER(18,6) | Campo para registrar o custo financeiro original do produto. | OPERACIONAL | — |
| ROTINALANC | NUMBER(6,0) | Indica a rotina que incluiu o item da venda. | OPERACIONAL | — |
| BASEICST | NUMBER(18,6) | Indica a base de calculo para o ST. | OPERACIONAL | — |
| IVA | NUMBER(8,4) | Indica a base do IVA. | OPERACIONAL | — |
| ALIQICMS1 | NUMBER(8,4) | Indica a aliquota ICMS1. | OPERACIONAL | — |
| ALIQICMS2 | NUMBER(8,4) | Indica a aliquota ICMS2. | OPERACIONAL | — |
| PAUTA | NUMBER(8,4) | Indica o valor da pauta. | OPERACIONAL | — |
| LOGERRO | VARCHAR2(2000) | Gravação de Log de Erro. | OPERACIONAL | — |
| VLBASEIPI | NUMBER(18,6) | Base de IPI. | OPERACIONAL | — |
| PERCISS | NUMBER(8,4) | Aliquota de ISS. | OPERACIONAL | — |
| VLISS | NUMBER(18,6) | Valor do ISS. | OPERACIONAL | — |
| BCISS | NUMBER(18,6) | Base de ISS. | OPERACIONAL | — |
| BASEICMS | NUMBER(18,6) | Base de ICMS. | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situação tributária. | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Código Fiscal. | OPERACIONAL | — |
| PERPIS | NUMBER(6,2) | %PIS. | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Vlaor de PIS. | OPERACIONAL | — |
| PERCOFINS | NUMBER(8,2) | %COFINS. | OPERACIONAL | — |
| VLCOFINS | NUMBER(18,6) | Valor COFINS. | OPERACIONAL | — |
| PERCDESCPIS | NUMBER(12,4) | % Desc. PIS. | OPERACIONAL | — |
| PERCDESCCOFINS | NUMBER(12,4) | % Desc. COFINS. | OPERACIONAL | — |
| VLDESCREDUCAOPIS | NUMBER(24,6) | VL. Redução PIS. | OPERACIONAL | — |
| VLDESCREDUCAOCOFINS | NUMBER(24,6) | VL.Redução COFINS. | OPERACIONAL | — |
| BASEDIFALIQUOTAS | NUMBER(24,6) | Base. | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(16,4) | % Diferecencial de Alíquotas. | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Valor do diferencial de Alíquotas. | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data em que a exportação do BD local ocorreu. | OPERACIONAL | — |
| QTUNITEMB | NUMBER(18,6) | Gravação do fator de conversão da embalagem. | OPERACIONAL | — |
| PERACRESCIMOCUSTO | NUMBER(8,4) | Percentual acréscimo custo. | OPERACIONAL | — |
| CODICMTAB | NUMBER(8,4) | Valor do imposto Estadual. | OPERACIONAL | — |
| TXVENDA | NUMBER(8,6) | Valor do imposto Federal. | OPERACIONAL | — |
| PBASERCA | NUMBER(18,6) | Preço base RCA. | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(255) | Código Md-5 | OPERACIONAL | — |
| NUMCCF | NUMBER(8,0) | Número do CCF | OPERACIONAL | — |
| NUMCOO | NUMBER(8,0) | Número do COO | OPERACIONAL | — |
| TOTALIZADOR | VARCHAR2(7) | Totalizador ato cotepe | OPERACIONAL | — |
| BRINDE | VARCHAR2(1) | Produto Brinde | OPERACIONAL | — |
| VLDESCORGAOPUB | NUMBER(8,2) | Desconto para orgão público. | OPERACIONAL | — |
| CODIGOBRINDE | NUMBER(4,0) | Código do Brinde | OPERACIONAL | — |
| CODCAMPANHA | NUMBER(8,0) | Código que referencia o brinde de um produto | OPERACIONAL | — |
| NUMLISTA | NUMBER(6,0) | Número da Lista de Presente | OPERACIONAL | — |
| TIPOMERC | VARCHAR2(2) | Tipo do Produto | OPERACIONAL | — |
| VLSUBTOTITEM | NUMBER(18,2) | Valor total do item do pedido. | OPERACIONAL | — |
| ORIGMERCTRIB | VARCHAR2(1) | Origem da mercadoria. | OPERACIONAL | — |
| VLITEMTRIBUTOS | NUMBER(18,6) | Valor dos impostos do item. | OPERACIONAL | — |
| PERCTRIBUTOS | NUMBER(4,2) | Percentual a ser calculado sobre o item. | OPERACIONAL | — |
| NUMSERIE | VARCHAR2(30) | Número de série do produto. | OPERACIONAL | — |
| VLDESCSOCIOTORCEDOR | NUMBER(18,2) | Desconto Sóscio Torcedor | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(20,6) | Valor base pis/cofins | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Cod. Situação tributaria PIS / COFINS | OPERACIONAL | — |
| NUMSEQORIG | NUMBER(20,0) | Número sequencial do item | OPERACIONAL | — |
| POSSUICOMPLEMENTO | VARCHAR2(1) | Possui complemento. | OPERACIONAL | — |
| PERCIPIECF | NUMBER(12,4) | Percentual de IPI | OPERACIONAL | — |
| VLIPIECF | NUMBER(18,6) | Valor do IPI | OPERACIONAL | — |
| BASEIPIECF | NUMBER(18,6) | Base de cálculo do IPI | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(20) | Número de lote | OPERACIONAL | — |
| CODCONTROLEVASILHAME | NUMBER(8,0) | Código de controle do vasilhame | OPERACIONAL | — |
| CODVASILHAMEECF | NUMBER(8,0) | Código do vasilhame | OPERACIONAL | — |
| QTSAIDAVASILHAME | NUMBER(8,0) | Quantidade de saída de vasilhames | OPERACIONAL | — |
| QTVENDIDAVASILHAME | NUMBER(8,0) | Quantidade de vasilhames vendidos | OPERACIONAL | — |
| VLACRESCVASILHAME | NUMBER(18,6) | Valor total de acrescímo de vasilhames | OPERACIONAL | — |
| PVENDAVASILHAME | NUMBER(18,6) | Preço unitário de acrescíemo por vasilhame | OPERACIONAL | — |
| NUMSERIESAT | VARCHAR2(13) | Número de série equipamento SAT | OPERACIONAL | — |
| PISCOFINSDEDUZIDO | VARCHAR2(1) | PIS/COFINS deduzido do valor do produto | OPERACIONAL | — |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código da tributação PISCOFINS | OPERACIONAL | — |
| USAPISCOFINSLIT | VARCHAR2(1) | Usa PIS/COFINS por litragem | OPERACIONAL | — |
| ALIQREDUCAOPIS | NUMBER(12,4) | Aliquota de redução PIS | OPERACIONAL | — |
| ALIQREDUCAOCOFINS | NUMBER(12,4) | Aliquota de redução PISCOFINS | OPERACIONAL | — |
| ENVIARALIQREDUCAOPISCOFINS | VARCHAR2(1) | Enviar aliquita redução PISCOFINS | OPERACIONAL | — |
| VLCREDPIS | NUMBER(18,6) | Valor de crédito PIS | OPERACIONAL | — |
| VLCREDCOFINS | NUMBER(18,6) | Valor de crédito COFINS | OPERACIONAL | — |
| PERDIFERIMENTOICMS | NUMBER(8,4) | Percentual diferimento ICMS. | OPERACIONAL | — |
| QTLITRAGEM | NUMBER(18,2) | Qt. Litragem. | OPERACIONAL | — |
| VLRICMSSIMPLESNAC | NUMBER(18,2) | Valor ICMS simples nacional. | OPERACIONAL | — |
| PERCICMSSIMPLESNAC | NUMBER(18,2) | Percentual ICMS simples nacional. | OPERACIONAL | — |
| VLITEMTRIBUTOSESTADUAL | NUMBER(18,6) | Valor dos tributos estaduais do item | OPERACIONAL | — |
| ALIQINTERNADEST | NUMBER(18,6) | Aliquota de ICMS interna na UF de destino | OPERACIONAL | — |
| ALIQFCP | NUMBER(18,6) | Aliquota de FCP (fundo de combate a pobreza) | OPERACIONAL | — |
| VLBASEPART | NUMBER(18,6) | Valor da base de calculo na UF de origem | OPERACIONAL | — |
| VLICMSPARTREM | NUMBER(18,6) | Valor de ICMS de partilha remetente | OPERACIONAL | — |
| VLBASEPARTDEST | NUMBER(18,6) | Valor da base de calculo na UF de destino | OPERACIONAL | — |
| VLFCPPART | NUMBER(18,6) | Valor do FUNCEP | OPERACIONAL | — |
| VLICMSPARTDEST | NUMBER(18,6) | Valor do ICMS Interestadual para a UF Destino | OPERACIONAL | — |
| PERCPROVPART | NUMBER(5,2) | Percentual provisório de partilha de ICMS | OPERACIONAL | — |
| VLICMSDIFALIQPART | NUMBER(22,6) | Valor de ICMS do diferencial de aliquota da partilha de ICMS | OPERACIONAL | — |
| VLICMSPART | NUMBER(18,6) | Valor de ICMS de partilha (valor que deverá ser utilizado para acrescer o valor do produto) | OPERACIONAL | — |
| PERCBASEREDPART | NUMBER(5,2) | Percentual de redução da base de calculo para partilha de ICMS. | OPERACIONAL | — |
| PERCABASEREDPART | NUMBER(5,2) | Percentual de redução da base de cálculo para partilha do ICMS | OPERACIONAL | — |
| ALIQINTERORIGPART | NUMBER(18,6) | Valor de ICMS da UF de origem | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Código Cest do Item | OPERACIONAL | — |
| PERDESCCUSTO | NUMBER(8,4) | Percentual de desconto do custo | OPERACIONAL | — |
| CODBARRABALANCA | VARCHAR2(100) | Código de barra enviado pela balança | OPERACIONAL | — |
| VERSAOSERVICOPARTILHA | VARCHAR2(10) | Versão do servido de ICMS Partilha | OPERACIONAL | — |
| QTMINATACVENDA | NUMBER(18,6) | Qt. Min de Atacado do produto durante a venda | OPERACIONAL | — |
| TIPODESCATACVENDA | VARCHAR2(1) | Tipo de desconto de atacado utilizado na venda | OPERACIONAL | — |
| DESCRICAOPAF | VARCHAR2(200) | Descrição do produto que apareceu na tela | OPERACIONAL | — |
| VLDESCICMISENCAO | NUMBER(18,6) | VALOR DESONERAÇÃO IMPOSTO | OPERACIONAL | — |
| CODMOTIVOICMSDESONERADO | NUMBER(3,0) | MOTIVO DESONERAÇÃO DE IMPOSTO | OPERACIONAL | — |
| PERDESCISENTOICMS | NUMBER(4,2) | % DESCONTO ISENÇÃO ICMS | OPERACIONAL | — |
| CODOFERTA | NUMBER(6,0) | Código da oferta programada utilizado na venda. | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| VLITEM | NUMBER(22,6) | Valor líquido do item com desconto e/ou acréscimo, sem a aplicação do desconto/acréscimo do rodapé | OPERACIONAL | — |
| CODBENEFICIOFISCAL | VARCHAR2(10) | Codigo do beneficio fiscal utilizado na UF | OPERACIONAL | — |
| CODAGREGACAO | VARCHAR2(20) | Código de agregação do fabrincante da mercadoria. | OPERACIONAL | — |
| FABRICANTE | VARCHAR2(60) | Nome do fabricante da mercadoria | OPERACIONAL | — |
| CNPJFABRICANTE | VARCHAR2(18) | CNPJ do fabricante da mercadoria. | OPERACIONAL | — |
| INDESCALARELEVANTE | VARCHAR2(1) | Defini se a mercadoria é de escala relevante. | OPERACIONAL | — |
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
| PGLP | NUMBER(7,4) | Sem descrição | OPERACIONAL | — |
| PGNN | NUMBER(7,4) | Sem descrição | OPERACIONAL | — |
| PGNI | NUMBER(7,4) | Sem descrição | OPERACIONAL | — |
| VPART | NUMBER(23,10) | Deve ser informado neste campo o valor por quilograma sem ICMS. | OPERACIONAL | — |
| ANP | NUMBER(9,0) | Código do produto na Agência Nacional de Petróleo | OPERACIONAL | — |
| DESCANP | VARCHAR2(95) | Descrição do Produto na Agência Nacional de Petróleo | OPERACIONAL | — |
| VALORULTENT | NUMBER(18,6) | Valor da ultima entrada | OPERACIONAL | — |
| CUSTOULTENT | NUMBER(18,6) | custo da ultima entrada | OPERACIONAL | — |
| UTILIZOUMOTORCALCULO | VARCHAR2(1) | Define se utilizou o motor de fórmula no calculo do funcep | OPERACIONAL | — |
| PERCREDBASEEFET | NUMBER(8,4) | Percentual de redução de base de calculo efetiva | OPERACIONAL | — |
| VLBASEEFET | NUMBER(18,6) | Valor da base de calculo efetiva | OPERACIONAL | — |
| PERCICMSEFET | NUMBER(8,4) | Percentual do ICMS efetivo | OPERACIONAL | — |
| VLICMSEFET | NUMBER(18,6) | Valor do ICMS efetivo | OPERACIONAL | — |
| CUPOMDESCONTO | VARCHAR2(50) | Cupom de desconto motor de oferta varejo | OPERACIONAL | — |
| CODCUPOMDESCONTO | VARCHAR2(50) | Cod. Cupom de desconto motor de oferta varejo | OPERACIONAL | — |
| OFERTATERCEIROSPROCESSADA | VARCHAR2(1) | Indica se a oferta foi processada ou não pelo motor | OPERACIONAL | — |
| VLDESCFIN | NUMBER(18,6) | Descontos no item | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(18,6) | Acréscimos no item | OPERACIONAL | — |
| BASEICMSBCR | NUMBER(18,6) | Base ICMS Substituido | OPERACIONAL | — |
| VLICMSBCR | NUMBER(10,2) | Valor ICMS Substituido | OPERACIONAL | — |
| ALIQICMS1RET | NUMBER(12,4) | Aliquota ICMS retido | OPERACIONAL | — |
| ORIGEMITEM | VARCHAR2(2) | Origem do item inserido na venda | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor do produto | OPERACIONAL | — |
| VLDESCSUFRAMA | NUMBER(18,6) | Valor desconto suframa | OPERACIONAL | — |
| VLDESCITEM | NUMBER(18,6) | Valor do desconto concedido no item | OPERACIONAL | — |
| USAUNIDADEMASTER | VARCHAR2(1) | Indica se o produto foi gravado para respeitar a quantidade master ou não | OPERACIONAL | — |
| EXCLUIRICMSBASEPISCOFINS | VARCHAR2(1) | Excluir ICMS da base do Pis e Cofins | OPERACIONAL | — |
| PERCREDBASCALPC | NUMBER(12,4) | PERCREDBASCALPC | OPERACIONAL | — |
| QBCMONORET | NUMBER(21,10) | Informar a base de cálculo do ICMS retida anteriormente em quantidade (tributada) conforme unidade de medida estabelecida na legislação. | OPERACIONAL | — |
| ADREMICMSRET | NUMBER(7,4) | Alíquota ad rem do imposto retido anteriormente estabelecida em legislação para o produto. | OPERACIONAL | — |
| VICMSMONORET | NUMBER(23,10) | Valor do ICMS retido anteriormente obtido pela multiplicação da alíquota ad rem pela quantidade do produto conforme unidade de medida estabelecida em legislação. | OPERACIONAL | — |
| CODBENEFICIOFISCALCOMPLE | VARCHAR2(100) | Código benefício fiscal complementar | OPERACIONAL | — |
| VLPISRETORGPUB | NUMBER(18,6) | Coluna para gravação do VLPISRETORGPUB | OPERACIONAL | — |
| VLCOFINSRETORGPUB | NUMBER(18,6) | Coluna para gravar o VLCOFINSRETORGPUB | OPERACIONAL | — |
| VLIRPJRETORGPUB | NUMBER(18,6) | Coluna para gravar o VLIRPJRETORGPUB | OPERACIONAL | — |
| VLCSLLRETORGPUB | NUMBER(18,6) | Coluna para gravar o VLCSLLRETORGPUB | OPERACIONAL | — |
| INDDEDUZDESONERACAO | NUMBER(1,0) | Identifica se houve ou não desoneração ( 0 -sem desnoneração / 1 - com desoneração). | OPERACIONAL | — |
| CUSTOULTENTFISCAL | NUMBER(18,6) | Custo Patrimonial | OPERACIONAL | — |
| CUSTOFISCAL | NUMBER(18,6) | Custo fiscal | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código do Depósito da Filial de Venda | OPERACIONAL | — |
| ALIQCBS | NUMBER(10,4) | Alíquota percentual da CBS. | OPERACIONAL | — |
| VLCBS | NUMBER(23,10) | Valor da CBS calculado. | OPERACIONAL | — |
| CODIGOTRIBUTACAOIS | NUMBER(10,0) | Código da tributação IS cadastrada na rotina 4000 PCTRIBUTACAO. | OPERACIONAL | — |
| CSTIS | VARCHAR2(3) | Código de Situação Tributária específico do Imposto Seletivo. | OPERACIONAL | — |
| CCLASSTRIBIS | VARCHAR2(6) | Código de Classificação Tributária do Imposto Seletivo. | OPERACIONAL | — |
| VLBASEIS | NUMBER(23,10) | Valor da Base de Cálculo do Imposto Seletivo. | OPERACIONAL | — |
| ALIQIS | NUMBER(10,4) | Alíquota percentual do Imposto Seletivo. | OPERACIONAL | — |
| VLIS | NUMBER(18,6) | Valor do Imposto Seletivo calculado. | OPERACIONAL | — |
| ALIQESPECIFICAIS | NUMBER(10,4) | Alíquota específica do Imposto Seletivo, utilizada em casos onde a tributação é baseada em unidades de medida específicas. | OPERACIONAL | — |
| PRECOUTILIZADONFE | VARCHAR2(2) | Preço a ser utilizado na nfe | OPERACIONAL | — |
| UNIDADETRIB | VARCHAR2(6) | Unidade medida tributável | OPERACIONAL | — |
| XML_QTRIB | NUMBER(18,6) | Quantidade tributária | OPERACIONAL | — |
| CODIGOTRIBUTACAOCBSIBS | NUMBER(10,0) | Código da figura tributária na Rotina 4000 | OPERACIONAL | — |
| CSTIBSCBS | VARCHAR2(3) | CST de IBS e CBS | OPERACIONAL | — |
| CCLASSTRIBIBSCBS | VARCHAR2(6) | CClassTrib IBS e CBS | OPERACIONAL | — |
| VLBASEIBSCBS | NUMBER(23,10) | Base IBS e CBS | OPERACIONAL | — |
| IBSUF | NUMBER(7,4) | Alíquota do IBS de competência das UF | OPERACIONAL | — |
| PDIFIBSUF | NUMBER(7,4) | Percentual do diferimento IBS UF | OPERACIONAL | — |
| VDIFIBSUF | NUMBER(23,10) | Valor do Diferimento IBS UF | OPERACIONAL | — |
| PREDALIQIBSUF | NUMBER(7,4) | Percentual da redução de alíquota IBS UF | OPERACIONAL | — |
| PALIQEFETIBSUF | NUMBER(7,4) | Alíquota Efetiva do IBS de competência das UF que será aplicada a Base de Cálculo | OPERACIONAL | — |
| VIBSUF | NUMBER(23,10) | Valor do IBS de competência da UF | OPERACIONAL | — |
| PIBSMUN | NUMBER(7,4) | Alíquota do IBS de competência do Município | OPERACIONAL | — |
| VDIFIBSMUN | NUMBER(23,10) | Valor do Diferimento IBS MUN | OPERACIONAL | — |
| PREDALIQIBSMUN | NUMBER(7,4) | Percentual da redução de alíquota IBS UF | OPERACIONAL | — |
| PALIQEFETIBSMUN | NUMBER(7,4) | Alíquota Efetiva do IBS de competência do Município que será aplicada a Base de Cálculo | OPERACIONAL | — |
| VIBSMUN | NUMBER(23,10) | Valor do IBS de competência do Município | OPERACIONAL | — |
| PDIFCBS | NUMBER(7,4) | Percentual do diferimento CBS | OPERACIONAL | — |
| VDIFCBS | NUMBER(23,10) | Valor do Diferimento CBS | OPERACIONAL | — |
| PREDALIQCBS | NUMBER(7,4) | Percentual da redução de alíquota CBS | OPERACIONAL | — |
| PALIQEFETCBS | NUMBER(7,4) | Alíquota Efetiva da CBS que será aplicada a Base de Cálculo | OPERACIONAL | — |
| PDIFIBSMUN | NUMBER(7,4) | Percentual do diferimento IBS MUN | OPERACIONAL | — |
| CSTTRIBREG | VARCHAR2(3) | Código de Situação Tributária do IBS e CBS | OPERACIONAL | — |
| CCLASSTRIBREG | VARCHAR2(6) | Código de Classificação Tributária do IBS e CBS | OPERACIONAL | — |
| PALIQEFETREGIBSUF | NUMBER(7,4) | Valor da alíquota do IBS da UF | OPERACIONAL | — |
| VTRIBREGIBSUF | NUMBER(23,10) | Valor do Tributo do IBS da UF | OPERACIONAL | — |
| ALIQEFETREGIBSMUN | NUMBER(7,4) | Valor da alíquota do IBS do Município | OPERACIONAL | — |
| VTRIBREGIBSMUN | NUMBER(23,10) | Valor do Tributo do IBS do Município | OPERACIONAL | — |
| PALIQEFETREGCBS | NUMBER(7,4) | Valor da alíquota da CBS | OPERACIONAL | — |
| VTRIBREGCBS | NUMBER(23,10) | Valor do Tributo da CBS | OPERACIONAL | — |
| PIBSUFCOMPRAGOV | NUMBER(7,4) | Alíquota do IBS de competência do Estado para compra governamental | OPERACIONAL | — |
| VIBSUFCOMPRAGOV | NUMBER(23,10) | Valor do Tributo do IBS da UF calculado para compra governamental | OPERACIONAL | — |
| PIBSMUNCOMPRAGOV | NUMBER(7,4) | Alíquota do IBS de competência do Município para compra governamental | OPERACIONAL | — |
| VIBSMUNCOMPRAGOV | NUMBER(23,10) | Valor do Tributo do IBS do Município calculado para compra governamental | OPERACIONAL | — |
| PCBGCOMPRAGOV | NUMBER(7,4) | Alíquota da CBS para compra governamental | OPERACIONAL | — |
| VCBSCOMPRAGOV | NUMBER(23,10) | Valor do Tributo da CBS calculado para compra governamental | OPERACIONAL | — |
| DFEREF_CHAVEACESSO | VARCHAR2(44) | Chave de acesso do DFe Referenciado | OPERACIONAL | — |
| DFEREF_NITEM | NUMBER(3,0) | Sequencial do Item no DFe Referenciado | OPERACIONAL | — |
| IDCANCEL | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERDIFEREIMENTOICMS | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| VENDAPBM | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLICMSDESONERACAO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLFRETE | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLDESCONTOMOTOROFERTA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| BASEBCR | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| STBCR | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
