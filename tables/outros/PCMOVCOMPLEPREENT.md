# 📊 Tabela: PCMOVCOMPLEPREENT

> **Descrição (Oracle):** Tabela de complemento da movimentação de registros - Pré-entrada

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSITEM | NUMBER(18,0) | Número do item relacionado a tabela PCMOV | CHAVE PRIMÁRIA (PK) | [PCMOVPREENT](PCMOVPREENT.md) |
| DTREGISTRO | DATE | Data de criação do registro | OPERACIONAL | — |
| PERPISCALCDI | NUMBER(8,4) | Percentual de PIS calculo da D.I. | OPERACIONAL | — |
| PERCOFINSCALCDI | NUMBER(8,4) | Percentual de COFINS calculo da D.I. | OPERACIONAL | — |
| CUSTONFSEMSTGUIAULTENT | NUMBER(18,6) | Custo da NF sem ST Guia atual. | OPERACIONAL | — |
| VLSTULTENTANT | NUMBER(18,6) | Valor do ST anterior. | OPERACIONAL | — |
| VLSTGUIAULTENTANT | NUMBER(18,6) | Valor do ST GUIA anterior. | OPERACIONAL | — |
| CUSTONFSEMSTGUIAULTENTANT | NUMBER(18,6) | Custo da NF sem ST Guia anterior. | OPERACIONAL | — |
| IVAULTENTANT | NUMBER(12,4) | Valor do IVA anterior. | OPERACIONAL | — |
| ALIQICMS1ULTENTANT | NUMBER(12,4) | Alíquota ICMS interna anterior. | OPERACIONAL | — |
| ALIQICMS2ULTENTANT | NUMBER(12,4) | Alíquota ICMS externa anterior. | OPERACIONAL | — |
| REDBASEIVAULTENTANT | NUMBER(18,6) | Redução da base cálculo ST anterior. | OPERACIONAL | — |
| PERCICMSFRETEFOBSTULTENTANT | NUMBER(12,4) | Percentual ICMS frete FOB ST anterior. | OPERACIONAL | — |
| VLFRETECONHECULTENTANT | NUMBER(18,6) | Valor frete FOB anterior. | OPERACIONAL | — |
| PERCALIQEXTGUIAULTENTANT | NUMBER(12,4) | Percentual alíquota externa GUIA anterior. | OPERACIONAL | — |
| VLPAUTAIPI | NUMBER(18,6) | Informar valor da pauta do IPI na tabela PCMOVCOMPLE. | OPERACIONAL | — |
| STBCRANT | NUMBER(18,6) | ST Bcr anterior. | OPERACIONAL | — |
| BASEBCRANT | NUMBER(18,6) | Base ST BCR anterior. | OPERACIONAL | — |
| VLPEDAGIO | NUMBER(18,6) | Valor total do pedágio | OPERACIONAL | — |
| PERCPEDAGIO | NUMBER(12,4) | Percentual do pedágio sobre o item. | OPERACIONAL | — |
| APLICREDBASEIVAPLIQ | VARCHAR2(1) | Aplicar redução base IVA preço liquido | OPERACIONAL | — |
| APLICREDBASEIVAPLIQBCR | VARCHAR2(1) | Aplicar redução base IVA preço liquido BCR | OPERACIONAL | — |
| PERCMVAORIG | NUMBER(12,4) | Percentual de MVA Original para cálculo do MVA ajustado | OPERACIONAL | — |
| VLPAUTAPISCOFINS | NUMBER(18,6) | Valor pauta PIS/COFINS | OPERACIONAL | — |
| USAPISCOFINSLIT | VARCHAR2(1) | Usa PIS/COFINS por litragem | OPERACIONAL | — |
| PERCALTERCUSTOENT | NUMBER(6,2) | Percentual de acréscimo no custo do produto por não reembolso da avaria. | OPERACIONAL | — |
| USAPMCBASEST | VARCHAR2(1) | Usa PMC base ST | OPERACIONAL | — |
| PERCREDPMC | NUMBER(12,4) | Perc.redução PMC | OPERACIONAL | — |
| PRECOMAXCONSUM | NUMBER(18,6) | Preço máximo consumidor | OPERACIONAL | — |
| VLICMSANTECIPADO | NUMBER(18,6) | Valor do ICMS Antecipado | OPERACIONAL | — |
| QTLITRAGEM | NUMBER(18,6) | Grava a litragem do produto | OPERACIONAL | — |
| CUSTOULTENTCONT | NUMBER(22,6) | Custo da última entrada contábil - entrada | OPERACIONAL | — |
| CUSTOULTENTCONTANT | NUMBER(22,6) | Custo da última entrada contábil - anterior | OPERACIONAL | — |
| BASEICMSANTECIPADO | NUMBER(18,6) | Base do ICMS Antecipado | OPERACIONAL | — |
| BASECREDPRESUMIDO | NUMBER(18,6) | Base do Crédito Presumido | OPERACIONAL | — |
| PERCCARGATRIBMEDIA | NUMBER(18,6) | Percentual de carga tributária média, utilizado no SEFAZ MT para calculo da substituição tributária | OPERACIONAL | — |
| IPIPORVALOR | VARCHAR2(1) | Define se o produto utiliza IPI com valor fixo | OPERACIONAL | — |
| VLICMS | NUMBER(18,6) | Valor ICMS | OPERACIONAL | — |
| CODSITTRIBIPI | NUMBER(3,0) | Situação Tributária do IPI | OPERACIONAL | — |
| PERCCAPATAZIA | NUMBER(18,6) | Percentual da capatazia rateado entre os itens de importação. | OPERACIONAL | — |
| VLCAPATAZIA | NUMBER(18,6) | Valor da capatazia rateado entre os itens de importação. | OPERACIONAL | — |
| PERCFRETENFCUSTO | NUMBER(18,6) | Percentual de frete NF custo | OPERACIONAL | — |
| VLFRETENFCUSTO | NUMBER(18,6) | Percentual de frete NF custo | OPERACIONAL | — |
| PERCSEGUROCUSTO | NUMBER(18,6) | Percentual de seguro NF custo | OPERACIONAL | — |
| VLSEGUROCUSTO | NUMBER(18,6) | Valor do seguro NF custo | OPERACIONAL | — |
| PERCCAPATAZIACUSTO | NUMBER(18,6) | Percentual de capatazia NF custo | OPERACIONAL | — |
| VLCAPATAZIACUSTO | NUMBER(18,6) | Valor da capatazia NF custo | OPERACIONAL | — |
| PERCDESPDENTRONFCUSTO | NUMBER(18,6) | Percentual de acréscimo NF custo | OPERACIONAL | — |
| VLDESPDENTRONFCUSTO | NUMBER(18,6) | Valor do acréscimo NF custo | OPERACIONAL | — |
| VLOUTROSCUSTOS | NUMBER(18,6) | Valor de outros custos do item de importação. | OPERACIONAL | — |
| PERCOUTRASDESPIMP | NUMBER(18,6) | Percentual de outras despesas importação | OPERACIONAL | — |
| PERCADUANEIRA | NUMBER(18,6) | Percentual de despesas aduaneira | OPERACIONAL | — |
| PERCSISCOMEX | NUMBER(18,6) | Percentual de taxas com siscomex | OPERACIONAL | — |
| DEDUZIRICMSIMPORTACAO | VARCHAR2(1) | Somar ICMS ao custo unitário na primeira NF importação "N". | OPERACIONAL | — |
| UTILIZACREDREDPISCOFINS | VARCHAR2(1) | Alíquota crédito reduzido PIS/COFINS | OPERACIONAL | — |
| TIPOCALCST | VARCHAR2(1) | Tipo do calculo do ST | OPERACIONAL | — |
| CALCTRIBMANUAL | VARCHAR2(1) | Parâmetro para informar se calculo da tributação vai ser manual ou automática | OPERACIONAL | — |
| NUMDRAWBACK | VARCHAR2(20) | Número do Ato Concessório do regime | OPERACIONAL | — |
| PERCSISCOMEXCUSTO | NUMBER(18,6) | Percentual Siscomex Custo | OPERACIONAL | — |
| VLSISCOMEXCUSTO | NUMBER(18,6) | Valor Siscomex Custo | OPERACIONAL | — |
| PERCADUANEIRACUSTO | NUMBER(18,6) | Percentual Despesa Aduaneira Custo | OPERACIONAL | — |
| VLADUANEIRACUSTO | NUMBER(18,6) | Valor Despesa Aduaneira Custo | OPERACIONAL | — |
| PERCOUTRASDESPIMPCUSTO | NUMBER(18,6) | Percentual Outras Despesas Importação Custo | OPERACIONAL | — |
| VLOUTRASDESPIMPCUSTO | NUMBER(18,6) | Valor Outras Despesas Importação Custo | OPERACIONAL | — |
| PERCOUTROSCUSTOSCUSTO | NUMBER(18,6) | Percentual Outros Custos Importação Custo | OPERACIONAL | — |
| VLOUTROSCUSTOSCUSTO | NUMBER(18,6) | Valor Outros Custos Importação Custo | OPERACIONAL | — |
| PTABELACUSTO | NUMBER(18,6) | Preço de Compra Custo | OPERACIONAL | — |
| VLDESCONTOCUSTO | NUMBER(18,6) | Valor das Deduções Custo | OPERACIONAL | — |
| CODFILIALDEST | VARCHAR2(2) | Código da filial/depósito de destino para armazenagem | OPERACIONAL | — |
| PERCIPIOUTRAS | NUMBER(12,4) | Percentual de IPI | OPERACIONAL | — |
| VLIPIOUTRAS | NUMBER(18,6) | Valor do IPI | OPERACIONAL | — |
| BASEIPIOUTRAS | NUMBER(18,6) | Base do IPI | OPERACIONAL | — |
| PERCSTOUTRAS | NUMBER(12,4) | Percentual de ST | OPERACIONAL | — |
| VLSTOUTRAS | NUMBER(18,6) | Valor do ST | OPERACIONAL | — |
| BASESTOUTRAS | NUMBER(18,6) | Base do ST | OPERACIONAL | — |
| CALCCREDIPICONT | VARCHAR2(1) | Calcula crédito IPI custo contabil na importação | OPERACIONAL | — |
| APROVEITACREDICMSCONT | VARCHAR2(1) | Aproveita crédito ICMS custo contabil na importação | OPERACIONAL | — |
| APROVEITACREDPISCOFINSCONT | VARCHAR2(1) | Aproveita crédito PIS/COFINS custo contabil na importação | OPERACIONAL | — |
| VLBASEPISCOFINSBKP | NUMBER(18,6) | Backup da base de PIS/COFINS | OPERACIONAL | — |
| PERPISBKP | NUMBER(12,4) | Backup da alíquota de PIS | OPERACIONAL | — |
| VLCREDPISBKP | NUMBER(18,6) | Backup do valor do PIS | OPERACIONAL | — |
| PERCOFINSBKP | NUMBER(12,4) | Backup da alíquota de COFINS | OPERACIONAL | — |
| VLCREDCOFINSBKP | NUMBER(18,6) | Backup do valor do COFINS | OPERACIONAL | — |
| GERABASEPISCOFINSSEMALIQ | VARCHAR2(1) | Defina se deve gerar base de PIS/CONFINS mesmo quando não for informado aliquotas de PIS/CONFINS | OPERACIONAL | — |
| PERCICMSBASEICMSANTECIPADO | NUMBER(12,4) | Aliq. Para base do ICMS antecipado | OPERACIONAL | — |
| CODSITTRIBST | VARCHAR2(2) | GRAVAR O CÓDIGO DA SITUAÇÃO TRIBUTÁRIA ST | OPERACIONAL | — |
| VLBASEIPISUSPENSO | NUMBER(18,6) | Base do IPI suspenso | OPERACIONAL | — |
| VLIPISUSPENSO | NUMBER(18,6) | Valor do IPI suspenso | OPERACIONAL | — |
| PERCIPISUSPENSO | NUMBER(12,4) | Percentual do IPI suspenso | OPERACIONAL | — |
| CONSIISUSPENSOBASEICMS | VARCHAR2(1) | Considera II Suspenso base ICMS. | OPERACIONAL | — |
| CONSIPISUSPENSOBASEICMS | VARCHAR2(1) | Considera IPI Suspenso base ICMS. | OPERACIONAL | — |
| VLIISUSPENSO | NUMBER(18,6) | Valor do II Suspenso. | OPERACIONAL | — |
| VLALTERCUSTOENT | NUMBER(18,6) | Acréscmo no Custo da Última Entrada. | OPERACIONAL | — |
| CONSIDERASTNFCUSTO | VARCHAR2(1) | Considera ST NF  no Custo. | OPERACIONAL | — |
| CONSIDERASTGUIACUSTO | VARCHAR2(1) | Considera ST Guia no Custo. | OPERACIONAL | — |
| CONSIDERASTNFCUSTOCONT | VARCHAR2(1) | Considera ST NF no Custo Contábil. | OPERACIONAL | — |
| CONSIDERASTGUIACUSTOCONT | VARCHAR2(1) | Considera ST Guia no Custo Contábil. | OPERACIONAL | — |
| UTILIZABASEPISCOFINSSUSP | VARCHAR2(1) | Utiliza Base PIS/COFINS Suspenso. | OPERACIONAL | — |
| NUMFCI | VARCHAR2(36) | Ficha de Conteúdo de Importação. | OPERACIONAL | — |
| VLPARCELAIMPFCI | NUMBER(18,6) | Valor da Parcela Importada. | OPERACIONAL | — |
| PERCCONTEUDOIMPFCI | NUMBER(5,2) | Conteúdo de Importação. | OPERACIONAL | — |
| VLIMPORTACAOFCI | NUMBER(18,6) | Valor de Importação. | OPERACIONAL | — |
| CONTROLARFCI | VARCHAR2(1) | Controla Ficha de Conteúdo de Importação. | OPERACIONAL | — |
| CUSTOFINSEMST | NUMBER(18,6) | Valor do Custo médio Financeiro sem ST NF e GUIA. | OPERACIONAL | — |
| CUSTOFINSEMSTANT | NUMBER(18,6) | Valor do Custo médio Financeiro sem ST NF e GUIA Anterior. | OPERACIONAL | — |
| CUSTOULTENTFINSEMST | NUMBER(18,6) | Custo Ult.Entrada Financeira sem ST. | OPERACIONAL | — |
| CUSTOULTENTSEMST | NUMBER(18,6) | Custo Ult.Entrada sem ST. | OPERACIONAL | — |
| CUSTOULTENTFINSEMSTANT | NUMBER(18,6) | Custo Ult.Entrada Financeira sem ST Anterior | OPERACIONAL | — |
| CUSTOULTENTSEMSTANT | NUMBER(18,6) | Custo Ult.Entrada sem ST Anterior | OPERACIONAL | — |
| VLBASEPISCOFINSFRETEFOB | NUMBER(18,6) | Valor base PIS/COFINS Frete FOB | OPERACIONAL | — |
| PERPISFRETEFOB | NUMBER(18,6) | Percentual PIS Frete FOB | OPERACIONAL | — |
| VLCREDPISFRETEFOB | NUMBER(18,6) | Valor PIS Frete FOB | OPERACIONAL | — |
| PERCOFINSFRETEFOB | NUMBER(18,6) | Percentual COFINS Frete FOB | OPERACIONAL | — |
| VLCREDCOFINSFRETEFOB | NUMBER(18,6) | Valor COFINS Frete FOB | OPERACIONAL | — |
| CODSITTRIBPISCOFINSFRETEFOB | NUMBER(3,0) | Código Situação Tributária PIS/COFINS Frete FOB | OPERACIONAL | — |
| VLBASEICMSFRETEFOB | NUMBER(18,6) | Valor base ICMS Frete FOB | OPERACIONAL | — |
| PERCICMSFRETEFOB | NUMBER(18,6) | Percentual ICMS Frete FOB | OPERACIONAL | — |
| PERCICMSCUSTOFRETEFOB | NUMBER(18,6) | Percentual ICMS p/ calculo do custo Frete FOB | OPERACIONAL | — |
| VLICMSFRETEFOB | NUMBER(18,6) | Valor do ICMS Frete FOB | OPERACIONAL | — |
| VLICMSCUSTOFRETEFOB | NUMBER(18,6) | Valor do ICMS p/ calculo do custo Frete FOB | OPERACIONAL | — |
| CODSITTRIBICMSFRETEFOB | VARCHAR2(3) | Código Situação Tributária ICMS Frete FOB | OPERACIONAL | — |
| PERCAFRMM | NUMBER(18,6) | Percentual de Adicional de Frete para a Renovação da Marinha Mercante | OPERACIONAL | — |
| VLAFRMM | NUMBER(18,6) | Valor do Adicional de Frete para a Renovação da Marinha Mercante | OPERACIONAL | — |
| PERCAFRMMCUSTO | NUMBER(18,6) | Percentual de Adicional de Frete para a Renovação da Marinha Mercante | OPERACIONAL | — |
| VLAFRMMCUSTO | NUMBER(18,6) | Valor do Adicional de Frete para a Renovação da Marinha Mercante | OPERACIONAL | — |
| VLPISCALCDI | NUMBER(18,6) | Valor do PIS suspenso | OPERACIONAL | — |
| VLCOFINSCALCDI | NUMBER(18,6) | Valor do COFINS suspenso | OPERACIONAL | — |
| PERCBONIFIC | NUMBER(18,6) | % Bonificação Dinheiro | OPERACIONAL | — |
| VLADICIONALBCICMSANTECIP | NUMBER(18,6) | Valor adicional base Icms Antecipado | OPERACIONAL | — |
| APLICPERCIVAPAUTAICMSANTECIP | VARCHAR2(1) | Aplica IVA sobre valor de pauta ICMS antecipado | OPERACIONAL | — |
| PERCICMSFRETEFOBICMSANTECIP | NUMBER(12,4) | % ICMS Frete FOB p/ calc.Icms Antecipado | OPERACIONAL | — |
| PERCMVAORIGICMSANTECIP | NUMBER(12,4) | % IVA Original ICMS Antecipado | OPERACIONAL | — |
| PERCCARGATRIBMEDIAICMSANTECIP | NUMBER(18,6) | % Carga Média tributária Icms Antecipado | OPERACIONAL | — |
| REDBASEIVAICMSANTECIP | NUMBER(18,6) | % Redução IVA Icms Antecipado | OPERACIONAL | — |
| REDBASEALIQEXTICMSANTECIP | NUMBER(18,6) | % Redução Aliquota externa ICMS Antecipado. | OPERACIONAL | — |
| ORIGMERCTRIB | VARCHAR2(1) | Código de origem da mercadoria na situação tributária | OPERACIONAL | — |
| PERCANTIDUMPING | NUMBER(18,6) | Percentual Antidumping DI | OPERACIONAL | — |
| VLANTIDUMPING | NUMBER(18,6) | Valor Antidumping DI | OPERACIONAL | — |
| PERCANTIDUMPINGCUSTO | NUMBER(18,6) | Percentual Antidumping Custo | OPERACIONAL | — |
| VLANTIDUMPINGCUSTO | NUMBER(18,6) | Valor Antidumping Custo | OPERACIONAL | — |
| VLICMSDESONERACAO | NUMBER(18,6) | Valor do ICMS Desonerado | OPERACIONAL | — |
| CODMOTIVODESONERADO | VARCHAR2(2) | Código do Motivo da Desoneração do ICMS | OPERACIONAL | — |
| NUMTRANSNUMEROSERIE | NUMBER(10,0) | Transação de número de série | OPERACIONAL | — |
| VLICMSCHEIO | NUMBER(18,6) | Valor do icms sem diferimento | OPERACIONAL | — |
| FATORENT | NUMBER(27,15) | Fator usado na entrada de mercadoria | OPERACIONAL | — |
| MULTIMPLOUNIDADEMASTER | VARCHAR2(1) | Representa se a quantidade digitada é ou não multiplo da unidade master | OPERACIONAL | — |
| PESOLIQDI | NUMBER(12,6) | Peso Líquido calculo rateiro Importação | OPERACIONAL | — |
| PERCICMSREDFRETEFOB | NUMBER(18,6) | Percentual de Redução de ICMS Frete FOB | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Sem descrição | OPERACIONAL | — |
| CODENQIPI | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| CFOPORIG | NUMBER(8,0) | Cód. Fiscal original da nota | OPERACIONAL | — |
| MODBCST | NUMBER(1,0) | Modalidade da base st nota fiscal | OPERACIONAL | — |
| MODBCSTGUIA | NUMBER(1,0) | Modalidade da base st guia | OPERACIONAL | — |
| VLIPIDEVFORNEC | NUMBER(18,6) | Valor de IPI devolução fornecedor | OPERACIONAL | — |
| PERCIPIDEVFORNEC | NUMBER(12,4) | Percentual de IPI devolução fornecedor | OPERACIONAL | — |
| VLBASEIPIDEVFORNEC | NUMBER(18,6) | Valor base IPI Devolução Fornecedor | OPERACIONAL | — |
| BASEIMPORTACAO | NUMBER(18,6) | Base do imposto de importação | OPERACIONAL | — |
| PERACRESCIMOFUNCEP | NUMBER(18,6) | Percentual de FUNCEP | OPERACIONAL | — |
| VLACRESCIMOFUNCEP | NUMBER(18,6) | Valor de FUNCEP | OPERACIONAL | — |
| ALIQICMSFECP | NUMBER(18,6) | Percentual de FECP | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor de FECP | OPERACIONAL | — |
| NUMSEQENT | NUMBER(5,0) | Sequência de digitação do item no XML ou entrada. | OPERACIONAL | — |
| BASEICMSIMPORIG | NUMBER(18,6) | Base ICMS Original da Importação | OPERACIONAL | — |
| PERCICMSIMPORIG | NUMBER(12,4) | Percentual original da Importação | OPERACIONAL | — |
| VLICMSMPORIG | NUMBER(18,6) | Valor original da Importação | OPERACIONAL | — |
| VLIMPPRODUTORURAL | NUMBER(18,6) | Valor imposto Produtor Rural | OPERACIONAL | — |
| PERCOUTROSCUSTOSCONT | NUMBER(12,4) | Percentual de outros custos contabil | OPERACIONAL | — |
| VLOUTROSCUSTOSCONT | NUMBER(18,6) | Valor de outros custos contabil | OPERACIONAL | — |
| PERCOUTROSCUSTOSCUSTOCONT | NUMBER(12,4) | Percentual de outros custos custo contabil | OPERACIONAL | — |
| VLOUTROSCUSTOSCUSTOCONT | NUMBER(18,6) | Valor de outros custos custo contabil | OPERACIONAL | — |
| VLBASEPISCOFINSNFSERVICO | NUMBER(18,6) | Base PIS/COFINS NF Serviço | OPERACIONAL | — |
| PERPISNFSERVICO | NUMBER(12,4) | Alíquota de PIS NF Serviço | OPERACIONAL | — |
| VLCREDPISNFSERVICO | NUMBER(18,6) | Valor crédito PIS NF Serviço | OPERACIONAL | — |
| PERCOFINSNFSERVICO | NUMBER(12,4) | Alíquota de COFINS NF Serviço | OPERACIONAL | — |
| VLCREDCOFINSNFSERVICO | NUMBER(18,6) | Valor crédito COFINS NF Serviço | OPERACIONAL | — |
| CODSITTRIBPISCOFINSNFSERVICO | NUMBER(3,0) | CST de PIS/COFINS NF Serviço | OPERACIONAL | — |
| PERCNFSERVICO | NUMBER(12,4) | Percentual de NF Serviço por item | OPERACIONAL | — |
| VLNFSERVICO | NUMBER(18,6) | Valor de NF Serviço por item | OPERACIONAL | — |
| VLNFSERVICOPORKG | NUMBER(18,6) | Valor em kilos da NF Serviço por item | OPERACIONAL | — |
| PESOBRUTOFRETE | NUMBER(18,6) | Peso bruto do frete FOB | OPERACIONAL | — |
| PERCIVA2 | NUMBER(12,4) | Alíquota de ST Outorgado | OPERACIONAL | — |
| VLSTOUTORGADO | NUMBER(18,6) | Valor de ST Outorgado | OPERACIONAL | — |
| PERCICMSDESONERACAO | NUMBER(12,4) | Percentual de ICMS Desoneração | OPERACIONAL | — |
| CAGREG | VARCHAR2(20) | Chave para rastreio de lote | OPERACIONAL | — |
| CNPJFABRICANTE | VARCHAR2(18) | Informar o CNPJ do Fabricante da mercadoria | OPERACIONAL | — |
| FABRICANTE | VARCHAR2(60) | Informar o Nome do Fabricante da mercadoria | OPERACIONAL | — |
| INDESCALARELEVANTE | VARCHAR2(1) | Informa se o indice da mercadoria é de  escala relevânte | OPERACIONAL | — |
| CODAGREGACAO | VARCHAR2(20) | Código de agregação do produto | OPERACIONAL | — |
| CODBENEFICIONOTA | VARCHAR2(10) | Armazena o código de benefício fiscal que veio na nota (xml) | OPERACIONAL | — |
| VLICMSPARTREM | NUMBER(18,6) | Valor do ICMS de partilha para UF remetente | OPERACIONAL | — |
| ALIQINTERORIGPART | NUMBER(18,6) | Valor de ICMS da UF de origem | OPERACIONAL | — |
| MOSTRARITENSNAEMBMASTER | VARCHAR2(2) | Resultado do parametro 2494 - Mostrar Item Apenas na Embalagem Master | OPERACIONAL | — |
| FATORCONVEMB | NUMBER(18,6) | Fator de conversão da embalagem | OPERACIONAL | — |
| UNIDADEEMB | VARCHAR2(2) | Unidade da embalagem | OPERACIONAL | — |
| VLBASEST | NUMBER(18,6) | Valor da Base de ST, que será informada quando o ST for agregado ao valor de outras despesas | OPERACIONAL | — |
| IVA | NUMBER(18,6) | Valor do IVA, que será informada quando o ST for agregado ao valor de outras despesas | OPERACIONAL | — |
| ALIQ1 | NUMBER(18,6) | Valor da Alíquota1, que será informada quando o ST for agregado ao valor de outras despesas | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Valor do ST, para quando o ST for agregado ao valor de outras despesas. | OPERACIONAL | — |
| VERSAOREGISTRO | VARCHAR2(10) | Define a versão do sistema que o registro foi gravado. | OPERACIONAL | — |
| VLFCPPART | NUMBER(18,6) | Valor do FUNCEP | OPERACIONAL | — |
| VLICMSPART | NUMBER(18,6) | Valor de ICMS de partilha (valor que deverá ser utilizado para acrescer o valor do produto) | OPERACIONAL | — |
| VLBASEPARTDEST | NUMBER(18,6) | Valor da base de calculo na Uf de destino | OPERACIONAL | — |
| ALIQFCP | NUMBER(18,6) | Aliquota de FCP (fundo de combate a pobreza) | OPERACIONAL | — |
| ALIQINTERNADEST | NUMBER(18,6) | Aliquota de ICMS interna na UF de destino | OPERACIONAL | — |
| VLICMSPARTDEST | NUMBER(18,6) | Valor do ICMS Interestadual para a UF Destino | OPERACIONAL | — |
| PERCPROVPART | NUMBER(5,2) | Percentual provisório de partilha de ICMS | OPERACIONAL | — |
| VLICMSDIFALIQPART | NUMBER(22,6) | Valor de ICMS do diferencial de aliquota da partilha de ICMS | OPERACIONAL | — |
| PERCBASEREDPART | NUMBER(5,2) | Redução aplicada na base de Partilha na nota | OPERACIONAL | — |
| VLRICMSSIMPLESNAC | NUMBER(18,6) | Valor de ICMS Simples Nacional | OPERACIONAL | — |
| PERCICMSSIMPLESNAC | NUMBER(8,4) | Percentual Simples Nacional | OPERACIONAL | — |
| VLBASEFRETE | NUMBER(18,6) | Valor da base do frete do item | OPERACIONAL | — |
| VLBASEOUTROS | NUMBER(18,6) | Valor da base da outras despesas do item | OPERACIONAL | — |
| BONIFIC | VARCHAR2(1) | INFORMAR SE O PRODUTO É BONIFICAÇÃO OU NÃO | OPERACIONAL | — |
| UNIDADETRIB | VARCHAR2(6) | Unidade tributável. | OPERACIONAL | — |
| CODBENEFICIOFISCAL | VARCHAR2(10) | Código do beneficio fiscal utilizado na UF | OPERACIONAL | — |
| EXTIPI | VARCHAR2(3) | Exceção da TIPI para geração do XML NFe | OPERACIONAL | — |
| PISRETIDO | NUMBER(5,2) | Percentual PIS retido venda. | OPERACIONAL | — |
| COFINSRETIDO | NUMBER(5,2) | Percentual COFINS retido venda. | OPERACIONAL | — |
| IRRETIDO | NUMBER(5,2) | Percentual IR retido venda. | OPERACIONAL | — |
| CSLLRETIDO | NUMBER(5,2) | Percentual CSLL retido venda. | OPERACIONAL | — |
| VLPISRETIDO | NUMBER(18,6) | Valor PIS retido venda. | OPERACIONAL | — |
| VLCOFINSRETIDO | NUMBER(18,6) | Valor COFINS retido venda. | OPERACIONAL | — |
| VLIRRETIDO | NUMBER(18,6) | Valor IR retido venda. | OPERACIONAL | — |
| VLCSLLRETIDO | NUMBER(18,6) | Valor CSLL retido venda. | OPERACIONAL | — |
| VLREDCMVSIMPLESNAC | NUMBER(18,6) | Valor red. cmv simples nacional. | OPERACIONAL | — |
| VLREDPVENDASIMPLESNA | NUMBER(18,6) | Valor de redução no preço de venda para cliente Simples Nacional. | OPERACIONAL | — |
| PERDIFEREIMENTOICMS | NUMBER(8,4) | Percentual diferimento ICMS. | OPERACIONAL | — |
| VLICMSDIFERIDO | NUMBER(18,6) | Valor ICMS diferido. | OPERACIONAL | — |
| ESTCOMISSAORCA | VARCHAR2(1) | Indica se o item tem estorno de comissão ou não. | OPERACIONAL | — |
| CODMOVINSERVIVEL | NUMBER(8,0) | Codigo da movimentação do inservivel | OPERACIONAL | — |
| VLBASEFCPST | NUMBER(18,6) | Valor de base de calculo do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLBASEFCPICMS | NUMBER(18,6) | Valor de base de calculo do Fundo de Combate a Pobreza ICMS | OPERACIONAL | — |
| QTPERDA | NUMBER(18,6) | Quantidade perdida de matéria prima | OPERACIONAL | — |
| QTSOBRA | NUMBER(18,6) | Quantidade sobra de matéria prima | OPERACIONAL | — |
| VLMATERIAPRIMA | NUMBER(18,6) | Valor da composição da matéria prima | OPERACIONAL | — |
| CODMOTIVOICMSDESONERADO | VARCHAR2(2) | Código do Motivo da Desoneração do ICMS | OPERACIONAL | — |
| VLBCFCPSTRET | NUMBER(18,6) | Valor da base de calculo do FCP retido anteriormente por ST | OPERACIONAL | — |
| PERFCPSTRET | NUMBER(12,4) | Percentual do FCP retido anteriormente por Substituição Tributaria | OPERACIONAL | — |
| VLFCPSTRET | NUMBER(18,6) | Valor do FCP retido por Substituição Tributária | OPERACIONAL | — |
| STATUSPREDEVOLUCAO | VARCHAR2(2) | Status da pré-devolução | OPERACIONAL | — |
| USAMAIORVALORPARACALCULOICMS | VARCHAR2(1) | Usa maior valor para calculo do ICMS (Pauta de ICMS e preço de compra) | OPERACIONAL | — |
| OBSDEVOLUCAO | VARCHAR2(100) | Observação sobre o item que esta sendo devolvido | OPERACIONAL | — |
| USABASESTNOFCP | VARCHAR2(1) | Base FCP ST - Considera base do ST | OPERACIONAL | — |
| PERCREDBASEEFET | NUMBER(12,4) | Percentual de redução de base de calculo efetiva | OPERACIONAL | — |
| VLBASEEFET | NUMBER(18,6) | Valor da base de calculo efetiva | OPERACIONAL | — |
| PERCICMSEFET | NUMBER(12,4) | Percentual do ICMS efetivo | OPERACIONAL | — |
| VLICMSEFET | NUMBER(18,6) | Valor do ICMS efetivo | OPERACIONAL | — |
| VLSERVPRODUCAO | NUMBER(18,6) | Valor do serviço para produzir um item | OPERACIONAL | — |
| VLSERVPRODUCAOICMS | NUMBER(18,6) | Valor do icms para produzir um item | OPERACIONAL | — |
| VLSERVPRODUCAOCREDPIS | NUMBER(18,6) | Valor do pis para produzir um item | OPERACIONAL | — |
| VLSERVPRODUCAOCREDCOFINS | NUMBER(18,6) | Valor do cofins para produzir um item | OPERACIONAL | — |
| VLDESPFIN | NUMBER(18,6) | Valor da despesa financeira | OPERACIONAL | — |
| VLPAUTABCR | NUMBER(18,6) | Valor pauta do ST BCR | OPERACIONAL | — |
| VLADICIONALBCSTBCR | NUMBER(18,6) | Valor adicional base de cálc. ST BCR | OPERACIONAL | — |
| REDBASEIVABCR | NUMBER(18,6) | Redução da Base de IVA BCR | OPERACIONAL | — |
| REDBASEALIQEXTBCR | NUMBER(18,6) | Redução alíq. Externa BCR | OPERACIONAL | — |
| PERCIVABCR | NUMBER(10,2) | Percentual IVA BCR | OPERACIONAL | — |
| PERCICMSFRETEFOBSTBCR | NUMBER(12,4) | Percentual ICMS Frete FOB ST BCR | OPERACIONAL | — |
| PERCALIQINTBCR | NUMBER(12,4) | Percentual alíq. Interna BCR | OPERACIONAL | — |
| PERCALIQEXTBCR | NUMBER(12,4) | Percentual alíq. Externa BCR | OPERACIONAL | — |
| PERICMBCR | NUMBER(12,4) | Percentual ICMS BCR | OPERACIONAL | — |
| USAICMSDESONERACAO | VARCHAR2(1) | Indica se o ICMS desonerado será aproveitado na nota | OPERACIONAL | — |
| CONSIDERACREDSTFCPBCRCUSTOCONT | VARCHAR2(1) | Considera Crédito ST e FCP BCR custo contábil | OPERACIONAL | — |
| CONSIDERACREDSTFCPBCRCUSTOGER | VARCHAR2(1) | Considera Crédito ST e FCP BCR custo gerencial | OPERACIONAL | — |
| CONSIDERACREDICMSBCRCUSTOCONT | VARCHAR2(1) | Considera Crédito ICMS BCR custo contábil | OPERACIONAL | — |
| CONSIDERACREDICMSBCRCUSTOGER | VARCHAR2(1) | Considera Crédito ICMS BCR custo gerencial | OPERACIONAL | — |
| VLICMSBCRANT | NUMBER(18,6) | Valor de ICMS Substituto anterior. | OPERACIONAL | — |
| BASEICMSBCRANT | NUMBER(18,6) | Base de ICMS Substituto anterior. | OPERACIONAL | — |
| ALIQICMS1RET | NUMBER(12,4) | Alíquota de ICMS 1 Retido | OPERACIONAL | — |
| CODFABRICA | VARCHAR2(30) | Código de fábrica do produto | OPERACIONAL | — |
| UNIDADECOMERCIAL | VARCHAR2(6) | Unidade comercial do produto | OPERACIONAL | — |
| ALIQICMSFECPSTGUIA | NUMBER(12,4) | Alíquota de FECP ST Guia | OPERACIONAL | — |
| VLFECPSTGUIA | NUMBER(18,6) | Valor do FECP ST Guia | OPERACIONAL | — |
| VLBASEFCPSTGUIA | NUMBER(18,6) | Base do FECP ST Guia | OPERACIONAL | — |
| FATORCALCULADOXML | NUMBER(18,9) | Fator calculado no XML | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Código do supervisor | OPERACIONAL | — |
| CUSTOREALLIQ | NUMBER(18,6) | Gravar o custo real liquido | OPERACIONAL | — |
| CUSTOREALLIQANT | NUMBER(18,6) | Gravar o custo real liquido anterior | OPERACIONAL | — |
| CUSTOULTENTLIQ | NUMBER(18,6) | Gravar o custo de ultima entrada liquido | OPERACIONAL | — |
| CUSTOULTENTLIQANT | NUMBER(18,6) | Gravar o custo de ultima entrada liquido anterior | OPERACIONAL | — |
| USABASEREDICMSPRESUMIDO | VARCHAR2(1) | Utilizar Base Reduzida para Crédito Presumido | OPERACIONAL | — |
| GERABONUS | VARCHAR2(1) | Indica se irá gerar bônus para produto tintométrico | OPERACIONAL | — |
| CODEXCECAOPISCOFINS | NUMBER(6,0) | CODIGO DA EXCEÇÃO DE PIS/COFINS | OPERACIONAL | — |
| PRODUSAEXCECAOPISCOFINS | VARCHAR2(2) | SE O PRODUTO USOU EXCEÇÃO DE DE PIS/COFINS NA ENTRADA | OPERACIONAL | — |
| BASESTTRANSFCD | NUMBER(18,6) | Base do ST utilizado na transferência do CD Virtual | OPERACIONAL | — |
| VLSTTRANSFCD | NUMBER(18,6) | Valor do ST utilizado na transferência do CD Virtual | OPERACIONAL | — |
| BASEICMSTRANSFCD | NUMBER(18,6) | Base do ICMS utilizado na transferência do CD Virtual | OPERACIONAL | — |
| VLICMSTRANSFCD | NUMBER(18,6) | Valor do ICMS utilizado na transferência do CD Virtual | OPERACIONAL | — |
| PERCBASEREDSTFONTEORIGINAL | NUMBER(8,4) | Perc. Base Red. St. Fonte Original | OPERACIONAL | — |
| VLDESCCMVPROMOCAOMED | NUMBER(18,6) | Valor desconto cmv promoção medicamentos | OPERACIONAL | — |
| VLPISRETORGPUB | NUMBER(18,6) | Valor do PIS que será retido pelo orgão publico | OPERACIONAL | — |
| VLCOFINSRETORGPUB | NUMBER(18,6) | Valor do Cofins que será retido pelo orgão publico | OPERACIONAL | — |
| VLIRPJRETORGPUB | NUMBER(18,6) | Valor do IRPJ que será retido pelo orgão publico | OPERACIONAL | — |
| VLCSLLRETORGPUB | NUMBER(18,6) | Valor do CSLL que será retido pelo orgão publico | OPERACIONAL | — |
| VLFECPTRANSFCD | NUMBER(18,6) | Valor do FECP utilizado na transferência do CD Virtual | OPERACIONAL | — |
| PERCFECPTRANSFCD | NUMBER(18,6) | Percentual do FECP utilizado na transferência do CD Virtual | OPERACIONAL | — |
| BASEFECPTRANSFCD | NUMBER(18,6) | Base do FECP utilizado na transferência do CD Virtual | OPERACIONAL | — |
| DESCRICAONFE | VARCHAR2(120) | Descrição do produto no XML | OPERACIONAL | — |
| XML_QCOM | NUMBER(18,6) | Quantidade comercial no XML | OPERACIONAL | — |
| XML_QTRIB | NUMBER(18,6) | Quantidade tributada do XML | OPERACIONAL | — |
| NUMLOTEFORNEC | VARCHAR2(20) | Numero do lote no fornecedor | OPERACIONAL | — |
| USAPMPFBASEST | VARCHAR2(1) | Usa Preço Máximo Pessoa Física como Base de ST | OPERACIONAL | — |
| USAPFABBASEST | VARCHAR2(1) | Usa Preço de Fábrica como Base de ST | OPERACIONAL | — |
| PERCREDPMPF | NUMBER(12,4) | Alíquota de redução do Preço Máximo Pessoa Física | OPERACIONAL | — |
| PERCREDPFAB | NUMBER(12,4) | Alíquota de redução do Preço de Fábrica | OPERACIONAL | — |
| PMPFMEDICAMENTO | NUMBER(18,6) | Preço Máximo Pessoa Física | OPERACIONAL | — |
| PRECOFABRICA | NUMBER(18,6) | Preço de Fábrica | OPERACIONAL | — |
| CALCULAPISCOFINSCOMIPI | VARCHAR2(1) | Considera IPI para cálculo PIS/COFINS | OPERACIONAL | — |
| PERCDESONERACAO | NUMBER(10,4) | Percentual de desoneração será utilizado no recálculo de desoneração na rotina 1000 | OPERACIONAL | — |
| QBCMONO | NUMBER(22,10) | BC do icms próprio | OPERACIONAL | — |
| ADREMICMS | NUMBER(12,4) | Alíquota ad rem do ICMS | OPERACIONAL | — |
| VICMSMONO | NUMBER(22,10) | Valor do ICMS próprio | OPERACIONAL | — |
| QBCMONORETEN | NUMBER(22,10) | BC do ICMS sujeito a retenção | OPERACIONAL | — |
| ADREMICMSRETEN | NUMBER(12,4) | Alíquota ad rem do ICMS | OPERACIONAL | — |
| VICMSMONORETEN | NUMBER(22,10) | Valor do ICMS com retenção | OPERACIONAL | — |
| PREDADREM | NUMBER(12,4) | Percentual de redução da alíquota adremICMS | OPERACIONAL | — |
| MOTREDADREM | NUMBER(1,0) | Motivo da redução do adrem | OPERACIONAL | — |
| QBCMONODIF | NUMBER(22,10) | BC do ICMS diferido | OPERACIONAL | — |
| ADREMICMSDIF | NUMBER(12,4) | Alíquota ad rem do ICMS diferido | OPERACIONAL | — |
| VICMSMONODIF | NUMBER(22,10) | Valor do ICMS diferido | OPERACIONAL | — |
| QBCMONORET | NUMBER(22,10) | BC do ICMS retido anteriormente | OPERACIONAL | — |
| ADREMICMSRET | NUMBER(12,4) | Alíquota ad rem do imposto retido anteriormente | OPERACIONAL | — |
| VICMSMONORET | NUMBER(22,10) | Valor do ICMS retido anteriormente | OPERACIONAL | — |
| VLFCPDIF | NUMBER(20,8) | Valor do Funcep Diferido | OPERACIONAL | — |
| USAMAIORVALORPARACALCULOIPI | VARCHAR2(1) | Considera maior entre Preço Líquido e Pauta IPI/Valor IPI | OPERACIONAL | — |
| VLIISUSPENSOULTENT_ANT | NUMBER(18,6) | Valor II Suspenso da Ultima Entrada Anterior | OPERACIONAL | — |
| VLIPISUSPENSOULTENT_ANT | NUMBER(18,6) | Valor de IPI Suspenso de Ultima Entrada Anterior | OPERACIONAL | — |
| PLIQULTENT | NUMBER(18,6) | Preço de compra da última entrada. | OPERACIONAL | — |
| PLIQULTENTANT | NUMBER(18,6) | Preço de compra da entrada anterior | OPERACIONAL | — |
| CUSTOULTENTFISCAL | NUMBER(18,6) | Custo Ultima Entrada Fiscal | OPERACIONAL | — |
| CUSTOFISCAL | NUMBER(18,6) | Custo Medio Fiscal | OPERACIONAL | — |
| CUSTOFISCALANT | NUMBER(18,6) | Custo Fiscal Anterior | OPERACIONAL | — |
| CUSTOFISCALANTCANC | NUMBER(18,6) | Custo Fiscal Anterior ao Cancelamento | OPERACIONAL | — |
| CUSTOFISCALCANC | NUMBER(18,6) | Custo Fiscal do Cancelamento | OPERACIONAL | — |
| SOMACREDCUSTOICMSVLUTENT | VARCHAR2(1) | Somar CredCusto ICMS ao vlultent em nota de importação 3010 | OPERACIONAL | — |
| REGIMEESPECIALBA | VARCHAR2(1) | Regime Especial BA | OPERACIONAL | — |
| REGIMEESPECIALPBMED | VARCHAR2(1) | Regime Especial PB Med. | OPERACIONAL | — |
| USAPMPFBASESTMG | VARCHAR2(1) | Usa PMPF Base ST MG | OPERACIONAL | — |
| ALIQEFETIVAFEEF | NUMBER(12,4) | ALIQEFETIVAFEEF | OPERACIONAL | — |
| IVAFEEF | NUMBER(12,4) | PERCPIVAFEEF | OPERACIONAL | — |
| ALIQINTERNAFEEF | NUMBER(12,4) | ALIQINTERNAFEEF | OPERACIONAL | — |
| ALIQEXTERNAFEEF | NUMBER(12,4) | ALIQEXTERNAFEEF | OPERACIONAL | — |
| PERCCREDALIQEXTERNAFEEF | NUMBER(12,4) | PERCCREDALIQEXTERNAFEEF | OPERACIONAL | — |
| PERCSTSAIDAFEEF | NUMBER(12,4) | PERCSTSAIDAFEEF | OPERACIONAL | — |
| PERCFEEF | NUMBER(12,4) | PERCVLFEEF | OPERACIONAL | — |
| BASECALCSTFEEF | NUMBER(22,6) | BASECALCSTFEEF | OPERACIONAL | — |
| VLCALCFEEF | NUMBER(22,6) | VLCALCFEEF | OPERACIONAL | — |
| VLFRETEINTERNACIONAL | NUMBER(18,6) | Valor do Frete Internacional | OPERACIONAL | — |
| VLSEGUROINTERNACIONAL | NUMBER(18,6) | Valor do Seguro Internacional | OPERACIONAL | — |
| VLFRETECUSTOINTERNACIONAL | NUMBER(18,6) | Valor do Frete Internacional Custo | OPERACIONAL | — |
| VLSEGUROCUSTOINTERNACIONAL | NUMBER(18,6) | Valor do Seguro Internacional Custo | OPERACIONAL | — |
| PRECOBASE | NUMBER(22,10) | PREÇO BASE PARA CALCULO CBS-IBS-IS | OPERACIONAL | — |
| FATORAUTOMATICO | VARCHAR2(1) | Fator é automático (rotina 253) | OPERACIONAL | — |
| SITTRIBUTORIG | VARCHAR2(3) | Armazena o CST (Código de Situação Tributária) informado no XML do fornecedor, exatamente como recebido. | OPERACIONAL | — |
| UTILIZAPMPFSTMG | VARCHAR2(1) | Usa PMPF ST MG | OPERACIONAL | — |
| NITEMXML | NUMBER(38,0) | Descricao coluna NITEMXML | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
