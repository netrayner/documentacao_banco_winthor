# 📊 Tabela: PCMOVCIAP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENT | NUMBER(10,0) | Numero de transação. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto. | OPERACIONAL | — |
| CODFISCAL | NUMBER(6,0) | CFOP do item. | OPERACIONAL | — |
| VLITEM | NUMBER(18,2) | Valor do item. | OPERACIONAL | — |
| ALIQICMSINT | NUMBER(5,2) | Aliquota Interna. | OPERACIONAL | — |
| ALIQICMSEXT | NUMBER(5,2) | Aliquota externa. | OPERACIONAL | — |
| VLCREDITO | NUMBER(18,6) | Valor de Crédito. | OPERACIONAL | — |
| VLDIFALIQUOTA | NUMBER(18,6) | Valor do Dif. De aliquota | OPERACIONAL | — |
| QTCONT | NUMBER(16,4) | Indica a quantidade. | OPERACIONAL | — |
| PUNITCONT | NUMBER(18,6) | Indica o valor unitário. | OPERACIONAL | — |
| VLDESCONTO | NUMBER(18,6) | Indica o valor do desconto do item. | OPERACIONAL | — |
| NUMPATRIMONIO | VARCHAR2(20) | Indica o número do patrimônio. | OPERACIONAL | — |
| DATABAIXA | DATE | Indica a data da baixa. | OPERACIONAL | — |
| TIPOBAIXA | VARCHAR2(2) | Indica o tipo da baixa. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Indica o númerro transação de venda. | OPERACIONAL | — |
| TAXADEPRECIACAO | NUMBER(10,2) | Indica a taxa de depreciação. | OPERACIONAL | — |
| VLRATUALBEM | NUMBER(22,2) | Indica o valor atual do bem. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código fornecedor. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da Nota Fiscal. | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Códio da operação. | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Preço de tabela do produto. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial. | OPERACIONAL | — |
| CODCLI | NUMBER(8,0) | Código do Cliente. | OPERACIONAL | — |
| CUSTOFIN | NUMBER(18,6) | Custo Financeiro. | OPERACIONAL | — |
| CUSTOCONT | NUMBER(18,6) | Custo Contábil. | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Custo Real. | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situação tributária. | OPERACIONAL | — |
| BASEICMS | NUMBER(18,6) | Base do ICMS. | OPERACIONAL | — |
| ST | NUMBER(18,6) | Substituição Tributária. | OPERACIONAL | — |
| BASEICST | NUMBER(18,6) | Valor Base de Substituição de Tributação. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código Funcionário. | OPERACIONAL | — |
| PERCFRETE | NUMBER(12,4) | Percentual do Frete. | OPERACIONAL | — |
| VLFRETE | NUMBER(18,6) | Valor do Frete. | OPERACIONAL | — |
| PERCOUTRASDESP | NUMBER(12,4) | Percentual Outras Despesas. | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(18,6) | Valor Outras Despesas. | OPERACIONAL | — |
| IVA | NUMBER(8,4) | Percentual IVA. | OPERACIONAL | — |
| PAUTA | NUMBER(8,4) | Valor de Pauta. | OPERACIONAL | — |
| ALIQICMS1 | NUMBER(12,4) | Alíquota de ICMS Interna. | OPERACIONAL | — |
| ALIQICMS2 | NUMBER(12,4) | Alíquota de ICMS Externa. | OPERACIONAL | — |
| PERCBASERED | NUMBER(8,4) | Percentual de Base de Redução. | OPERACIONAL | — |
| CUSTOREALSEMST | NUMBER(18,6) | Custo Real sem ST. | OPERACIONAL | — |
| VLSUFRAMA | NUMBER(18,6) | Valor Suframa. | OPERACIONAL | — |
| PERCSUFRAMA | NUMBER(12,4) | Percentual Suframa. | OPERACIONAL | — |
| GERAICMSLIVROFISCAL | VARCHAR2(1) | Gera ICMS no Livro Fiscal. | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Custo de Reposição. | OPERACIONAL | — |
| CUSTOREPANT | NUMBER(18,6) | Custo Reposição Anterior. | OPERACIONAL | — |
| QTDTRANSFERIDA | NUMBER(16,4) | Quantidade transferida do bem. | OPERACIONAL | — |
| TIPOMOVBEM | VARCHAR2(2) | Tipo de movimentação do bem. | OPERACIONAL | — |
| GERADOCONTASPAGAR | VARCHAR2(1) | Gerado contas a pagar para NF. | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Valor seguro do item da NF. | OPERACIONAL | — |
| DESCCOMPLEMENTAR | VARCHAR2(1500) | Descrição complementar para entrada do bem. | OPERACIONAL | — |
| VLIPI | NUMBER(16,6) | Valor do IPI do patrimônio. | OPERACIONAL | — |
| VLBASEIPI | NUMBER(16,6) | Valor base do IPI. | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Valor de Substituição de Tributação. | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(22,6) | Valor base Pis/Cofins. | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Percentual Pis. | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Valor Pis. | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Percentual Cofins. | OPERACIONAL | — |
| VLCOFINS | NUMBER(18,6) | Valor Cofins. | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Cód. Sit. Trib. Pis/Cofins. | OPERACIONAL | — |
| QTBAIXADOS | NUMBER(18,6) | Quantidade de itens dos Bens Patrimoniais Baixada | OPERACIONAL | — |
| VLRDEPRECIAR | NUMBER(22,2) | Valor a depreciar do bem | OPERACIONAL | — |
| VLICMS | NUMBER(22,6) | Valor do ICMS do Produto | OPERACIONAL | — |
| MODBCICMS | VARCHAR2(1) | Modalidade de Redução da Base de Cálculo do ST | OPERACIONAL | — |
| PERCBASEREDST | NUMBER(8,4) | Percentual de Redução do ST | OPERACIONAL | — |
| MOTDESICMS | VARCHAR2(1) | Motivo da Desoneração do ICMS | OPERACIONAL | — |
| PERCICMSSIMPLESNAC | NUMBER(8,4) | Percentual de ICMS Simples Nacional | OPERACIONAL | — |
| PERCIPI | NUMBER(8,4) | Percentual de IPI | OPERACIONAL | — |
| LEASING | VARCHAR2(1) | Determina se o bem foi adiquirido via operação de leasing | OPERACIONAL | — |
| SEQUENCIA | NUMBER(10,0) | Sequencia de individualização | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento | OPERACIONAL | — |
| QTMESESCREDCIAP | NUMBER(4,0) | Qtd. Meses para aproveitamento do crédito CIAP. | OPERACIONAL | — |
| CODSITTRIBIPI | NUMBER(3,0) | Situação Tributária do IPI | OPERACIONAL | — |
| TIPOMERC | VARCHAR2(2) | Tipo de mercadoria do CIAP | OPERACIONAL | — |
| NUMSEQ | NUMBER(10,0) | Sequência | OPERACIONAL | — |
| DTMOV | DATE | Data da movimentação | OPERACIONAL | — |
| ROTINALANC | NUMBER(4,0) | Rotina cadastro | OPERACIONAL | — |
| APLICREDBASEIVAPLIQ | VARCHAR2(1) | Aplica redução IVA sob pliquido | OPERACIONAL | — |
| APLICPERCIVAPAUTA | VARCHAR2(1) | Aplica IVA sob pauta | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Pis/Cofins retido | OPERACIONAL | — |
| NUMSEQPED | NUMBER(10,0) | Sequência do pedido | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |
| PERCDESC | NUMBER(12,4) | Percentual de desconto | OPERACIONAL | — |
| PLIQUIDO | NUMBER(18,6) | Preço liquido | OPERACIONAL | — |
| PERCSEGURO | NUMBER(12,4) | Alíquota de seguro | OPERACIONAL | — |
| PERCDESPDENTRONF | NUMBER(12,4) | Alíquota de outras despesas | OPERACIONAL | — |
| VLDESPDENTRONF | NUMBER(18,6) | Valor de outras despesas | OPERACIONAL | — |
| VLPAUTAIPI | NUMBER(18,6) | Pauta de IPI | OPERACIONAL | — |
| TIPOCALCST | VARCHAR2(1) | Tipo do calculo do ST | OPERACIONAL | — |
| PERCIVA | NUMBER(12,4) | Alíquota de IVA | OPERACIONAL | — |
| REDBASEIVA | NUMBER(12,4) | Redução de IVA | OPERACIONAL | — |
| VLADICIONALBCST | NUMBER(18,6) | Valor adicional na base do ST | OPERACIONAL | — |
| REDBASEALIQEXT | NUMBER(12,4) | Redução da alíquota externa | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | Percentual de ST | OPERACIONAL | — |
| VLPAUTAICMS | NUMBER(18,6) | Pauta de ICMS | OPERACIONAL | — |
| PERCICM | NUMBER(12,4) | Alíquota de ICMS | OPERACIONAL | — |
| PERCICMRED | NUMBER(12,4) | Alíquota de redução ICMS | OPERACIONAL | — |
| PERCREDICMS | NUMBER(12,4) | Alíquota de Créd. ICMS | OPERACIONAL | — |
| VLCREDICMS | NUMBER(18,6) | Valor de Créd. ICMS | OPERACIONAL | — |
| PERCCREDICMPRESUMIDO | NUMBER(12,4) | Alíquota ICMS presumido | OPERACIONAL | — |
| VLCREDPRESUMIDO | NUMBER(18,6) | Valor ICMS presumido | OPERACIONAL | — |
| VLPAUTAPISCOFINS | NUMBER(18,6) | Pauta Pis/Cofins | OPERACIONAL | — |
| VLCREDPIS | NUMBER(18,6) | Valor Pis | OPERACIONAL | — |
| VLCREDCOFINS | NUMBER(18,6) | Valor Cofins | OPERACIONAL | — |
| NCM | VARCHAR2(15) | Nomenclatura Comum do Mercosul | OPERACIONAL | — |
| CODPRODIMOPRI | NUMBER(6,0) | Código de produto do bem imobilizado principal. | OPERACIONAL | — |
| MOVBCICMSST | VARCHAR2(1) | Modalidade de Base de Cálculo do ICMS ST | OPERACIONAL | — |
| CODMOTIVOICMSDESONERADO | VARCHAR2(2) | Código do Motivo Desoneração do ICMS | OPERACIONAL | — |
| VLICMSDESONERACAO | NUMBER(18,6) | Valor do ICMS Desonerado | OPERACIONAL | — |
| DESCRFUNCAOBEM | VARCHAR2(255) | Descrição da função do bem na atividade do estabelecimento | OPERACIONAL | — |
| CODENQIPI | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| VLBASECALCUFDEST | NUMBER(15,2) | Valor da base de cálculo na UF de Destino | OPERACIONAL | — |
| PERCPROVICMSPART | NUMBER(17,4) | Percentual Provisório de ICMS partilha | OPERACIONAL | — |
| VLRELFCPOBREZA | NUMBER(15,2) | Valor Relativo ao Fundo de Combate a Pobreza | OPERACIONAL | — |
| VLICMSINTERUFDEST | NUMBER(15,2) | Valor do ICMS Interestadual para a UF de Destino | OPERACIONAL | — |
| VLICMSINTERUFREMT | NUMBER(15,2) | Valor do ICMS Interestadual para a UF do Remetente | OPERACIONAL | — |
| PERCCFCPUFDEST | NUMBER(7,4) | Percentual de combate ao fundo de combate a pobreza na UF Destino | OPERACIONAL | — |
| PERCICMSUFDEST | NUMBER(7,4) | Percentual de ICMS na UF de Destino | OPERACIONAL | — |
| VLBASEPARTDEST | NUMBER(18,6) | Valor da base de calculo na UF de Destino | OPERACIONAL | — |
| ALIQFCP | NUMBER(18,6) | Aliquota de FCP(Fundo de combate a pobreza) | OPERACIONAL | — |
| ALIQINTERNADEST | NUMBER(18,6) | Aliquota de ICMS interna na UF de destino. | OPERACIONAL | — |
| PERCPROVPART | NUMBER(5,2) | Percentual Provisório de partilha de ICMS | OPERACIONAL | — |
| VLFCPPART | NUMBER(18,6) | Valor Relativo ao Fundo de Combate a Pobreza | OPERACIONAL | — |
| VLICMSPARTDEST | NUMBER(18,6) | Valor do ICMS Interestadual para a UF de Destino | OPERACIONAL | — |
| VLICMSPARTREM | NUMBER(18,6) | Valor do ICMS Interestadual para a UF do Remetente | OPERACIONAL | — |
| VLICMSDIFALIQPART | NUMBER(22,6) | Valor de ICMS do diferencial de aliquota da partilha de ICMS | OPERACIONAL | — |
| VLICMSPART | NUMBER(18,6) | Valor de ICMS de partilha (valor que deverá ser utilizado para acrescer o valor do produto) | OPERACIONAL | — |
| PERCBASEREDPART | NUMBER(7,2) | Redução aplicada na base de Partilha na nota | OPERACIONAL | — |
| ALIQINTERORIGPART | NUMBER(18,6) | Valor de ICMS da UF de origem | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Código do Cest | OPERACIONAL | — |
| VLBASEDIFALIQ | NUMBER(18,6) | Valor Base de Cálculo do Diferencial de Alíquota | OPERACIONAL | — |
| ORIGMERCTRIB | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| GRAVADOUNITARIO | VARCHAR2(1) | Valores referentes ao produto imobilizado foi gravado unitário | OPERACIONAL | — |
| CODIGOCENTROCUSTO | VARCHAR2(40) | Código do centro de custo. | OPERACIONAL | — |
| GERACREDITOCIAP | VARCHAR2(1) | Gera credito CIAP para opção FR - Frete | OPERACIONAL | — |
| BASECALCFCP | NUMBER(18,6) | Bas. Calc. FCP | OPERACIONAL | — |
| PERCFCP | NUMBER(18,6) | %FCP (percentual do fundo de combate a pobreza) | OPERACIONAL | — |
| VLFCP | NUMBER(18,6) | VL FCP (Valor do FCP) - deverá calcular automático (Base x alíquota) | OPERACIONAL | — |
| BASECALCFCPST | NUMBER(18,6) | Bas. Calc. FCP ST (valor da base de calculo em relação ao ST) | OPERACIONAL | — |
| PERCFCPST | NUMBER(18,6) | %FCP ST (percentual do FCP em relação ao ST) | OPERACIONAL | — |
| VLFCPST | NUMBER(18,6) | VL. FCP ST (valor do FCP em relação ao ST) - deverá calcular automático (Base x alíquota) | OPERACIONAL | — |
| CUSTOULTIMAENTRADA | NUMBER(18,6) | Custo da ultima entrada | OPERACIONAL | — |
| CUSTOULTIMAENTRADAANTERIOR | NUMBER(18,6) | Custo da ultima entrada anterior | OPERACIONAL | — |
| CUSTOFINANCEIROANTERIOR | NUMBER(18,6) | Custo financeiro anterior | OPERACIONAL | — |
| CODFUNCBENEFICIADO | NUMBER(8,0) | Funcionário Beneficiado | OPERACIONAL | — |
| NUMEROSOLICITACAO | NUMBER(10,0) | Número da solicitação | OPERACIONAL | — |
| PERACRESCIMOFUNCEP | NUMBER(12,4) | Percentual do Fundo de Combate a Pobreza ICMS | OPERACIONAL | — |
| VLACRESCIMOFUNCEP | NUMBER(18,6) | Valor do Fundo de Combate a Pobreza ICMS | OPERACIONAL | — |
| VLBASEFCPST | NUMBER(18,6) | Valor de base de calculo do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLBASEFCPICMS | NUMBER(18,6) | Valor da base de calculo do Fundo de Combate a Pobreza | OPERACIONAL | — |
| ALIQICMSFECP | NUMBER(12,4) | Percentual do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| PERCICMSDIFERIDO | NUMBER(12,4) | Percentual de ICMS Diferido | OPERACIONAL | — |
| VLICMSDIFERIDO | NUMBER(22,6) | Valor do ICMS Diferido (Valor do ICMS da Operação x Percentual de ICMS Diferido) | OPERACIONAL | — |
| VLICMSDEVIDO | NUMBER(22,6) | Valor do ICMS Devido (Valor do ICMS da Operação - Valor do ICMS Diferido) | OPERACIONAL | — |
| CODBENEFICIOFISCAL | VARCHAR2(10) | Código do beneficio fiscal utilizado na UF | OPERACIONAL | — |
| CODAGREGACAO | VARCHAR2(20) | Código de agregação do produto | OPERACIONAL | — |
| VLBCFCPSTRET | NUMBER(18,6) | Valor da base de calculo do FCP retido anteriormente por ST | OPERACIONAL | — |
| PERFCPSTRET | NUMBER(12,4) | Percentual do FCP retido anteriormente por Substituição Tributaria | OPERACIONAL | — |
| VLFCPSTRET | NUMBER(18,6) | Valor do FCP retido por Substituição Tributária | OPERACIONAL | — |
| PERFCPSN | NUMBER(12,4) | Aliquota aplicável de cálculo do crédito(SIMPLES NACIONAL) | OPERACIONAL | — |
| VLCREDFCPICMSSN | NUMBER(18,6) | Valor crédito do ICMS que pode ser aproveitado nos termos do art. 23 da LC 123 (SIMPLES NACIONAL) | OPERACIONAL | — |
| CODCONTACONTSPED | VARCHAR2(255) | Código da conta contábil que será utilizada no sped | OPERACIONAL | — |
| INDESCALARELEVANTE | VARCHAR2(1) | Indicador de Escala Relevante | OPERACIONAL | — |
| CNPJFABRICANTE | VARCHAR2(14) | CNPJ do Fabricante da Mercadoria | OPERACIONAL | — |
| RAZAOSOCIALFABRICANTE | VARCHAR2(60) | Razão Social do Fabricante | OPERACIONAL | — |
| PERCREDBASEEFET | NUMBER(8,4) | Percentual de redução de base de calculo efetiva | OPERACIONAL | — |
| VLBASEEFET | NUMBER(18,6) | Valor da base de calculo efetiva | OPERACIONAL | — |
| PERCICMSEFET | NUMBER(8,4) | Percentual do ICMS efetivo | OPERACIONAL | — |
| VLICMSEFET | NUMBER(18,6) | Valor do ICMS efetivo | OPERACIONAL | — |
| BASEDIFALIQUOTAS | NUMBER(18,6) | Base de calculo diferencial de aliquota | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(12,4) | Percentual do diferencial de aliquota | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Valor do diferencial de aliquota | OPERACIONAL | — |
| BASEICMSBCR | NUMBER(18,6) | Base ICMS BCR | OPERACIONAL | — |
| VLICMSBCR | NUMBER(10,2) | Valor ICMS BCR | OPERACIONAL | — |
| VLIPIOUTRAS | NUMBER(18,6) | Valor IPI Outras | OPERACIONAL | — |
| VLIPIDEVFORNEC | NUMBER(18,6) | Valor IPI Devolução Fornecedor | OPERACIONAL | — |
| DTHRORDENACAO | DATE | Ordenação do registro por Data e hora | OPERACIONAL | — |
| NUMEROSOLICITACAOORIGEM | NUMBER(10,0) | Número da solicitação de origem | OPERACIONAL | — |
| DTTERMINOCIAP | DATE | Data para determinar o final da depreciação | OPERACIONAL | — |
| DESCRICAONFE | VARCHAR2(120) | DESCRIÇÃO DO ITEM CONFORME XML | OPERACIONAL | — |
| ITEMDUPLICADO | VARCHAR2(1) | Indica se o produto recebeu duas ou mais entradas em uma mesma transação, ao preencher este campo o campo CODPRODSEQ deve conter o seu sub identificador sequencial. | OPERACIONAL | — |
| CODPRODSEQ | VARCHAR2(17) | Esta coluna diferencia um produto que recebeu mais de uma entrada em uma mesma transação, quando esse campo estiver preenchido o  ITEMDUPLICADO deve estar com o valor S | OPERACIONAL | — |
| NUMSEQENT | NUMBER(5,0) | Sequencial de itens da nota | OPERACIONAL | — |
| UNIDADECOMERCIAL | VARCHAR2(6) | Unidade comercial do produto | OPERACIONAL | — |
| XML_QTRIB | NUMBER(18,6) | Quantidade tributada do item no Danfe | OPERACIONAL | — |
| XML_QCOM | NUMBER(18,6) | Quantidade comercial do item no Danfe | OPERACIONAL | — |
| ALIQICMSFCPST | NUMBER(12,4) | COLUNA QUE DEFINE A ALIQUOTA DE ICMS DO FECP ST | OPERACIONAL | — |
| UTRIB | VARCHAR2(12) | Unidade Tributável | OPERACIONAL | — |
| QBCMONO | NUMBER(22,10) | BC do icms próprio | OPERACIONAL | — |
| ADREMICMS | NUMBER(12,4) | Alíquota ad rem do ICMS | OPERACIONAL | — |
| VICMSMONO | NUMBER(22,10) | Valor do ICMS próprio | OPERACIONAL | — |
| QBCMONORETEN | NUMBER(22,10) | BC do ICMS sujeito a retenção | OPERACIONAL | — |
| ADREMICMSRETEN | NUMBER(12,4) | Alíquota ad rem do ICMS | OPERACIONAL | — |
| VICMSMONORETEN | NUMBER(22,10) | Valor do ICMS com retenção | OPERACIONAL | — |
| PREDADREM | NUMBER(12,4) | Percentual de redução da alíquota adremICMS | OPERACIONAL | — |
| MOTREDADREM | VARCHAR2(1) | Motivo da redução do adrem | OPERACIONAL | — |
| QBCMONODIF | NUMBER(22,10) | BC do ICMS diferido | OPERACIONAL | — |
| ADREMICMSDIF | NUMBER(12,4) | Alíquota ad rem do ICMS diferido | OPERACIONAL | — |
| VICMSMONODIF | NUMBER(22,10) | Valor do ICMS diferido | OPERACIONAL | — |
| QBCMONORET | NUMBER(22,10) | BC do ICMS retido anteriormente | OPERACIONAL | — |
| ADREMICMSRET | NUMBER(12,4) | Alíquota ad rem do imposto retido anteriormente | OPERACIONAL | — |
| VICMSMONORET | NUMBER(22,10) | Valor do ICMS retido anteriormente | OPERACIONAL | — |
| PERCREDBASEDIFALIQ | NUMBER(18,6) | Percentual de redução na base de cálculo do diferencial de alíquota | OPERACIONAL | — |
| PERREDDIFALIQ | NUMBER(18,6) | % Redução Diferencial de Aliquota | OPERACIONAL | — |
| VLFRETEOUTRAS | NUMBER(18,6) | Valor do Frete Outras | OPERACIONAL | — |
| PGLP | NUMBER(7,4) | Percentual GLP derivado de petróleo | OPERACIONAL | — |
| PGNN | NUMBER(7,4) | Percentual gás natural nacional | OPERACIONAL | — |
| PGNI | NUMBER(7,4) | Percentual gás natural importado | OPERACIONAL | — |
| ALIQCBS | NUMBER(23,10) | Alíquota percentual da CBS. | OPERACIONAL | — |
| VLCBS | NUMBER(23,10) | Valor da CBS calculado. | OPERACIONAL | — |
| VLIBS | NUMBER(23,10) | Valor do IBS calculado. | OPERACIONAL | — |
| CODIGOTRIBUTACAOIS | NUMBER(10,0) | Código da tributação IS cadastrada na rotina 4000 PCTRIBUTACAO. | OPERACIONAL | — |
| CSTIS | VARCHAR2(3) | Código de Situação Tributária específico do Imposto Seletivo. | OPERACIONAL | — |
| CCLASSTRIBIS | VARCHAR2(6) | Código de Classificação Tributária do Imposto Seletivo. | OPERACIONAL | — |
| VLBASEIS | NUMBER(23,10) | Valor da Base de Cálculo do Imposto Seletivo | OPERACIONAL | — |
| ALIQIS | NUMBER(23,10) | Alíquota percentual do Imposto Seletivo | OPERACIONAL | — |
| VLIS | NUMBER(23,10) | Valor do Imposto Seletivo calculado. | OPERACIONAL | — |
| ALIQESPECIFICAIS | NUMBER(23,10) | Alíquota específica do Imposto Seletivo, utilizada em casos onde a tributação é baseada em unidades de medida específicas. | OPERACIONAL | — |
| SOMATOTALNF_CBS | VARCHAR2(1) | Define se o valor do CBS irá somar no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| SOMATOTALNF_IBS | VARCHAR2(1) | Define se irá somar o valor do IBS no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| SOMATOTALNF_IS | VARCHAR2(1) | Define se irá somar o valor do IS no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| CST_IBSCBS | VARCHAR2(5) | Código da Situação Tributária do IBS/CBS | OPERACIONAL | — |
| CCLASSTRIBIBSCBS | VARCHAR2(10) | Classificação tributária do IBS/CBS | OPERACIONAL | — |
| VBASEIBSCBS | NUMBER(23,10) | Valor da base de cálculo do IBS/CBS | OPERACIONAL | — |
| PERREDCBS | NUMBER(23,10) | Percentual de redução do CBS | OPERACIONAL | — |
| ALIQIBSMUN | NUMBER(23,10) | Alíquota do IBS Municipal | OPERACIONAL | — |
| VLIBSMUN | NUMBER(23,10) | Valor do IBS Municipal | OPERACIONAL | — |
| PERREDIBSMUN | NUMBER(23,10) | Percentual de redução do IBS Municipal | OPERACIONAL | — |
| ALIQIBSUF | NUMBER(23,10) | Alíquota do IBS Estadual | OPERACIONAL | — |
| VLIBSUF | NUMBER(23,10) | Valor do IBS Estadual | OPERACIONAL | — |
| PERREDIBSUF | NUMBER(23,10) | Percentual de redução do IBS Estadual | OPERACIONAL | — |
| CST_IS | VARCHAR2(5) | Código da Situação Tributária do IS | OPERACIONAL | — |
| VBASEIS | NUMBER(23,10) | Base de cálculo do IS | OPERACIONAL | — |
| DFEREF_CHAVEACESSO | VARCHAR2(44) | Chave de acesso do DFe Referenciado | OPERACIONAL | — |
| DFEREF_NITEM | NUMBER(3,0) | Sequencial do Item no DFe Referenciado | OPERACIONAL | — |
| PDIFIBSUF | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| VDIFIBSUF | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PREDALIQIBSUF | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| PALIQEFETIBSUF | NUMBER(7,4) | Alíquota Efetiva do IBS de competência das UF que será aplicada a Base de Cálculo | OPERACIONAL | — |
| PDIFIBSMUN | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| VDIFIBSMUN | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PREDALIQIBSMUN | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| PALIQEFETIBSMUN | NUMBER(7,4) | Alíquota Efetiva do IBS de competência do Município que será aplicada a Base de Cálculo | OPERACIONAL | — |
| PDIFCBS | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| VDIFCBS | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PREDALIQCBS | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| PALIQEFETCBS | NUMBER(7,4) | Alíquota Efetiva da CBS que será aplicada a Base de Cálculo | OPERACIONAL | — |
| PALIQEFETREGIBSUF | NUMBER(7,4) | Valor da alíquota do IBS da UF | OPERACIONAL | — |
| VTRIBREGIBSUF | NUMBER(23,10) | Valor do Tributo do IBS da UF | OPERACIONAL | — |
| ALIQEFETREGIBSMUN | NUMBER(7,4) | Valor da alíquota do IBS do Município | OPERACIONAL | — |
| VTRIBREGIBSMUN | NUMBER(23,10) | Valor do Tributo do IBS do Município | OPERACIONAL | — |
| PALIQEFETREGCBS | NUMBER(7,4) | Valor da alíquota da CBS | OPERACIONAL | — |
| VTRIBREGCBS | NUMBER(23,10) | Valor do Tributo da CBS | OPERACIONAL | — |
| PIBSUFCOMPRAGOV | NUMBER(7,4) | Alíquota do IBS de competência do Estado para compra governamental | OPERACIONAL | — |
| VIBSUFCOMPRAGOV | NUMBER(23,10) | Valor do Tributo do IBS da UF calculado  para compra governamental | OPERACIONAL | — |
| PIBSMUNCOMPRAGOV | NUMBER(7,4) | Alíquota do IBS de competência do Município para compra governamental | OPERACIONAL | — |
| VIBSMUNCOMPRAGOV | NUMBER(23,10) | Valor do Tributo do IBS do Município calculado para compra governamental | OPERACIONAL | — |
| PCBGCOMPRAGOV | NUMBER(7,4) | Alíquota da CBS para compra governamental | OPERACIONAL | — |
| VCBSCOMPRAGOV | NUMBER(23,10) | Valor do Tributo da CBS calculado para compra governamental | OPERACIONAL | — |
| CODIGOTRIBUTACAOCBSIBS | NUMBER(10,0) | Código da figura tributária na Rotina 4000 | OPERACIONAL | — |
| CSTIBSCBS | VARCHAR2(3) | CST de IBS e CBS | OPERACIONAL | — |
| VLBASEIBSCBS | NUMBER(23,10) | Base de cálculo para IBS CBS | OPERACIONAL | — |
| IBSUF | NUMBER(7,4) | Alíquota do IBS de competência das UF | OPERACIONAL | — |
| VIBSUF | NUMBER(23,10) | Valor do IBS de competência da UF | OPERACIONAL | — |
| PIBSMUN | NUMBER(7,4) | Alíquota do IBS de competência dos municípios | OPERACIONAL | — |
| VIBSMUN | NUMBER(23,10) | Valor do IBS de competência do Município | OPERACIONAL | — |
| CSTTRIBREG | VARCHAR2(3) | Código de Situação Tributária do IBS e CBS | OPERACIONAL | — |
| CCLASSTRIBREG | VARCHAR2(6) | Código de Classificação Tributária do IBS e CBS | OPERACIONAL | — |
| SOMAVLOUTDESP_PUNITCONT | VARCHAR2(1) | Soma Vl.Outras Despesas ao PUNITCONT | OPERACIONAL | — |
| SOMATOTALNF_CBSIBS | VARCHAR2(1) | CBS e IBS compoem subtotal do item total da NF e contas a pagar | OPERACIONAL | — |
| CONSIDERARIBSCBSBCICMS | VARCHAR2(1) | Considerar IBS/CBS na base do ICMS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
