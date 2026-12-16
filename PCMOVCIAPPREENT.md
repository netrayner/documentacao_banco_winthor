# 📊 Tabela: PCMOVCIAPPREENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENT | NUMBER(10,0) | Numero de transação. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto. | OPERACIONAL | — |
| CODFISCAL | NUMBER(6,0) | CFOP do item. | OPERACIONAL | — |
| VLITEM | NUMBER(18,2) | Valor do item. | OPERACIONAL | — |
| ALIQICMSINT | NUMBER(5,2) | Aliquota Interna. | OPERACIONAL | — |
| ALIQICMSEXT | NUMBER(5,2) | Aliquota externa. | OPERACIONAL | — |
| VLCREDITO | NUMBER(10,2) | Valor de Crédito. | OPERACIONAL | — |
| VLDIFALIQUOTA | NUMBER(10,2) | Valor do Dif. De aliquota | OPERACIONAL | — |
| ALIQICMS1 | NUMBER(12,4) | Alíquota de ICMS Interna. | OPERACIONAL | — |
| ALIQICMS2 | NUMBER(12,4) | Alíquota de ICMS Externa. | OPERACIONAL | — |
| BASEICMS | NUMBER(18,6) | Base do ICMS. | OPERACIONAL | — |
| BASEICST | NUMBER(18,6) | Valor Base de Substituição de Tributação. | OPERACIONAL | — |
| CODCLI | NUMBER(8,0) | Código do Cliente. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código fornecedor. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código Funcionário. | OPERACIONAL | — |
| CODMOTIVOICMSDESONERADO | VARCHAR2(2) | Código do Motivo Desoneração do ICMS | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Códio da operação. | OPERACIONAL | — |
| CODPRODIMOPRI | NUMBER(6,0) | Código de produto do bem imobilizado principal. | OPERACIONAL | — |
| CODSITTRIBIPI | NUMBER(3,0) | Situação Tributária do IPI | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Cód. Sit. Trib. Pis/Cofins. | OPERACIONAL | — |
| CUSTOCONT | NUMBER(18,6) | Custo Contábil. | OPERACIONAL | — |
| CUSTOFIN | NUMBER(18,6) | Custo Financeiro. | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Custo Real. | OPERACIONAL | — |
| CUSTOREALSEMST | NUMBER(18,6) | Custo Real sem ST. | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Custo de Reposição. | OPERACIONAL | — |
| CUSTOREPANT | NUMBER(18,6) | Custo Reposição Anterior. | OPERACIONAL | — |
| DESCCOMPLEMENTAR | VARCHAR2(1500) | Descrição complementar para entrada do bem. | OPERACIONAL | — |
| DESCRFUNCAOBEM | VARCHAR2(255) | Descrição da função do bem na atividade do estabelecimento | OPERACIONAL | — |
| GERADOCONTASPAGAR | VARCHAR2(1) | Gerado contas a pagar para NF. | OPERACIONAL | — |
| GERAICMSLIVROFISCAL | VARCHAR2(1) | Gera ICMS no Livro Fiscal. | OPERACIONAL | — |
| IVA | NUMBER(8,4) | Percentual IVA. | OPERACIONAL | — |
| MODBCICMS | VARCHAR2(1) | Modalidade de Redução da Base de Cálculo do ST | OPERACIONAL | — |
| MOTDESICMS | VARCHAR2(1) | Motivo da Desoneração do ICMS | OPERACIONAL | — |
| MOVBCICMSST | VARCHAR2(1) | Modalidade de Base de Cálculo do ICMS ST | OPERACIONAL | — |
| NCM | VARCHAR2(15) | Nomenclatura Comum do Mercosul | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da Nota Fiscal. | OPERACIONAL | — |
| NUMPATRIMONIO | VARCHAR2(20) | Indica o número do patrimônio. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |
| NUMSEQ | NUMBER(10,0) | Sequência | OPERACIONAL | — |
| NUMSEQPED | NUMBER(10,0) | Sequência do pedido | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Indica o númerro transação de venda. | OPERACIONAL | — |
| PAUTA | NUMBER(8,4) | Valor de Pauta. | OPERACIONAL | — |
| PERCBASERED | NUMBER(8,4) | Percentual de Base de Redução. | OPERACIONAL | — |
| PERCBASEREDST | NUMBER(8,4) | Percentual de Redução do ST | OPERACIONAL | — |
| PERCCREDICMPRESUMIDO | NUMBER(12,4) | Alíquota ICMS presumido | OPERACIONAL | — |
| PERCDESC | NUMBER(12,4) | Percentual de desconto | OPERACIONAL | — |
| PERCDESPDENTRONF | NUMBER(12,4) | Alíquota de outras despesas | OPERACIONAL | — |
| PERCFRETE | NUMBER(12,4) | Percentual do Frete. | OPERACIONAL | — |
| PERCICM | NUMBER(12,4) | Alíquota de ICMS | OPERACIONAL | — |
| PERCICMRED | NUMBER(12,4) | Alíquota de redução ICMS | OPERACIONAL | — |
| PERCICMSSIMPLESNAC | NUMBER(8,4) | Percentual de ICMS Simples Nacional | OPERACIONAL | — |
| PERCIPI | NUMBER(8,4) | Percentual de IPI | OPERACIONAL | — |
| PERCIVA | NUMBER(12,4) | Alíquota de IVA | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Percentual Cofins. | OPERACIONAL | — |
| PERCOUTRASDESP | NUMBER(12,4) | Percentual Outras Despesas. | OPERACIONAL | — |
| PERCREDICMS | NUMBER(12,4) | Alíquota de Créd. ICMS | OPERACIONAL | — |
| PERCSEGURO | NUMBER(12,4) | Alíquota de seguro | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | Percentual de ST | OPERACIONAL | — |
| PERCSUFRAMA | NUMBER(12,4) | Percentual Suframa. | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Percentual Pis. | OPERACIONAL | — |
| PLIQUIDO | NUMBER(18,6) | Preço liquido | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Preço de tabela do produto. | OPERACIONAL | — |
| PUNITCONT | NUMBER(18,6) | Indica o valor unitário. | OPERACIONAL | — |
| QTBAIXADOS | NUMBER(18,6) | Quantidade de itens dos Bens Patrimoniais Baixada | OPERACIONAL | — |
| QTCONT | NUMBER(16,4) | Indica a quantidade. | OPERACIONAL | — |
| QTDTRANSFERIDA | NUMBER(16,4) | Quantidade transferida do bem. | OPERACIONAL | — |
| QTMESESCREDCIAP | NUMBER(4,0) | Qtd. Meses para aproveitamento do crédito CIAP. | OPERACIONAL | — |
| REDBASEALIQEXT | NUMBER(12,4) | Redução da alíquota externa | OPERACIONAL | — |
| REDBASEIVA | NUMBER(12,4) | Redução de IVA | OPERACIONAL | — |
| ROTINALANC | NUMBER(4,0) | Rotina cadastro | OPERACIONAL | — |
| SEQUENCIA | NUMBER(10,0) | Sequencia de individualização | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situação tributária. | OPERACIONAL | — |
| ST | NUMBER(18,6) | Substituição Tributária. | OPERACIONAL | — |
| TAXADEPRECIACAO | NUMBER(10,2) | Indica a taxa de depreciação. | OPERACIONAL | — |
| TIPOBAIXA | VARCHAR2(2) | Indica o tipo da baixa. | OPERACIONAL | — |
| TIPOMERC | VARCHAR2(2) | Tipo de mercadoria do CIAP | OPERACIONAL | — |
| TIPOMOVBEM | VARCHAR2(2) | Tipo de movimentação do bem. | OPERACIONAL | — |
| VLADICIONALBCST | NUMBER(18,6) | Valor adicional na base do ST | OPERACIONAL | — |
| VLBASEIPI | NUMBER(16,6) | Valor base do IPI. | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(22,6) | Valor base Pis/Cofins. | OPERACIONAL | — |
| VLCOFINS | NUMBER(18,6) | Valor Cofins. | OPERACIONAL | — |
| VLCREDCOFINS | NUMBER(18,6) | Valor Cofins | OPERACIONAL | — |
| VLCREDICMS | NUMBER(18,6) | Valor de Créd. ICMS | OPERACIONAL | — |
| VLCREDPIS | NUMBER(18,6) | Valor Pis | OPERACIONAL | — |
| VLCREDPRESUMIDO | NUMBER(18,6) | Valor ICMS presumido | OPERACIONAL | — |
| VLDESCONTO | NUMBER(18,6) | Indica o valor do desconto do item. | OPERACIONAL | — |
| VLDESPDENTRONF | NUMBER(18,6) | Valor de outras despesas | OPERACIONAL | — |
| VLFRETE | NUMBER(18,6) | Valor do Frete. | OPERACIONAL | — |
| VLICMS | NUMBER(18,3) | Valor do ICMS do Produto | OPERACIONAL | — |
| VLIPI | NUMBER(16,6) | Valor do IPI do patrimônio. | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(18,6) | Valor Outras Despesas. | OPERACIONAL | — |
| VLPAUTAICMS | NUMBER(18,6) | Pauta de ICMS | OPERACIONAL | — |
| VLPAUTAIPI | NUMBER(18,6) | Pauta de IPI | OPERACIONAL | — |
| VLPAUTAPISCOFINS | NUMBER(18,6) | Pauta Pis/Cofins | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Valor Pis. | OPERACIONAL | — |
| VLRATUALBEM | NUMBER(22,2) | Indica o valor atual do bem. | OPERACIONAL | — |
| VLRDEPRECIAR | NUMBER(22,2) | Valor a depreciar do bem | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Valor seguro do item da NF. | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Valor de Substituição de Tributação. | OPERACIONAL | — |
| VLSUFRAMA | NUMBER(18,6) | Valor Suframa. | OPERACIONAL | — |
| DATABAIXA | DATE | Indica a data da baixa. | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento | OPERACIONAL | — |
| DTMOV | DATE | Data da movimentação | OPERACIONAL | — |
| VLICMSDESONERACAO | NUMBER(18,6) | Valor do ICMS Desonerado | OPERACIONAL | — |
| APLICPERCIVAPAUTA | VARCHAR2(1) | Aplica IVA sob pauta | OPERACIONAL | — |
| APLICREDBASEIVAPLIQ | VARCHAR2(1) | Aplica redução IVA sob pliquido | OPERACIONAL | — |
| LEASING | VARCHAR2(1) | Determina se o bem foi adiquirido via operação de leasing | OPERACIONAL | — |
| TIPOCALCST | VARCHAR2(1) | Tipo do calculo do ST | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Pis/Cofins retido | OPERACIONAL | — |
| CODENQIPI | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Código CEST | OPERACIONAL | — |
| PERACRESCIMOFUNCEP | NUMBER(12,4) | Percentual do Fundo de Combate a Pobreza ICMS | OPERACIONAL | — |
| VLACRESCIMOFUNCEP | NUMBER(18,6) | Valor do Fundo de Combate a Pobreza ICMS | OPERACIONAL | — |
| VLBASEFCPST | NUMBER(18,6) | Valor de base de calculo do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLBASEFCPICMS | NUMBER(18,6) | Valor da base de calculo do Fundo de Combate a Pobreza | OPERACIONAL | — |
| ALIQICMSFECP | NUMBER(12,4) | Percentual do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| BASEDIFALIQUOTAS | NUMBER(18,6) | Base de calculo diferencial de aliquota | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(12,4) | Percentual do diferencial de aliquota | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Valor do diferencial de aliquota | OPERACIONAL | — |
| DESCRICAONFE | VARCHAR2(120) | Descrição do produto no Danfe | OPERACIONAL | — |
| UNIDADECOMERCIAL | VARCHAR2(6) | Unidade comercial do produto | OPERACIONAL | — |
| NUMSEQENT | NUMBER(5,0) | Sequencial de itens da nota | OPERACIONAL | — |
| XML_QTRIB | NUMBER(18,6) | Quantidade tributada do item no Danfe | OPERACIONAL | — |
| XML_QCOM | NUMBER(18,6) | Quantidade comercial do item no Danfe | OPERACIONAL | — |
| UTRIB | VARCHAR2(12) | Unidade Tributável | OPERACIONAL | — |
| BASECALCFCPST | NUMBER(18,6) | Base. Calc. FCP ST (Valor da base de calculo em relação a ST) | OPERACIONAL | — |
| PERCFCPST | NUMBER(18,6) | %FCP ST (percentual do FCP em relação a ST) | OPERACIONAL | — |
| VLFCPST | NUMBER(18,6) | VL. FCP ST (valor do FCP em relação ao ST) - deverá calcular automático (Base x Alíquota) | OPERACIONAL | — |
| PDIFIBSUF | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| VDIFIBSUF | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PREDALIQIBSUF | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| PALIQEFETIBSUF | NUMBER(7,4) | Alíquota Efetiva do IBS de competência das UF que será aplicada a Base de Cálculo | OPERACIONAL | — |
| CSTIS | VARCHAR2(3) | Código de Situação Tributária do Imposto Seletivo E | OPERACIONAL | — |
| CCLASSTRIBIS | VARCHAR2(6) | Código de Classificação Tributária do Imposto Seletivo | OPERACIONAL | — |
| VLBASEIS | NUMBER(23,10) | Valor da Base de Cálculo do Imposto Seletivo | OPERACIONAL | — |
| ALIQIS | NUMBER(10,4) | Alíquota do Imposto Seletivo | OPERACIONAL | — |
| VLIS | NUMBER(23,10) | Valor do Imposto Seletivo | OPERACIONAL | — |
| ALIQESPECIFICAIS | NUMBER(10,4) | Alíquota específica por unidade de medida apropriada | OPERACIONAL | — |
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
| CCLASSTRIBIBSCBS | VARCHAR2(6) | CClassTrib IBS e CBS | OPERACIONAL | — |
| ALIQCBS | NUMBER(10,4) | Alíquota CBS | OPERACIONAL | — |
| VLCBS | NUMBER(23,10) | Valor da CBS | OPERACIONAL | — |
| CODIGOTRIBUTACAOCBSIBS | NUMBER(10,0) | Código da figura tributária na Rotina 4000 | OPERACIONAL | — |
| CSTIBSCBS | VARCHAR2(3) | CST de IBS e CBS | OPERACIONAL | — |
| VLBASEIBSCBS | NUMBER(23,10) | Base de cálculo para IBS CBS | OPERACIONAL | — |
| IBSUF | NUMBER(7,4) | Alíquota do IBS de competência das UF | OPERACIONAL | — |
| CODIGOTRIBUTACAOIS | NUMBER(10,0) | Código da figura tributária na Rotina 4000 | OPERACIONAL | — |
| VIBSUF | NUMBER(23,10) | Valor do IBS de competência da UF | OPERACIONAL | — |
| PIBSMUN | NUMBER(7,4) | Alíquota do IBS de competência dos municípios | OPERACIONAL | — |
| VIBSMUN | NUMBER(23,10) | Valor do IBS de competência do Município | OPERACIONAL | — |
| CSTTRIBREG | VARCHAR2(3) | Código de Situação Tributária do IBS e CBS | OPERACIONAL | — |
| CCLASSTRIBREG | VARCHAR2(6) | Código de Classificação Tributária do IBS e CBS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
