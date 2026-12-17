# 📊 Tabela: PCNFBASE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ALIQUOTA | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| VLBASE | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| VLICMS | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODCONT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| VLBASENF | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLISENTAS | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Sem descrição | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Sem descrição | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLMEXIVA | NUMBER(12,2) | Valor de IVA informado para NFs de consumo/imobilizado (quando a NF não tem itens). | OPERACIONAL | — |
| GERAICMSLIVROFISCAL | VARCHAR2(1) | Gera ICMS. | OPERACIONAL | — |
| PERCREDICMSCUSTO | NUMBER(5,2) | % de dedução do ICMS do frete FOB no cálculo do custo. | OPERACIONAL | — |
| VLCONTABIL | NUMBER(12,2) | Valor Contábil para efeito de Cálculo do ICMS | OPERACIONAL | — |
| VLICMSDIFERIDO | NUMBER(18,6) | Valor do ICMS Diferido. | OPERACIONAL | — |
| PERCISS | NUMBER(5,2) | Percentual de ISS de serviço de transporte | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Código de Situação Tributária de Saída/Entrada | OPERACIONAL | — |
| NUMTRANSPISCOFINS | NUMBER(10,0) | Número de transação de PIS/COFINS. | OPERACIONAL | — |
| SITTRIBUTIPI | VARCHAR2(3) | Código de Situação Tributária de Saída/Entrada | OPERACIONAL | — |
| ALIQFCP | NUMBER(5,2) | Aliquota de FCP (fundo de combate a pobreza) | OPERACIONAL | — |
| ALIQINTERNADEST | NUMBER(5,2) | Aliquota de ICMS interna na UF de destino | OPERACIONAL | — |
| VLFCPPART | NUMBER(18,6) | Valor do FUNCEP | OPERACIONAL | — |
| VLICMSPARTDEST | NUMBER(18,6) | Valor do ICMS Interestadual para a UF Destino | OPERACIONAL | — |
| VLICMSPART | NUMBER(18,6) | Valor de ICMS de partilha (valor que deverá ser utilizado para acrescer o valor do produto) | OPERACIONAL | — |
| PERCPROVPART | NUMBER(5,2) | Percentual provisório de partilha de ICMS | OPERACIONAL | — |
| VLICMSDIFALIQPART | NUMBER(18,6) | Valor de ICMS do diferencial de aliquota da partilha de ICMS | OPERACIONAL | — |
| PERCBASEREDPART | NUMBER(5,2) | Redução aplicada na base de Partilha | OPERACIONAL | — |
| VLBASEPARTDEST | NUMBER(18,6) | Valor da base de calculo na Uf de destino | OPERACIONAL | — |
| VLICMSPARTREM | NUMBER(18,6) | Valor do ICMS de partilha para UF remetente | OPERACIONAL | — |
| ALIQINTERORIGPART | NUMBER(18,6) | Valor de ICMS da UF de origem | OPERACIONAL | — |
| PERCREDCIMS | NUMBER(5,2) | Porcentagem redução de icms | OPERACIONAL | — |
| CODCONTACONTSPED | VARCHAR2(255) | Código da conta contábil que será utilizada no sped | OPERACIONAL | — |
| VLCREDICMSPRESUMIDO | NUMBER(12,2) | Valor de credito icms retido para ct-e | OPERACIONAL | — |
| DATACONSOLIDACAOPREFAT | DATE | Data consolidação Pré-Faturamento | OPERACIONAL | — |
| PAUTA | NUMBER(18,6) | Valor de pauta do ICMS | OPERACIONAL | — |
| ALIQUOTARED | NUMBER(12,4) | Alíquota de redução do ICMS | OPERACIONAL | — |
| CODBENEFICIOFISCAL | VARCHAR2(10) | Código do Benefício Fiscal | OPERACIONAL | — |
| VLBASEFCPICMS | NUMBER(18,6) | Valor da base de calculo do Fundo de Combate a Pobreza | OPERACIONAL | — |
| ALIQICMSFECP | NUMBER(12,4) | Percentual do fundo de combate a pobreza ST | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor do fundo de combate a pobreza ST | OPERACIONAL | — |
| VLBASEFCPST | NUMBER(18,6) | Valor de base de calculo do fundo de combate a pobreza ST | OPERACIONAL | — |
| PERCFCPST | NUMBER(18,6) | Percentual do FCP em relação ao ST | OPERACIONAL | — |
| VLFCPST | NUMBER(18,6) | Valor do FCP em relação ao ST (deverá calcular autómatico Base x Aliquota) | OPERACIONAL | — |
| VLBCFCPSTRET | NUMBER(18,6) | Valor da base de calculo do FCP retido anteriormente por ST | OPERACIONAL | — |
| PERFCPSTRET | NUMBER(12,4) | Percentual do FCP retido anteriormente por ST | OPERACIONAL | — |
| VLFCPSTRET | NUMBER(18,6) | Valor do FCP retido por ST | OPERACIONAL | — |
| CODPRODAJUSTE | VARCHAR2(12) | Código de produto para NF-e de ajuste FEM | OPERACIONAL | — |
| DESCRICAOPRODAJUSTE | VARCHAR2(120) | Descrição de produto para NF-e de ajuste FEM | OPERACIONAL | — |
| NCMPRODAJUSTE | VARCHAR2(15) | NCM de produto para NF-e de ajuste FEM | OPERACIONAL | — |
| UNIDADEPRODAJUSTE | VARCHAR2(6) | Unidade de produto para NF-e de ajuste FEM | OPERACIONAL | — |
| VLTOTPRODAJUSTE | NUMBER(18,6) | Valor total bruto para NF de ajuste FEM | OPERACIONAL | — |
| CSTTRIBREG | VARCHAR2(3) | Código de Situação Tributária, indicando o tratamento fiscal do produto ou serviço no momento da sua tributação. | OPERACIONAL | — |
| CCLASSTRIBREG | VARCHAR2(6) | Código de Classificação de Tributo, utilizado para identificar o tipo de tributo que está sendo aplicado | OPERACIONAL | — |
| PALIQEFETREGIBSUF | NUMBER(7,4) | Percentual da alíquota efetiva do IBS, de competência dos estados e do Distrito Federal | OPERACIONAL | — |
| VTRIBREGIBSUF | NUMBER(15,2) | Valor do imposto (IBS) de competência dos estados e do Distrito Federal | OPERACIONAL | — |
| ALIQEFETREGIBSMUN | NUMBER(7,4) | Alíquota efetiva do IBS de competência dos municípios | OPERACIONAL | — |
| VTRIBREGIBSMUN | NUMBER(15,2) | Valor do imposto (IBS) de competência dos municípios | OPERACIONAL | — |
| PALIQEFETREGCBS | NUMBER(7,4) | Percentual da alíquota efetiva da CBS, de competência da União | OPERACIONAL | — |
| VTRIBREGCBS | NUMBER(15,2) | Valor do imposto (CBS) de competência da União. | OPERACIONAL | — |
| CSTIBSCBS | VARCHAR2(3) | CST IBS/CBS - CST único para os dois impostos* | OPERACIONAL | — |
| CCLASSTRIB | VARCHAR2(6) | Código de Classificação de Tributo, utilizado para identificar o tipo de tributo que está sendo aplicado | OPERACIONAL | — |
| VBC | NUMBER(15,2) | Valor da Base de cálculo comum a IBS/CBS | OPERACIONAL | — |
| PIBSUF | NUMBER(7,4) | Alíquota do IBS Estadual | OPERACIONAL | — |
| VIBSUF | NUMBER(15,2) | Valor do IBS de competência da UF | OPERACIONAL | — |
| PREDALIQ | NUMBER(7,4) | Percentual da redução de Alíquota do cClassTrib | OPERACIONAL | — |
| PALIQEFET | NUMBER(7,4) | Alíquota efetiva do CBS de competência das UF que será aplicada a base de cálculo | OPERACIONAL | — |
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
| PALIQEFETREGIBSMUN | NUMBER(7,4) | Valor da alíquota do IBS do Município | OPERACIONAL | — |
| SOMATOTALNF | VARCHAR2(1) | Informar se novos impostos serão somados ao total da nf. | OPERACIONAL | — |
| VLTOTALIBS | NUMBER(15,2) | Valor total de IBS | OPERACIONAL | — |
| PALIQIBSUF | NUMBER(7,4) | Alíquota IBS da UF utilizada | OPERACIONAL | — |
| VTRIBIBSUF | NUMBER(15,2) | Valor do Tributo do IBS da UF Valor que seria devido a UF | OPERACIONAL | — |
| PALIQIBSMUN | NUMBER(7,4) | Alíquota IBS do Município utilizada | OPERACIONAL | — |
| VTRIBIBSMUN | NUMBER(15,2) | Valor do Tributo do Município da UF  Valor que seria devido ao Município | OPERACIONAL | — |
| PALIQCBS | NUMBER(7,4) | Alíquota IBS do CBS utilizada | OPERACIONAL | — |
| VTRIBCBS | NUMBER(15,2) | Valor do Tributo da CBS  Valor que seria devido a CBS | OPERACIONAL | — |
| CODANPAJUSTE | VARCHAR2(9) | Código ANP | OPERACIONAL | — |
| DESCCOMBAJUSTE | VARCHAR2(95) | Descrição do combustível | OPERACIONAL | — |
| CODCOMBPREPAJUSTE | VARCHAR2(9) | Código de combustível preponderante | OPERACIONAL | — |
| DFEREF_CHAVEACESSO | VARCHAR2(44) | Chave do documento referenciado | OPERACIONAL | — |
| DFEREF_NITEM | NUMBER(3,0) | NITEMXML documento referenciado | OPERACIONAL | — |
| NITEMDOCREF | NUMBER(38,0) | Armazena o NITEMXML correspondente ao item da NF referenciada | OPERACIONAL | — |
| CHAVEDOCREF | VARCHAR2(60) | Armazena a Chave da NF-e ou CT-e da nota referenciada | OPERACIONAL | — |
| VIBSESTCRED | NUMBER(15,2) | Valor IBS Estorno de Crédito | OPERACIONAL | — |
| VCBSESTCRED | NUMBER(15,2) | Valor CBS Estorno de Crédito | OPERACIONAL | — |
| CTSUBSTITDEICMS | VARCHAR2(1) | Conhecimento Transporte com Substituição de ICMS | OPERACIONAL | — |
| VLIBSAJUSTECOMPET | NUMBER(18,2) | Valor do IBS para ajuste de competência | OPERACIONAL | — |
| VLCBSAJUSTECOMPET | NUMBER(18,2) | Valor do CBS para ajuste de competência | OPERACIONAL | — |
| COMPETAPURAJUSTE | VARCHAR2(7) | Ano e mês referência do período de apuração para ajuste de competência | OPERACIONAL | — |
| PALIQEFETREGCBSZFM | NUMBER(7,4) | Alíquota Efetiva de Referência da CBS | OPERACIONAL | — |
| VTRIBREGCBSZFM | NUMBER(23,10) | Valor do Tributo Regular da CBS | OPERACIONAL | — |
| VBC_IBS_CBS_JUROS_MULTA | NUMBER(23,10) | Valor base IBS CBS Juros e Multa | OPERACIONAL | — |
| VIBSUF_JUROS_MULTA | NUMBER(23,10) | Valor IBS UF Juros e Multa | OPERACIONAL | — |
| VIBSMUN_JUROS_MULTA | NUMBER(23,10) | Valor IBS Município Juros e Multa | OPERACIONAL | — |
| VLTOTALIBS_JUROS_MULTA | NUMBER(23,10) | Valor Total IBS Juros e Multa | OPERACIONAL | — |
| VCBS_JUROS_MULTA | NUMBER(23,10) | Valor CBS Juros e Multa | OPERACIONAL | — |
| VCBSCOMPRAGOV | NUMBER(15,2) | Vl. CBS Compra Gov. | OPERACIONAL | — |
| PIBSUFCOMPRAGOV | NUMBER(7,4) | Perc. IBS UF Compra Gov. | OPERACIONAL | — |
| VIBSUFCOMPRAGOV | NUMBER(15,2) | Vl. IBS UF Compra Gov. | OPERACIONAL | — |
| PIBSMUNCOMPRAGOV | NUMBER(7,4) | Perc. IBS Mun. Compra Gov. | OPERACIONAL | — |
| VIBSMUNCOMPRAGOV | NUMBER(15,2) | Vl. IBS Mun. Compra Gov. | OPERACIONAL | — |
| PCBSCOMPRAGOV | NUMBER(7,4) | Perc. CBS Compra Gov. | OPERACIONAL | — |
| VICMSPREVISTO | NUMBER(13,2) | Valor do ICMS que incidirá no momento do fornecimento futuro | OPERACIONAL | — |
| CATIVSN | VARCHAR2(2) | Código de atividade do Simples Nacional para apuração do IBS/CBS (NT 2026.005) | OPERACIONAL | — |
| PIBSSN | NUMBER(7,4) | Alíquota efetiva do IBS para os Optantes do Simples Nacional (NT 2026.005) | OPERACIONAL | — |
| VIBSSN | NUMBER(13,2) | Valor do IBS para os Optantes do Simples Nacional (NT 2026.005) | OPERACIONAL | — |
| PCBSSN | NUMBER(7,4) | Alíquota efetiva da CBS para os Optantes do Simples Nacional (NT 2026.005) | OPERACIONAL | — |
| VCBSSN | NUMBER(13,2) | Valor da CBS para os Optantes do Simples Nacional (NT 2026.005) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
