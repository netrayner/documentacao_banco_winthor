# 📊 Tabela: PCNFBASEPREFAT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ALIQFCP | NUMBER(5,2) | Aliquota de FCP (fundo de combate a pobreza) | OPERACIONAL | — |
| ALIQINTERNADEST | NUMBER(5,2) | Aliquota de ICMS interna na UF de destino | OPERACIONAL | — |
| ALIQINTERORIGPART | NUMBER(18,6) | Valor de ICMS da UF de origem | OPERACIONAL | — |
| ALIQUOTA | NUMBER(5,2) | Valor da aliquota | OPERACIONAL | — |
| CODCONT | NUMBER(10,0) | Código da conta contábil | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Código fiscal | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Data de exportação do servidor | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Data de importação do servidor | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Indica se foi exportado do servidor | OPERACIONAL | — |
| GERAICMSLIVROFISCAL | VARCHAR2(1) | Gera ICMS. | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Indica se foi importado do servidor | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número de transação de entrada | OPERACIONAL | — |
| NUMTRANSPISCOFINS | NUMBER(10,0) | Número de transação de PIS/COFINS. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação de venda | OPERACIONAL | — |
| PERCBASEREDPART | NUMBER(5,2) | Redução aplicada na base de Partilha | OPERACIONAL | — |
| PERCISS | NUMBER(5,2) | Percentual de ISS de serviço de transporte | OPERACIONAL | — |
| PERCPROVPART | NUMBER(5,2) | Percentual provisório de partilha de ICMS | OPERACIONAL | — |
| PERCREDCIMS | NUMBER(5,2) | Porcentagem redução de icms | OPERACIONAL | — |
| PERCREDICMSCUSTO | NUMBER(5,2) | % de dedução do ICMS do frete FOB no cálculo do custo. | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Código de Situação Tributária de Saída/Entrada | OPERACIONAL | — |
| SITTRIBUTIPI | VARCHAR2(3) | Código de Situação Tributária de Saída/Entrada | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo | OPERACIONAL | — |
| VLBASE | NUMBER(12,2) | Valor da base | OPERACIONAL | — |
| VLBASENF | NUMBER(12,2) | Valor da base da nota | OPERACIONAL | — |
| VLBASEPARTDEST | NUMBER(18,6) | Valor da base de calculo na Uf de destino | OPERACIONAL | — |
| VLCONTABIL | NUMBER(12,2) | Valor Contábil para efeito de Cálculo do ICMS | OPERACIONAL | — |
| VLFCPPART | NUMBER(18,6) | Valor do FUNCEP | OPERACIONAL | — |
| VLICMS | NUMBER(12,2) | Valor do ICMS | OPERACIONAL | — |
| VLICMSDIFALIQPART | NUMBER(18,6) | Valor de ICMS do diferencial de aliquota da partilha de ICMS | OPERACIONAL | — |
| VLICMSDIFERIDO | NUMBER(18,6) | Valor do ICMS Diferido. | OPERACIONAL | — |
| VLICMSPART | NUMBER(18,6) | Valor de ICMS de partilha (valor que deverá ser utilizado para acrescer o valor do produto) | OPERACIONAL | — |
| VLICMSPARTDEST | NUMBER(18,6) | Valor do ICMS Interestadual para a UF Destino | OPERACIONAL | — |
| VLICMSPARTREM | NUMBER(18,6) | Valor do ICMS de partilha para UF remetente | OPERACIONAL | — |
| VLISENTAS | NUMBER(12,2) | Valor insento | OPERACIONAL | — |
| VLMEXIVA | NUMBER(12,2) | Valor de IVA informado para NFs de consumo/imobilizado (quando a NF não tem itens). | OPERACIONAL | — |
| DATACONSOLIDACAOPREFAT | DATE | Data Consolidação Pré Faturamento | OPERACIONAL | — |
| CODBENEFICIOFISCAL | VARCHAR2(10) | Código do Benefício Fiscal | OPERACIONAL | — |
| CODPRODAJUSTE | VARCHAR2(12) | Código de produto para NF-e de ajuste FEM | OPERACIONAL | — |
| DESCRICAOPRODAJUSTE | VARCHAR2(120) | Descrição de produto para NF-e de ajuste FEM | OPERACIONAL | — |
| NCMPRODAJUSTE | VARCHAR2(15) | NCM de produto para NF-e de ajuste FEM | OPERACIONAL | — |
| UNIDADEPRODAJUSTE | VARCHAR2(6) | Unidade de produto para NF-e de ajuste FEM | OPERACIONAL | — |
| VLTOTPRODAJUSTE | NUMBER(18,6) | Valor total bruto para NF de ajuste FEM | OPERACIONAL | — |
| PIBSUF | NUMBER(7,4) | Alíquota do IBS Estadual | OPERACIONAL | — |
| CSTIBSCBS | VARCHAR2(3) | Código da Situação Tributária do IBS/CBS | OPERACIONAL | — |
| CCLASSTRIB | VARCHAR2(6) | Código da Classificação Tributária do IBS/CBS | OPERACIONAL | — |
| VBC | NUMBER(15,2) | Valor da Base de cálculo comum a IBS/CBS | OPERACIONAL | — |
| VIBSUF | NUMBER(15,2) | Valor do IBS de competência da UF | OPERACIONAL | — |
| PIBSMUN | NUMBER(7,4) | Alíquota do IBS Municipal | OPERACIONAL | — |
| VIBSMUN | NUMBER(15,2) | Valor do IBS de competência do município | OPERACIONAL | — |
| PCBS | NUMBER(7,4) | Alíquota da CBS | OPERACIONAL | — |
| VCBS | NUMBER(15,2) | Valor da CBS | OPERACIONAL | — |
| PREDALIQ_IBSUF | NUMBER(7,4) | Percentual da redução de Alíquota do cClassTrib referente ao IBSUF | OPERACIONAL | — |
| PALIQEFET_IBSUF | NUMBER(7,4) | Alíquota efetiva do IBS de competência das UF que referente ao IBSUF | OPERACIONAL | — |
| PREDALIQ_IBSMUN | NUMBER(7,4) | Percentual da redução de Alíquota do cClassTrib referente ao IBSMUN | OPERACIONAL | — |
| PALIQEFET_IBSMUN | NUMBER(7,4) | Alíquota efetiva do IBS de competência das UF que referente ao IBSMUN | OPERACIONAL | — |
| PREDALIQ_CBS | NUMBER(7,4) | Percentual da redução de Alíquota do cClassTrib referente ao CBS | OPERACIONAL | — |
| PALIQEFET_CBS | NUMBER(7,4) | Alíquota efetiva do IBS de competência das UF que referente ao CBS | OPERACIONAL | — |
| CSTTRIBREG | VARCHAR2(3) | Código de Situação Tributária do IBS e CBS | OPERACIONAL | — |
| CCLASSTRIBREG | VARCHAR2(6) | Código de Classificação Tributária do IBS e CBS | OPERACIONAL | — |
| PALIQEFETREGIBSUF | NUMBER(7,4) | Valor da alíquota do IBS da UF | OPERACIONAL | — |
| VTRIBREGIBSUF | NUMBER(15,2) | Valor do Tributo do IBS da UF | OPERACIONAL | — |
| PALIQEFETREGIBSMUN | NUMBER(7,4) | Valor da alíquota do IBS do Município | OPERACIONAL | — |
| VTRIBREGIBSMUN | NUMBER(15,2) | Valor do Tributo do IBS do Município | OPERACIONAL | — |
| PALIQEFETREGCBS | NUMBER(7,4) | Valor da alíquota da CBS | OPERACIONAL | — |
| VTRIBREGCBS | NUMBER(15,2) | Valor do Tributo da CBS | OPERACIONAL | — |
| SOMATOTALNF | VARCHAR2(1) | Informar se novos impostos serão somados ao total da nf. | OPERACIONAL | — |
| PALIQIBSUF | NUMBER(7,4) | Alíquota IBS da UF utilizada | OPERACIONAL | — |
| VTRIBIBSUF | NUMBER(15,2) | Valor do Tributo do IBS da UF Valor que seria devido a UF | OPERACIONAL | — |
| PALIQIBSMUN | NUMBER(7,4) | Alíquota IBS do Município utilizada | OPERACIONAL | — |
| VTRIBIBSMUN | NUMBER(15,2) | Valor do Tributo do Município da UF  Valor que seria devido ao Município | OPERACIONAL | — |
| PALIQCBS | NUMBER(7,4) | Alíquota IBS do CBS utilizada | OPERACIONAL | — |
| VTRIBCBS | NUMBER(15,2) | Valor do Tributo da CBS  Valor que seria devido a CBS | OPERACIONAL | — |
| VLTOTALIBS | NUMBER(15,2) | Valor Total IBS | OPERACIONAL | — |
| DFEREF_CHAVEACESSO | VARCHAR2(44) | Chave do documento referenciado | OPERACIONAL | — |
| DFEREF_NITEM | NUMBER(3,0) | NITEMXML documento referenciado | OPERACIONAL | — |
| NITEMDOCREF | NUMBER(38,0) | Armazena o NITEMXML correspondente ao item da NF referenciada | OPERACIONAL | — |
| CHAVEDOCREF | VARCHAR2(60) | Armazena a Chave da NF-e ou CT-e da nota referenciada | OPERACIONAL | — |
| VIBSESTCRED | NUMBER(15,2) | Valor IBS Estorno de Crédito | OPERACIONAL | — |
| VCBSESTCRED | NUMBER(15,2) | Valor CBS Estorno de Crédito | OPERACIONAL | — |
| CTSUBSTITDEICMS | VARCHAR2(1) | Conhecimento Transporte com Substituição de ICMS | OPERACIONAL | — |
| VLIBSAJUSTECOMPET | NUMBER(18,2) | Valor IBS para ajuste de competência | OPERACIONAL | — |
| VLCBSAJUSTECOMPET | NUMBER(18,2) | Valor CBS para ajuste de competência | OPERACIONAL | — |
| COMPETAPURAJUSTE | VARCHAR2(7) | Ano e mês referência do período de apuração para ajuste de competência | OPERACIONAL | — |
| PALIQEFETREGCBSZFM | NUMBER(7,4) | Alíquota Efetiva de Referência da CBS | OPERACIONAL | — |
| VTRIBREGCBSZFM | NUMBER(23,10) | Valor do Tributo Regular da CBS | OPERACIONAL | — |
| VBC_IBS_CBS_JUROS_MULTA | NUMBER(23,10) | Valor base IBS CBS Juros e Multa | OPERACIONAL | — |
| VIBSUF_JUROS_MULTA | NUMBER(23,10) | Valor IBS UF Juros e Multa | OPERACIONAL | — |
| VIBSMUN_JUROS_MULTA | NUMBER(23,10) | Valor IBS Município Juros e Multa | OPERACIONAL | — |
| VLTOTALIBS_JUROS_MULTA | NUMBER(23,10) | Valor Total IBS Juros e Multa | OPERACIONAL | — |
| VCBS_JUROS_MULTA | NUMBER(23,10) | Valor CBS Juros e Multa | OPERACIONAL | — |
| PCBSCOMPRAGOV | NUMBER(7,4) | Perc. CBS Compra Gov. | OPERACIONAL | — |
| VCBSCOMPRAGOV | NUMBER(15,2) | Vl. CBS Compra Gov. | OPERACIONAL | — |
| PIBSUFCOMPRAGOV | NUMBER(7,4) | Perc. IBS UF Compra Gov. | OPERACIONAL | — |
| VIBSUFCOMPRAGOV | NUMBER(15,2) | Vl. IBS UF Compra Gov. | OPERACIONAL | — |
| PIBSMUNCOMPRAGOV | NUMBER(7,4) | Perc. IBS Mun. Compra Gov. | OPERACIONAL | — |
| VIBSMUNCOMPRAGOV | NUMBER(15,2) | Vl. IBS Mun. Compra Gov. | OPERACIONAL | — |
| ALIQEFETREGIBSMUN | NUMBER(7,4) | Alíquota efetiva do IBS de competência dos municípios | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
