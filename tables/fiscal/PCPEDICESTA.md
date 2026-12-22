# 📊 Tabela: PCPEDICESTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODAUXILIAR | NUMBER(20,0) | Sem descrição | OPERACIONAL | — |
| CODPRODMP | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QTMP | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PBASERCA | NUMBER(18,6) | Preço base RCA. | OPERACIONAL | — |
| BASEICST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| ST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| STCLIENTEGNRE | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCIPI | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCISS | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| VLISS | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLDESCSUFRAMA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOCONT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLDESCCUSTOCMV | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PERCOM | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERDESCTAB | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| IVA | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| ALIQICMS1 | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| ALIQICMS2 | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PAUTA | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERCBASERED | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| CUSTOFINEST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCBASEREDSTFONTE | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERCBASEREDST | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERDESCCUSTO | NUMBER(8,4) | Percentual de desconto do custo | OPERACIONAL | — |
| CODICMTAB | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| TXVENDA | NUMBER(8,6) | Sem descrição | OPERACIONAL | — |
| PERFRETECMV | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| VLDESCRODAPE | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLACRESCRODAPE | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODECF | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| PVENDAANTERIOR | NUMBER(18,6) | Indica preço de venda anterior. | OPERACIONAL | — |
| PERDESCPOLITICA | NUMBER(8,2) | Indica percentual de desconto política. | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Valor da diferença de aliquotas. | OPERACIONAL | — |
| BASEDIFALIQUOTAS | NUMBER(18,6) | Base da diferença entre alíquotas. | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(8,4) | Percentual de diferença de tributação. | OPERACIONAL | — |
| VLFRETE_RATEIO | NUMBER(18,6) | Indica o valor do frete no raterio. | OPERACIONAL | — |
| VLOUTRAS_RATEIO | NUMBER(18,6) | Indica o valor de outras despesas no rateio. | OPERACIONAL | — |
| BASEICST_ANT_RATEIO | NUMBER(18,6) | Indica o valor da base de ST antes do rateio de frete e outras despesas. | OPERACIONAL | — |
| ST_ANT_RATEIO | NUMBER(18,6) | Indica o valor do ST antes do rateio de frete e outras despesas. | OPERACIONAL | — |
| ST_DIF_RATEIO | NUMBER(18,6) | Indica o valor da diferença de ST antes do rateio de frete e outras despesas. | OPERACIONAL | — |
| QTUNITEMB | NUMBER(18,6) | Indica a quantidade uitaria da embalagem. | OPERACIONAL | — |
| PERCOM2 | NUMBER(8,4) | Indica a comissão do primeiro profissional. | OPERACIONAL | — |
| PERCOM3 | NUMBER(8,4) | Indica a comissão do segundo profissional. | OPERACIONAL | — |
| PERCOM4 | NUMBER(8,4) | Indica a comissão do terceiro profissional. | OPERACIONAL | — |
| VLITEMTRIBUTOS | NUMBER(18,6) | Valor dos impostos do item. | OPERACIONAL | — |
| PERCTRIBUTOS | NUMBER(4,2) | Percentual a ser calculado sobre o item. | OPERACIONAL | — |
| CODPRODTINTA | VARCHAR2(40) | Código do produto tinta | OPERACIONAL | — |
| PERCREDALIQIPI | NUMBER(18,6) | % de Redução da Alíquota de IPI | OPERACIONAL | — |
| PERCPROVPART | NUMBER(5,2) | Percentual provisório de partilha de ICMS | OPERACIONAL | — |
| VLICMSDIFALIQPART | NUMBER(22,6) | Valor de ICMS do diferencial de aliquota da partilha de ICMS | OPERACIONAL | — |
| VLBASEPARTDEST | NUMBER(18,6) | Valor da base de calculo na Uf de destino no item cesta | OPERACIONAL | — |
| ALIQFCP | NUMBER(5,2) | Aliquota de FCP (fundo de combate a pobreza) no item cesta | OPERACIONAL | — |
| ALIQINTERNADEST | NUMBER(5,2) | Aliquota de ICMS interna na UF de destino no item cesta | OPERACIONAL | — |
| VLFCPPART | NUMBER(18,6) | Valor do FUNCEP no item cesta | OPERACIONAL | — |
| VLICMSPARTDEST | NUMBER(18,6) | Valor do ICMS Interestadual para a UF Destino no item cesta | OPERACIONAL | — |
| VLICMSPART | NUMBER(18,6) | Valor de ICMS de partilha (valor que deverá ser utilizado para acrescer o valor do produto) no item cesta | OPERACIONAL | — |
| PERCBASEREDPART | NUMBER(5,2) | Redução aplicada na base de Partilha no produto cesta | OPERACIONAL | — |
| VLICMSPARTREM | NUMBER(18,6) | Valor do ICMS de partilha para UF remetente | OPERACIONAL | — |
| ALIQINTERORIGPART | NUMBER(18,6) | Aliquota de  ICMS da UF de origem | OPERACIONAL | — |
| VLIPIPTABELA | NUMBER(18,6) | Valor de IPI relativo ao preço de tabela | OPERACIONAL | — |
| VLIPIPBASERCA | NUMBER(18,6) | Valor de IPI relativo ao preço base RCA | OPERACIONAL | — |
| STPTABELA | NUMBER(18,6) | Valor de ST relativo ao preço de tabela | OPERACIONAL | — |
| STPBASERCA | NUMBER(18,6) | Valor de ST relativo ao preço base RCA | OPERACIONAL | — |
| VLICMSPARTPTABELA | NUMBER(18,6) | Valor ICMS Partilha relativo ao preço de tabela | OPERACIONAL | — |
| VLICMSPARTPBASERCA | NUMBER(18,6) | Valor ICMS Partilha relativo ao preço base RCA | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Define o CFOP do item no orçamento (Cesta) | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Define o CST do item no orçamento (Cesta) | OPERACIONAL | — |
| VERSAOSERVICOPARTILHA | VARCHAR2(10) | Versão do servido de ICMS Partilha | OPERACIONAL | — |
| CODBENEFICIOFISCAL | VARCHAR2(10) | Codigo beneficio fiscal fonecido para o item | OPERACIONAL | — |
| FABRICANTE | VARCHAR2(60) | Nome do fabricante da mercadoria | OPERACIONAL | — |
| CNPJFABRICANTE | VARCHAR2(18) | CNPJ do fabricante da mercadoria. | OPERACIONAL | — |
| INDESCALARELEVANTE | VARCHAR2(1) | Defini se a mercadoria é de escala relevante. | OPERACIONAL | — |
| CODAGREGACAO | VARCHAR2(20) | Código de agregação do fabrincante da mercadoria. | OPERACIONAL | — |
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
| BASEFECP | NUMBER | Base FECP | OPERACIONAL | — |
| ALIQFECP | NUMBER | Alíquota de ICMS Fecp. | OPERACIONAL | — |
| UTILIZOUMOTORCALCULO | VARCHAR2(1) | Indica se o produto utilizou o motor de cálculo para calcular os impostos | OPERACIONAL | — |
| BASEIPIECF | NUMBER(18,6) | Valor base ipi | OPERACIONAL | — |
| PERCIPIECF | NUMBER(18,6) | Percentual ipi | OPERACIONAL | — |
| VLIPIECF | NUMBER(18,6) | Valor ipi | OPERACIONAL | — |
| NUMSEQITEM | NUMBER(6,0) | Numero sequencia de inclusão do item | OPERACIONAL | — |
| DATA | DATE | Data do pedido de venda | OPERACIONAL | — |
| VLICMSDESONERACAO | NUMBER(18,6) | VALOR ICMS DESONERACAO | OPERACIONAL | — |
| CODMOTIVODESONERACAO | NUMBER(3,0) | COD MOTIVO DESONERACAO | OPERACIONAL | — |
| VLICMSBCR | NUMBER(10,2) | Valor ICMS Retido | OPERACIONAL | — |
| BASEICMSBCR | NUMBER(18,2) | Base ICMS Retido | OPERACIONAL | — |
| QBCMONORET | NUMBER(21,10) | Informar a base de cálculo do ICMS retida anteriormente em quantidade (tributada) conforme unidade de medida estabelecida na legislação. | OPERACIONAL | — |
| ADREMICMSRET | NUMBER(7,4) | Alíquota ad rem do imposto retido anteriormente estabelecida em legislação para o produto. | OPERACIONAL | — |
| VICMSMONORET | NUMBER(23,10) | Valor do ICMS retido anteriormente obtido pela multiplicação da alíquota ad rem pela quantidade do produto conforme unidade de medida estabelecida em legislação. | OPERACIONAL | — |
| CODBENEFICIOFISCALCOMPLE | VARCHAR2(100) | Código benefício fiscal complementar | OPERACIONAL | — |
| INDDEDUZDESONERACAO | VARCHAR2(1) | Identifica se houve ou não desoneração ( 0 -sem desoneração / 1 - com desoneração). | OPERACIONAL | — |
| DTINICIALSEP | DATE | Inicio da separação | OPERACIONAL | — |
| DTFINALSEP | DATE | Fim da separação | OPERACIONAL | — |
| CODFUNCSEP | NUMBER(8,0) | Funcionário responsável pela separação | OPERACIONAL | — |
| QTSEPARADA | NUMBER(20,6) | Quantidade separada | OPERACIONAL | — |
| DATACONF | DATE | Início da conferência | OPERACIONAL | — |
| DATACONFFIM | DATE | Fim da conferência | OPERACIONAL | — |
| CODFUNCCONF | NUMBER(8,0) | Funcionário responsável pela conferência | OPERACIONAL | — |
| QTCONFERIDA | NUMBER(20,6) | Quantidade conferida | OPERACIONAL | — |
| ALIQCBS | NUMBER(18,6) | Alíquota CBS | OPERACIONAL | — |
| ALIQIBS | NUMBER(18,6) | Aliquota para calculo do valor IBS | OPERACIONAL | — |
| ALIQIS | NUMBER(18,6) | Alíquota do Imposto Seletivo | OPERACIONAL | — |
| BASECBS | NUMBER(18,6) | Valor base para calculo do valor CBS | OPERACIONAL | — |
| BASEIBS | NUMBER(18,6) | Valor base para calculo do valor IBS | OPERACIONAL | — |
| BASEIS | NUMBER(18,6) | Valor base para calculo do valor IS | OPERACIONAL | — |
| VLCBS | NUMBER(23,10) | Valor da CBS | OPERACIONAL | — |
| VLIBS | NUMBER(18,6) | Valor do imposto IBS | OPERACIONAL | — |
| VLIS | NUMBER(18,6) | Valor do Imposto Seletivo | OPERACIONAL | — |
| CODCBS | NUMBER(10,0) | Código da tributação do imposto CBS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| CODIBS | NUMBER(10,0) | Código da tributação do imposto IBS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| CODIS | NUMBER(10,0) | Código da tributação do imposto IS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| PRECOUTILIZADONFE | VARCHAR2(2) | Preço a ser utilizado na nfe | OPERACIONAL | — |
| VLBASEIS | NUMBER(23,10) | Valor da Base de Cálculo do Imposto Seletivo | OPERACIONAL | — |
| CODIGOTRIBUTACAOIS | NUMBER(10,0) | Código da tributação IS cadastrada na rotina 4000 PCTRIBUTACAO. | OPERACIONAL | — |
| CSTIS | VARCHAR2(3) | Código de Situação Tributária do Imposto Seletivo E | OPERACIONAL | — |
| CCLASSTRIBIS | VARCHAR2(6) | Código de Classificação Tributária do Imposto Seletivo | OPERACIONAL | — |
| ALIQESPECIFICAIS | NUMBER(7,4) | Alíquota específica por unidade de medida apropriada | OPERACIONAL | — |
| CSTIBSCBS | VARCHAR2(3) | CST de IBS e CBS | OPERACIONAL | — |
| CODIGOTRIBUTACAOCBSIBS | NUMBER(10,0) | Código da figura tributária na Rotina 4000 | OPERACIONAL | — |
| CCLASSTRIBIBSCBS | VARCHAR2(6) | CClassTrib IBS e CBS | OPERACIONAL | — |
| VLBASEIBSCBS | NUMBER(23,10) | Base de cálculo para IBS CBS | OPERACIONAL | — |
| IBSUF | NUMBER(7,4) | Alíquota do IBS de competência das UF | OPERACIONAL | — |
| PDIFIBSUF | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| VDIFIBSUF | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PREDALIQIBSUF | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| PALIQEFETIBSUF | NUMBER(7,4) | Alíquota Efetiva do IBS de competência das UF que será aplicada a Base de Cálculo | OPERACIONAL | — |
| VIBSUF | NUMBER(23,10) | Valor do IBS de competência da UF | OPERACIONAL | — |
| PIBSMUN | NUMBER(7,4) | Alíquota do IBS de competência dos municípios | OPERACIONAL | — |
| PDIFIBSMUN | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| VDIFIBSMUN | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PREDALIQIBSMUN | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| PALIQEFETIBSMUN | NUMBER(7,4) | Alíquota Efetiva do IBS de competência do Município que será aplicada a Base de Cálculo | OPERACIONAL | — |
| VIBSMUN | NUMBER(23,10) | Valor do IBS de competência do Município | OPERACIONAL | — |
| PDIFCBS | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| VDIFCBS | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PREDALIQCBS | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| PALIQEFETCBS | NUMBER(7,4) | Alíquota Efetiva da CBS que será aplicada a Base de Cálculo | OPERACIONAL | — |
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
| NUMLOTE | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| CODMOTIVOICMSDESONERADO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CPFRESPTECNICOAGRIGOLA | VARCHAR2(11) | CPF Responsável Técnico Agrícola | OPERACIONAL | — |
| NUMRECEITUARIOAGRICOLA | VARCHAR2(30) | Número Receituário Agrícola | OPERACIONAL | — |
| CPFRESPTECNICOAGRICOLA | VARCHAR2(11) | CPF Responsável Técnico Agrícola | OPERACIONAL | — |
| RETORNO_SERVICO_CBS | CLOB | Retonor CBS | OPERACIONAL | — |
| RETORNO_SERVICO_IBS | CLOB | Retorno IBS | OPERACIONAL | — |
| RETORNO_SERVICO_IS | CLOB | Retorno IS | OPERACIONAL | — |
| VLBASEIPI | NUMBER(18,6) | Valor base de IPI | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
