# 📊 Tabela: PCMOVCOMPLE

> **Descrição (Oracle):** Tabela de complemento da movimentação de registros

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSITEM | NUMBER(18,0) | Número do item relacionado a tabela PCMOV | CHAVE PRIMÁRIA (PK) | [PCMOV](PCMOV.md) |
| DTREGISTRO | DATE | Data de criação do registro | OPERACIONAL | — |
| PERPISCALCDI | NUMBER(8,4) | Percentual de PIS calculo da D.I. | OPERACIONAL | — |
| PERCOFINSCALCDI | NUMBER(8,4) | Percentual de COFINS calculo da D.I. | OPERACIONAL | — |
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
| DTESTORNO | DATE | Data de Estorno da Movimentação. | OPERACIONAL | — |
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
| VLICMS | NUMBER(18,6) | Valor do ICMS. | OPERACIONAL | — |
| PERDIFEREIMENTOICMS | NUMBER(8,4) | Percentual diferimento ICMS. | OPERACIONAL | — |
| VLICMSDIFERIDO | NUMBER(18,6) | Valor ICMS diferido. | OPERACIONAL | — |
| VLPAUTAIPI | NUMBER(18,6) | Informar valor da pauta do IPI na tabela PCMOVCOMPLE. | OPERACIONAL | — |
| STBCRANT | NUMBER(18,6) | ST Bcr anterior. | OPERACIONAL | — |
| BASEBCRANT | NUMBER(18,6) | Base ST BCR anterior. | OPERACIONAL | — |
| CODFILIALDEST | VARCHAR2(2) | Código da filial/depósito de destino para armazenagem | OPERACIONAL | — |
| VLPEDAGIO | NUMBER(18,6) | Valor do pedágio sobre o item. | OPERACIONAL | — |
| PERCPEDAGIO | NUMBER(12,4) | Percentual do pedágio sobre o item. | OPERACIONAL | — |
| DEDUZIRICMSIMPORTACAO | VARCHAR2(1) | Somar ICMS ao custo unitário na primeira NF importação "N". | OPERACIONAL | — |
| CODSITTRIBIPI | NUMBER(3,0) | Situação Tributária do IPI | OPERACIONAL | — |
| APLICREDBASEIVAPLIQ | VARCHAR2(1) | Aplicar redução base IVA preço liquido | OPERACIONAL | — |
| APLICREDBASEIVAPLIQBCR | VARCHAR2(1) | Aplicar redução base IVA preço liquido BCR | OPERACIONAL | — |
| CALCTRIBMANUAL | VARCHAR2(1) | Parâmetro para informar se calculo da tributação vai ser manual ou automática | OPERACIONAL | — |
| PRODDESCRICAODANFE | VARCHAR2(500) | Descrição produto Danfe | OPERACIONAL | — |
| PERCMVAORIG | NUMBER(12,4) | Percentual de MVA Original para cálculo do MVA ajustado | OPERACIONAL | — |
| VLPAUTAPISCOFINS | NUMBER(18,6) | Valor pauta PIS/COFINS | OPERACIONAL | — |
| USAPISCOFINSLIT | VARCHAR2(1) | Usa PIS/COFINS por litragem | OPERACIONAL | — |
| PISCOFINSDEDUZIDO | VARCHAR2(1) | PIS/COFINS deduzido do valor do produto | OPERACIONAL | — |
| VLRICMSSIMPLESNAC | NUMBER(18,6) | Valor de ICMS Simples Nacional | OPERACIONAL | — |
| PERCICMSSIMPLESNAC | NUMBER(8,4) | Percentual Simples Nacional | OPERACIONAL | — |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código da tributação de PIS/COFINS | OPERACIONAL | — |
| PERCALTERCUSTOENT | NUMBER(6,2) | Percentual de acréscimo no custo do produto por não reembolso da avaria. | OPERACIONAL | — |
| VLDESCORGAOPUB | NUMBER(8,2) | Desconto para orgão público. | OPERACIONAL | — |
| QTPERDA | NUMBER(14,8) | Campo para armazenar a quantidade de insumos que foram perdidas durante o processo de beneficiamento. | OPERACIONAL | — |
| SUBSTANCIA | VARCHAR2(10) | Gravar a substancia do produto para obter um controle especial | OPERACIONAL | — |
| VLBASEFRETE | NUMBER(18,6) | Valor da base do frete do item | OPERACIONAL | — |
| VLBASEOUTROS | NUMBER(18,6) | Valor da base da outras despesas do item | OPERACIONAL | — |
| PRECOMAXCONSUM | NUMBER(18,6) | Preço máximo consumidor | OPERACIONAL | — |
| DESCPRECOFAB | NUMBER(18,6) | Desconto Preço de Fábrica | OPERACIONAL | — |
| PORIGINAL | NUMBER(18,6) | Preço original | OPERACIONAL | — |
| VLOUTROSCUSTOS | NUMBER(18,6) | Valor de outros custos do item de importação. | OPERACIONAL | — |
| PERACRESCIMOFUNCEP | NUMBER(8,4) | Percentual de Acréscimo do Fundo de Combate e Erradicação da Pobreza | OPERACIONAL | — |
| VLACRESCIMOFUNCEP | NUMBER(20,8) | Valor de Acréscimo do Fundo de Combate e Erradicação da Pobreza | OPERACIONAL | — |
| BONIFIC | VARCHAR2(1) | INFORMAR SE O PRODUTO É BONIFICAÇÃO OU NÃO | OPERACIONAL | — |
| PERCCAPATAZIA | NUMBER(18,6) | Percentual da capatazia rateado entre os itens de importação. | OPERACIONAL | — |
| VLCAPATAZIA | NUMBER(18,6) | Valor da capatazia rateado entre os itens de importação. | OPERACIONAL | — |
| USAPMCBASEST | VARCHAR2(1) | Usa PMC base ST | OPERACIONAL | — |
| PERCREDPMC | NUMBER(12,4) | Perc.redução PMC | OPERACIONAL | — |
| CODPRODACABCESTA | NUMBER(6,0) | Código de produto acabado da cesta | OPERACIONAL | — |
| EANCODPROD | NUMBER(14,0) | EAN Cód. Prod. | OPERACIONAL | — |
| PERCFRETENFCUSTO | NUMBER(12,4) | Percentual de frete NF custo | OPERACIONAL | — |
| VLFRETENFCUSTO | NUMBER(18,6) | Valor do frete NF custo | OPERACIONAL | — |
| PERCSEGUROCUSTO | NUMBER(12,4) | Percentual de seguro NF custo | OPERACIONAL | — |
| VLSEGUROCUSTO | NUMBER(18,6) | Valor do seguro NF custo | OPERACIONAL | — |
| PERCCAPATAZIACUSTO | NUMBER(18,6) | Percentual de capatazia NF custo | OPERACIONAL | — |
| VLCAPATAZIACUSTO | NUMBER(18,6) | Valor da capatazia NF custo | OPERACIONAL | — |
| PERCDESPDENTRONFCUSTO | NUMBER(12,4) | Percentual de acréscimo NF custo | OPERACIONAL | — |
| VLDESPDENTRONFCUSTO | NUMBER(18,6) | Valor do acréscimo NF custo | OPERACIONAL | — |
| PERCOUTRASDESPIMP | NUMBER(12,4) | Percentual de outras despesas importação | OPERACIONAL | — |
| TIPOCALCST | VARCHAR2(1) | Tipo do calculo do ST | OPERACIONAL | — |
| IPIPORVALOR | VARCHAR2(1) | IPI com valor fixo | OPERACIONAL | — |
| PERCADUANEIRA | NUMBER(12,4) | Percentual de despesas aduaneira | OPERACIONAL | — |
| PERCSISCOMEX | NUMBER(12,4) | Percentual de taxas com siscomex | OPERACIONAL | — |
| UTILIZACREDREDPISCOFINS | VARCHAR2(1) | Alíquota crédito reduzido PIS/COFINS | OPERACIONAL | — |
| QTLITRAGEM | NUMBER(18,6) | Quantidade litragem | OPERACIONAL | — |
| NUMDRAWBACK | VARCHAR2(20) | Número do Ato Concessório do regime | OPERACIONAL | — |
| ALIQICMSFECP | NUMBER(8,4) | Alíquota de ICMS Fecp. | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor Fecp. | OPERACIONAL | — |
| VLICMSANTECIPADO | NUMBER(18,6) | Valor do ICMS Antecipado | OPERACIONAL | — |
| PERCDESCINDUSTRIA | NUMBER(18,6) | % desconto industria | OPERACIONAL | — |
| CODLINHAPRAZO | NUMBER(6,0) | Código Linha Prazo | OPERACIONAL | — |
| VLDESCONTOCUSTO | NUMBER(18,6) | Valor das Deduções Custo | OPERACIONAL | — |
| PTABELACUSTO | NUMBER(18,6) | Preço de Compra Custo | OPERACIONAL | — |
| PERCSISCOMEXCUSTO | NUMBER(12,4) | Percentual Siscomex Custo | OPERACIONAL | — |
| VLSISCOMEXCUSTO | NUMBER(18,6) | Valor Siscomex Custo | OPERACIONAL | — |
| PERCADUANEIRACUSTO | NUMBER(12,4) | Percentual Despesa Aduaneira Custo | OPERACIONAL | — |
| VLADUANEIRACUSTO | NUMBER(18,6) | Valor Despesa Aduaneira Custo | OPERACIONAL | — |
| PERCOUTRASDESPIMPCUSTO | NUMBER(12,4) | Percentual Outras Despesas Importação Custo | OPERACIONAL | — |
| VLOUTRASDESPIMPCUSTO | NUMBER(18,6) | Valor Outras Despesas Importação Custo | OPERACIONAL | — |
| PERCOUTROSCUSTOSCUSTO | NUMBER(12,4) | Percentual Outros Custos Importação Custo | OPERACIONAL | — |
| VLOUTROSCUSTOSCUSTO | NUMBER(18,6) | Valor Outros Custos Importação Custo | OPERACIONAL | — |
| CUSTOULTENTCONT | NUMBER(22,6) | Custo da última entrada contábil - entrada | OPERACIONAL | — |
| CUSTOULTENTCONTANT | NUMBER(22,6) | Custo da última entrada contábil - anterior | OPERACIONAL | — |
| BASEICMSANTECIPADO | NUMBER(18,6) | Base do ICMS Antecipado | OPERACIONAL | — |
| BASECREDPRESUMIDO | NUMBER(18,6) | Base do Crédito Presumido | OPERACIONAL | — |
| PERCCARGATRIBMEDIA | NUMBER(18,6) | Percentual de carga tributária média, utilizado no SEFAZ MT para calculo da substituição tributária | OPERACIONAL | — |
| IDVENDA | NUMBER(6,0) | Identificação de Venda | OPERACIONAL | — |
| VLBASEIPISUSPENSO | NUMBER(18,6) | Base do IPI suspenso | OPERACIONAL | — |
| VLIPISUSPENSO | NUMBER(18,6) | Valor do IPI suspenso | OPERACIONAL | — |
| PERCIPISUSPENSO | NUMBER(12,4) | Percentual do IPI suspenso | OPERACIONAL | — |
| PARTICIPAGIRO | VARCHAR2(1) | Parcicipa Giro | OPERACIONAL | — |
| NUMLISTA | NUMBER(6,0) | Número da Lista de Presente | OPERACIONAL | — |
| NUMSEQITEMCONTRATO | NUMBER(6,0) | Número da Sequência do Item no Contrato | OPERACIONAL | — |
| VLDESCABATIMENTO | NUMBER(18,6) | GRAVAR O VALOR DO DESCONTO DO ABATIMENTO | OPERACIONAL | — |
| PERCIPIOUTRAS | NUMBER(12,4) | Percentual de IPI | OPERACIONAL | — |
| VLIPIOUTRAS | NUMBER(18,6) | Valor do IPI | OPERACIONAL | — |
| BASEIPIOUTRAS | NUMBER(18,6) | Base do IPI | OPERACIONAL | — |
| PERCSTOUTRAS | NUMBER(12,4) | Percentual de ST | OPERACIONAL | — |
| VLSTOUTRAS | NUMBER(18,6) | Valor do ST | OPERACIONAL | — |
| BASESTOUTRAS | NUMBER(18,6) | Base do ST | OPERACIONAL | — |
| PERCDESCABATIMENTO | NUMBER(18,6) | Percentual de abatimento | OPERACIONAL | — |
| CALCCREDIPICONT | VARCHAR2(1) | Calcula crédito IPI custo contabil na importação | OPERACIONAL | — |
| APROVEITACREDICMSCONT | VARCHAR2(1) | Aproveita crédito ICMS custo contabil na importação | OPERACIONAL | — |
| APROVEITACREDPISCOFINSCONT | VARCHAR2(1) | Aproveita crédito PIS/COFINS custo contabil na importação | OPERACIONAL | — |
| QTUN | NUMBER(16,0) | Quantidade em unidades de venda | OPERACIONAL | — |
| VLBASEPISCOFINSBKP | NUMBER(18,6) | Backup da base de PIS/COFINS | OPERACIONAL | — |
| PERPISBKP | NUMBER(12,4) | Backup da alíquota de PIS | OPERACIONAL | — |
| VLCREDPISBKP | NUMBER(18,6) | Backup do valor do PIS | OPERACIONAL | — |
| PERCOFINSBKP | NUMBER(12,4) | Backup da alíquota de COFINS | OPERACIONAL | — |
| VLCREDCOFINSBKP | NUMBER(18,6) | Backup do valor do COFINS | OPERACIONAL | — |
| GERABASEPISCOFINSSEMALIQ | VARCHAR2(1) | Defina se deve gerar base de PIS/CONFINS mesmo quando não for informado aliquotas de PIS/CONFINS | OPERACIONAL | — |
| PERCICMSBASEICMSANTECIPADO | NUMBER(12,4) | Aliq. Para base do ICMS antecipado | OPERACIONAL | — |
| CODSITTRIBST | VARCHAR2(2) | GRAVAR O CÓDIGO DA SITUAÇÃO TRIBUTÁRIA ST | OPERACIONAL | — |
| NUMTRANSITEMDEV | NUMBER(10,0) | Número de transação do item de devolução. Permite rastrear o item da venda apartir do item devolvido. | OPERACIONAL | — |
| NUMINVENT | NUMBER(8,0) | Número do Inventário | OPERACIONAL | — |
| ICMSPAUTA | VARCHAR2(1) | Indica se a base de ICMS foi pauta. | OPERACIONAL | — |
| CODEMITENTEITEMPEDIDO | NUMBER(8,0) | Codigo emitente que incluiu o item no pedido | OPERACIONAL | — |
| VLSUBTOTITEM | NUMBER(18,6) | Valor SubTotal do Item - ECF | OPERACIONAL | — |
| PERDESCINICOMISS | NUMBER(12,6) | Perc. Desc. Inicial Faixa Comissão. | OPERACIONAL | — |
| PERDESCFIMCOMISS | NUMBER(12,6) | Perc. Desc. Final Faixa Comissão. | OPERACIONAL | — |
| CONCEDERMAIORCOMISSREG | VARCHAR2(1) | Conceder maior Comissão das Faixas. | OPERACIONAL | — |
| ANP | NUMBER(9,0) | Código ANP combustível. | OPERACIONAL | — |
| UNIDADETRIB | VARCHAR2(6) | Unidade tributável. | OPERACIONAL | — |
| FATORCONVTRIB | NUMBER(12,6) | Fator conversão tributável. | OPERACIONAL | — |
| CONSIISUSPENSOBASEICMS | VARCHAR2(1) | Considera II Suspenso base ICMS. | OPERACIONAL | — |
| CONSIPISUSPENSOBASEICMS | VARCHAR2(1) | Considera IPI Suspenso base ICMS. | OPERACIONAL | — |
| VLIISUSPENSO | NUMBER(18,6) | Valor do II Suspenso. | OPERACIONAL | — |
| VLALTERCUSTOENT | NUMBER(18,6) | Acréscmo no Custo da Última Entrada. | OPERACIONAL | — |
| REGIMEESPECIAL | VARCHAR2(1) | Regime Especial. | OPERACIONAL | — |
| CONSIDERASTNFCUSTO | VARCHAR2(1) | Considera ST NF  no Custo. | OPERACIONAL | — |
| CONSIDERASTGUIACUSTO | VARCHAR2(1) | Considera ST Guia no Custo. | OPERACIONAL | — |
| CONSIDERASTNFCUSTOCONT | VARCHAR2(1) | Considera ST NF no Custo Contábil. | OPERACIONAL | — |
| CONSIDERASTGUIACUSTOCONT | VARCHAR2(1) | Considera ST Guia no Custo Contábil. | OPERACIONAL | — |
| UTILIZABASEPISCOFINSSUSP | VARCHAR2(1) | Utiliza Base PIS/COFINS Suspenso. | OPERACIONAL | — |
| VLSUBTOTDESCONTO | NUMBER(12,2) | Valor do subtotal de desconto do item. | OPERACIONAL | — |
| NUMFCI | VARCHAR2(36) | Ficha de Conteúdo de Importação. | OPERACIONAL | — |
| VLPARCELAIMPFCI | NUMBER(18,6) | Valor da Parcela Importada. | OPERACIONAL | — |
| PERCCONTEUDOIMPFCI | NUMBER(5,2) | Conteúdo de Importação. | OPERACIONAL | — |
| VLIMPORTACAOFCI | NUMBER(18,6) | Valor de Importação. | OPERACIONAL | — |
| CONTROLARFCI | VARCHAR2(1) | Controla Ficha de Conteúdo de Importação. | OPERACIONAL | — |
| CODPRODGNRE | NUMBER(6,0) | CÓDIGO DO PRODUTO PARA GNRE. | OPERACIONAL | — |
| VLITEMTRIBUTOS | NUMBER(18,6) | VALOR DOS TRIBUTOS POR ITEM. | OPERACIONAL | — |
| ENDERECADO | VARCHAR2(1) | Informa se o produto já foi endereçado. | OPERACIONAL | — |
| CUSTOFINSEMST | NUMBER(18,6) | Valor do Custo médio Financeiro sem ST NF e GUIA. | OPERACIONAL | — |
| CUSTOFINSEMSTANT | NUMBER(18,6) | Valor do Custo médio Financeiro sem ST NF e GUIA Anterior. | OPERACIONAL | — |
| QTDIGITADA | NUMBER(18,6) | Quantidade digitada pelo usúario. | OPERACIONAL | — |
| VLDESCSOCIOTORCEDOR | NUMBER(18,2) | Desconto Sóscio Torcedor | OPERACIONAL | — |
| SUJDESONERACAO | VARCHAR2(1) | Este parâmetro ira dizer se o produto esta ou não sujeito a desoneração | OPERACIONAL | — |
| CNAEDESONERACAO | VARCHAR2(60) | Código CNAE sera utilizado no recálculo desoneração na rotina 1000 | OPERACIONAL | — |
| PERCDESONERACAO | NUMBER(10,2) | Percentual de desoneração será utilizado no recálculo de desoneração na rotina 1000 | OPERACIONAL | — |
| NUMRECOPI | NUMBER(20,0) | Número sujeito ao controle de papel imune | OPERACIONAL | — |
| NUMERORECOPI | VARCHAR2(20) | Número sujeito ao controle de papel imune | OPERACIONAL | — |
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
| PERCAFRMM | NUMBER(12,4) | Percentual de Adicional de Frete para a Renovação da Marinha Mercante | OPERACIONAL | — |
| VLAFRMM | NUMBER(18,6) | Valor do Adicional de Frete para a Renovação da Marinha Mercante | OPERACIONAL | — |
| PERCAFRMMCUSTO | NUMBER(12,4) | Percentual de Adicional de Frete para a Renovação da Marinha Mercante | OPERACIONAL | — |
| VLAFRMMCUSTO | NUMBER(18,6) | Valor do Adicional de Frete para a Renovação da Marinha Mercante | OPERACIONAL | — |
| ORIGMERCTRIB | VARCHAR2(1) | Código de origem da mercadoria na situação tributária | OPERACIONAL | — |
| VLPISCALCDI | NUMBER(18,6) | Valor do PIS suspenso | OPERACIONAL | — |
| VLCOFINSCALCDI | NUMBER(18,6) | Valor do COFINS suspenso | OPERACIONAL | — |
| USAUNIDADEMASTER | VARCHAR2(1) | Indica se o produto foi gravado para respeitar a quantidade master ou não. | OPERACIONAL | — |
| NUMTRANSTRANSFORIG | NUMBER(10,0) | Transação da PCMOV das transferencias virtuais. | OPERACIONAL | — |
| NUMTRANSNUMEROSERIE | NUMBER(10,0) | Número da transação de movimentação | OPERACIONAL | — |
| VERSAOREGISTRO | VARCHAR2(10) | Define a versão do sistema que o registro foi gravado. | OPERACIONAL | — |
| PERCBONIFIC | NUMBER(18,6) | % Bonificação Dinheiro | OPERACIONAL | — |
| VLADICIONALBCICMSANTECIP | NUMBER(18,6) | Valor adicional base Icms Antecipado | OPERACIONAL | — |
| APLICPERCIVAPAUTAICMSANTECIP | VARCHAR2(1) | Aplica IVA sobre valor de pauta ICMS antecipado | OPERACIONAL | — |
| PERCICMSFRETEFOBICMSANTECIP | NUMBER(12,4) | % ICMS Frete FOB p/ calc.Icms Antecipado | OPERACIONAL | — |
| PERCMVAORIGICMSANTECIP | NUMBER(12,4) | % IVA Original ICMS Antecipado | OPERACIONAL | — |
| PERCCARGATRIBMEDIAICMSANTECIP | NUMBER(18,6) | % Carga Média tributária Icms Antecipado | OPERACIONAL | — |
| REDBASEIVAICMSANTECIP | NUMBER(18,6) | % Redução IVA Icms Antecipado | OPERACIONAL | — |
| REDBASEALIQEXTICMSANTECIP | NUMBER(18,6) | % Redução Aliquota externa ICMS Antecipado. | OPERACIONAL | — |
| PERCANTIDUMPING | NUMBER(12,4) | Percentual Antidumping DI | OPERACIONAL | — |
| VLANTIDUMPING | NUMBER(18,6) | Valor Antidumping DI | OPERACIONAL | — |
| PERCANTIDUMPINGCUSTO | NUMBER(12,4) | Percentual Antidumping Custo | OPERACIONAL | — |
| VLANTIDUMPINGCUSTO | NUMBER(18,6) | Valor Antidumping Custo | OPERACIONAL | — |
| VLITEMTRIBUTOSEST | NUMBER(18,6) | Valor dos tributos estaduais do item | OPERACIONAL | — |
| VLITEMTRIBUTOSMUNIC | NUMBER(18,6) | Valor dos tributos municipais do item | OPERACIONAL | — |
| UNIDADELICIT | VARCHAR2(2) | Unidade Licitação | OPERACIONAL | — |
| QTUNITLICIT | NUMBER(22,8) | Quantidade unidade licitação | OPERACIONAL | — |
| CODMOTIVOICMSDESONERADO | VARCHAR2(2) | Código do Motivo da Desoneração do ICMS | OPERACIONAL | — |
| VLICMSDESONERACAO | NUMBER(18,6) | Valor do ICMS Desonerado | OPERACIONAL | — |
| CODFIGURADESONICMS | NUMBER(8,0) | Código de figura desoneração de ICMS | OPERACIONAL | — |
| PERCREDALIQIPI | NUMBER(18,6) | Percentual de Redução da Alíquota de IPI | OPERACIONAL | — |
| FATORCONVCOM | NUMBER(12,6) | Fator conversão comercial | OPERACIONAL | — |
| PRECOUTILIZADONFE | VARCHAR2(2) | Tipo de preço utilizado na NFE | OPERACIONAL | — |
| ALIQREDUCAOPIS | NUMBER(12,4) | % de Redução de Alíquota de PIS | OPERACIONAL | — |
| ALIQREDUCAOCOFINS | NUMBER(12,4) | % de Redução Alíquota da COFINS | OPERACIONAL | — |
| ENVIARALIQREDUCAOPISCOFINS | VARCHAR2(1) | Enviar informações de % redução de aliq pis e % de redução da confins em infAdProd | OPERACIONAL | — |
| NUMSERIESAT | VARCHAR2(13) | Número de série equipamento SAT | OPERACIONAL | — |
| VLICMSCHEIO | NUMBER(18,6) | Valor do icms sem diferimento | OPERACIONAL | — |
| NUMPEDCLI | VARCHAR2(15) | Número do pedido do cliente | OPERACIONAL | — |
| PERCICMSREDFRETEFOB | NUMBER(18,6) | Percentual de Redução de ICMS Frete FOB | OPERACIONAL | — |
| PERCCARGEFETIV | NUMBER(6,2) | % de carga efetiva do produto | OPERACIONAL | — |
| CODENQIPI | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| DESCRICAONFCOMP | VARCHAR2(120) | Descrição para notas complementares | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Sem descrição | OPERACIONAL | — |
| VLSTDEVFORNEC | NUMBER(18,6) | Valor de ST para devoluções fornecedor ressarcimento | OPERACIONAL | — |
| VLBASESTDEVFORNEC | NUMBER(18,6) | Valor da base ST para devoluções fornecedor ressarcimento | OPERACIONAL | — |
| PERCICMS | NUMBER(8,4) | Percentual de ICMS | OPERACIONAL | — |
| CODCNAESERV | NUMBER(20,0) | Código CNAE do Serviço | OPERACIONAL | — |
| CODTIPOSERVICO | VARCHAR2(9) | Código do serviço conforme tabela 06 do layout do SPED | OPERACIONAL | — |
| PERCRETSOBREVLTOTALCPRBSERV | NUMBER(18,6) | Percentual sobre valor total CPRB servico | OPERACIONAL | — |
| PERCRETCPRBSERV | NUMBER(18,6) | Percentual retenção do CPRB sobre o serviço | OPERACIONAL | — |
| PERCRETSOBREVLTOTALINCISERV | NUMBER(18,6) | Percentual sobre valor total de incidência do serviço | OPERACIONAL | — |
| TERMPOSERVICO | NUMBER(6,0) | Tempo adicional do serviço | OPERACIONAL | — |
| RETERINSSCPRBSERV | VARCHAR2(2) | Reter INSS-CPRB serviço | OPERACIONAL | — |
| RETERVALORINCSER | VARCHAR2(2) | Reter valor de incidência do serviço | OPERACIONAL | — |
| TIPOPROCESSOSERV | VARCHAR2(2) | Tipo de processo do serviço | OPERACIONAL | — |
| NUMEROPROCESSOSERV | VARCHAR2(100) | Número do processo do serviço | OPERACIONAL | — |
| PERCRETINCIDENCIASERV | NUMBER(18,6) | Percentual de retenção de incidência do serviço | OPERACIONAL | — |
| VLBASEPART_DESATIVADO | NUMBER(18,6) | Valor da base de calculo na Uf de destino | OPERACIONAL | — |
| ALIQFCPPART_DESATIVADO | NUMBER(18,6) | Percentual do FUNCEP | OPERACIONAL | — |
| ALIQICMSPART_DESATIVADO | NUMBER(18,6) | Percentual de ICMS na UF Destino | OPERACIONAL | — |
| VLFCPPART | NUMBER(22,10) | Valor do FUNCEP | OPERACIONAL | — |
| VLICMSPART | NUMBER(22,10) | Valor de ICMS de partilha (valor que deverá ser utilizado para acrescer o valor do produto) | OPERACIONAL | — |
| VLACRESPART_DESATIVADO | NUMBER(18,6) | Valor a ser acrescido ao Preço s/imposto(Valor ICMS + ValorFuncep) | OPERACIONAL | — |
| VLBASEPARTDEST | NUMBER(22,10) | Valor da base de calculo na Uf de destino | OPERACIONAL | — |
| ALIQFCP | NUMBER(18,6) | Aliquota de FCP (fundo de combate a pobreza) | OPERACIONAL | — |
| ALIQINTERNADEST | NUMBER(18,6) | Aliquota de ICMS interna na UF de destino | OPERACIONAL | — |
| VLICMSPARTDEST | NUMBER(22,10) | Valor do ICMS Interestadual para a UF Destino | OPERACIONAL | — |
| PERCPROVPART | NUMBER(5,2) | Percentual provisório de partilha de ICMS | OPERACIONAL | — |
| VLICMSDIFALIQPART | NUMBER(26,10) | Valor de ICMS do diferencial de aliquota da partilha de ICMS | OPERACIONAL | — |
| PERCBASEREDPART | NUMBER(5,2) | Redução aplicada na base de Partilha na nota | OPERACIONAL | — |
| VLPISRETORGPUB | NUMBER(18,6) | Valor do PIS que será retido pelo orgão publico | OPERACIONAL | — |
| VLCOFINSRETORGPUB | NUMBER(18,6) | Valor do Cofins que será retido pelo orgão publico | OPERACIONAL | — |
| VLIRPJRETORGPUB | NUMBER(18,6) | Valor do IRPJ que será retido pelo orgão publico | OPERACIONAL | — |
| VLCSLLRETORGPUB | NUMBER(18,6) | Valor do CSLL que será retido pelo orgão publico | OPERACIONAL | — |
| VLICMSPARTREM | NUMBER(22,10) | Valor do ICMS de partilha para UF remetente | OPERACIONAL | — |
| ALIQINTERORIGPART | NUMBER(18,6) | Valor de ICMS da UF de origem | OPERACIONAL | — |
| VLRETENCAO | NUMBER(18,6) | Valor total da retenção para os impostos do sped Reinf | OPERACIONAL | — |
| VLRETENCAOSUBCONTRATADA | NUMBER(18,6) | Valor da retenção da subcontratada | OPERACIONAL | — |
| CNPJSUBCONTRATADA | NUMBER(18,0) | CNPJ da subcontratada para o servico | OPERACIONAL | — |
| NOTASUBCONTRATADA | NUMBER(18,0) | Nota para o servico da empresa subcontratada | OPERACIONAL | — |
| SERIENOTASUBCONTRATADA | NUMBER(18,0) | Serie da nota da subcontratada | OPERACIONAL | — |
| TEMPOSERVICO | NUMBER(18,0) | Tempo adicional do servico cadastrado | OPERACIONAL | — |
| NUMITEMPED | NUMBER(18,6) | Número de sequencia de item do pedido do cliente | OPERACIONAL | — |
| VLIPIPTABELA | NUMBER(18,6) | Valor de IPI relativo ao preço de tabela | OPERACIONAL | — |
| VLIPIPBASERCA | NUMBER(18,6) | Valor de IPI relativo ao preço base RCA | OPERACIONAL | — |
| STPTABELA | NUMBER(18,6) | Valor de ST relativo ao preço de tabela | OPERACIONAL | — |
| STPBASERCA | NUMBER(18,6) | Valor de ST relativo ao preço base RCA | OPERACIONAL | — |
| VLICMSPARTPTABELA | NUMBER(18,6) | Valor ICMS Partilha relativo ao preço de tabela | OPERACIONAL | — |
| VLICMSPARTPBASERCA | NUMBER(18,6) | Valor ICMS Partilha relativo ao preço base RCA | OPERACIONAL | — |
| PERDESCCUSTO | NUMBER(8,4) | Percentual de desconto do custo | OPERACIONAL | — |
| CFOPORIG | NUMBER(8,0) | Cód. Fiscal original da nota | OPERACIONAL | — |
| MODBCST | NUMBER(1,0) | Modalidade da base st nota fiscal | OPERACIONAL | — |
| MODBCSTGUIA | NUMBER(1,0) | Modalidade da base st guia | OPERACIONAL | — |
| PRECOFAB | NUMBER(18,6) | Preço de Fábrica do produto | OPERACIONAL | — |
| VLIPIDEVFORNEC | NUMBER(18,6) | Valor IPI Devolução fornecedor | OPERACIONAL | — |
| BNFNAOCALCULAICMS | VARCHAR2(1) | Flag da rotina 514 | OPERACIONAL | — |
| FATORENT | NUMBER(27,15) | Fator usado na entrada de mercadoria | OPERACIONAL | — |
| MULTIMPLOUNIDADEMASTER | VARCHAR2(1) | Representa se a quantidade digitada é ou não multiplo da unidade master | OPERACIONAL | — |
| PESOLIQDI | NUMBER(12,6) | Peso Líquido calculo rateiro Importação | OPERACIONAL | — |
| QT_ENTRADAMANIF | NUMBER(20,8) | Quantidade de entrada que ficou no caminhão | OPERACIONAL | — |
| VLBASEPART | NUMBER(18,6) | Valor da base de calculo na Uf de destino | OPERACIONAL | — |
| ALIQFCPPART | NUMBER(18,6) | Percentual do FUNCEP | OPERACIONAL | — |
| ALIQICMSPART | NUMBER(18,6) | Percentual de ICMS na UF Destino | OPERACIONAL | — |
| VLACRESPART | NUMBER(18,6) | Valor a ser acrescido ao Preço s/imposto(Valor ICMS + ValorFuncep) | OPERACIONAL | — |
| NUMSEQORIG | NUMBER(20,0) | Numero de sequencia do pedido original para vendas do autosserviço. | OPERACIONAL | — |
| PERCIPIDEVFORNEC | NUMBER(12,4) | Percentual de IPI devolução fornecedor | OPERACIONAL | — |
| VLBASEIPIDEVFORNEC | NUMBER(18,6) | Valor base IPI Devolução Fornecedor | OPERACIONAL | — |
| MOSTRARITENSNAEMBMASTER | VARCHAR2(2) | Resultado do parametro 2494 - Mostrar Item Apenas na Embalagem Master | OPERACIONAL | — |
| FATORCONVEMB | NUMBER(18,6) | Fator de conversão da embalagem | OPERACIONAL | — |
| UNIDADEEMB | VARCHAR2(2) | Unidade da embalagem | OPERACIONAL | — |
| BASEIMPORTACAO | NUMBER(18,6) | Base do imposto de importação | OPERACIONAL | — |
| VLBASEST | NUMBER(18,6) | Valor da Base de ST, que será informada quando o ST for agregado ao valor de outras despesas | OPERACIONAL | — |
| IVA | NUMBER(18,6) | Valor do IVA, que será informada quando o ST for agregado ao valor de outras despesas | OPERACIONAL | — |
| ALIQ1 | NUMBER(18,6) | Valor da Alíquota1, que será informada quando o ST for agregado ao valor de outras despesas | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Valor do ST, para quando o ST for agregado ao valor de outras despesas. | OPERACIONAL | — |
| VLICMS_MANUAL | NUMBER(18,6) | Base de ICMS informado manualmente em uma NF | OPERACIONAL | — |
| VLDESCONTONF | NUMBER(18,6) | Valor do desconto que será apresentado no DANFe | OPERACIONAL | — |
| BASEICMS_MANIF | NUMBER(18,6) | Base de ICMS que será destacada na NF Manifesto | OPERACIONAL | — |
| PERCICM_MANIF | NUMBER(18,6) | Percentual de ICMS da NF de devolução de manifesto | OPERACIONAL | — |
| VLICMS_MANIF | NUMBER(18,6) | Valor de ICMS na devolução de NF Manifesto | OPERACIONAL | — |
| VERSAOSERVICOPARTILHA | VARCHAR2(10) | Versão do serviço de cálculo do ICMS Partilha | OPERACIONAL | — |
| PATCHSERVICOPARTILHA | NUMBER(4,0) | Patch do serviço de cálculo do ICMS Partilha | OPERACIONAL | — |
| NUMSEQENT | NUMBER(5,0) | Sequência de digitação do item no XML ou entrada. | OPERACIONAL | — |
| BASEICMSIMPORIG | NUMBER(18,6) | Base ICMS Original da Importação | OPERACIONAL | — |
| PERCICMSIMPORIG | NUMBER(12,4) | Percentual original da Importação | OPERACIONAL | — |
| VLICMSMPORIG | NUMBER(18,6) | Valor original da Importação | OPERACIONAL | — |
| VLIMPPRODUTORURAL | NUMBER(18,6) | Valor imposto Produtor Rural | OPERACIONAL | — |
| PERCOUTROSCUSTOSCONT | NUMBER(12,4) | Percentual de outros custos contabil | OPERACIONAL | — |
| VLOUTROSCUSTOSCONT | NUMBER(18,6) | Valor de outros custos contabil | OPERACIONAL | — |
| PERCOUTROSCUSTOSCUSTOCONT | NUMBER(12,4) | Percentual de outros custos custo contabil | OPERACIONAL | — |
| VLOUTROSCUSTOSCUSTOCONT | NUMBER(18,6) | Valor de outros custos custo contabil | OPERACIONAL | — |
| QTMINATACVENDA | NUMBER(18,6) | Qt. Min de Atacado do produto durante a venda | OPERACIONAL | — |
| TIPODESCATACVENDA | VARCHAR2(1) | Tipo de desconto de atacado utilizado na venda | OPERACIONAL | — |
| VLBASEPISCOFINSNFSERVICO | NUMBER(18,6) | Base PIS/COFINS NF Serviço | OPERACIONAL | — |
| PERPISNFSERVICO | NUMBER(12,4) | Alíquota de PIS NF Serviço | OPERACIONAL | — |
| VLCREDPISNFSERVICO | NUMBER(18,6) | Valor crédito PIS NF Serviço | OPERACIONAL | — |
| PERCOFINSNFSERVICO | NUMBER(12,4) | Alíquota de COFINS NF Serviço | OPERACIONAL | — |
| VLCREDCOFINSNFSERVICO | NUMBER(18,6) | Valor crédito COFINS NF Serviço | OPERACIONAL | — |
| CODSITTRIBPISCOFINSNFSERVICO | NUMBER(3,0) | CST de PIS/COFINS NF Serviço | OPERACIONAL | — |
| PERCNFSERVICO | NUMBER(12,4) | Percentual de NF Serviço por item | OPERACIONAL | — |
| VLNFSERVICO | NUMBER(18,6) | Valor de NF Serviço por item | OPERACIONAL | — |
| VLNFSERVICOPORKG | NUMBER(18,6) | Valor em kilos da NF Serviço por item | OPERACIONAL | — |
| DTPAGCOMISSAO | DATE | Data do Pagamento da Comissão por Item do RCA | OPERACIONAL | — |
| DTPAGCOMISSAOOP | DATE | Data do Pagamento da Comissão por Item do Operador | OPERACIONAL | — |
| CODUSURPGCOMISSAO | NUMBER(8,0) | Usuário que gerou o Pagamento da Comissão por Item do RCA | OPERACIONAL | — |
| CODUSURPGCOMISSAOOP | NUMBER(8,0) | Usuário que gerou o Pagamento da Comissão por Item do Operador | OPERACIONAL | — |
| PESOBRUTOFRETE | NUMBER(18,6) | Peso bruto do frete FOB | OPERACIONAL | — |
| ESFERAPUBLICA | VARCHAR2(1) | ESFERA PUBLICA DO CLIENTE (FEDERAL, ESTADUAL, MUNICIPAL) | OPERACIONAL | — |
| PRODIMPORTADOPEPS | VARCHAR2(1) | Produto Importado PEPS | OPERACIONAL | — |
| NUMTRANSENTPEPS | NUMBER(10,0) | Transação de Entrada PEPS | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Indica o código do SUPERVISOR | OPERACIONAL | — |
| PERCIVA2 | NUMBER(12,4) | Alíquota de ST Outorgado | OPERACIONAL | — |
| VLSTOUTORGADO | NUMBER(18,6) | Valor de ST Outorgado | OPERACIONAL | — |
| MOVEST | VARCHAR2(1) | Define se a movimentação irá movimentar ou não o estoque. | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Campo referente ao código do comprador | OPERACIONAL | — |
| APLICAMVABASEICMS | VARCHAR2(1) | Define se irá aplicou o MVA do ST na base de ICMS | OPERACIONAL | — |
| PERCICMSDESONERACAO | NUMBER(12,4) | Percentual de ICMS Desoneração | OPERACIONAL | — |
| ESTCOMISSAORCA | VARCHAR2(1) | Indica se o item tem estorno de comissão ou não. | OPERACIONAL | — |
| VLBASEFCPICMS | NUMBER(18,6) | Valor da base de calculo do Fundo de Combate a Pobreza | OPERACIONAL | — |
| VLBASEFCPST | NUMBER(18,6) | Valor de base de calculo do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLBCFCPSTRET | NUMBER(18,6) | Valor da base de calculo do FCP retido anteriormente por ST | OPERACIONAL | — |
| PERFCPSTRET | NUMBER(12,4) | Percentual do FCP retido anteriormente por Substituição Tributaria | OPERACIONAL | — |
| VLFCPSTRET | NUMBER(18,6) | Valor do FCP retido por Substituição Tributária | OPERACIONAL | — |
| PERFCPSN | NUMBER(12,4) | Aliquota aplicável de cálculo do crédito(SIMPLES NACIONAL) | OPERACIONAL | — |
| VLCREDFCPICMSSN | NUMBER(18,6) | Valor crédito do ICMS que pode ser aproveitado nos termos do art. 23 da LC 123 (SIMPLES NACIONAL) | OPERACIONAL | — |
| NUMCHAVEEXP | VARCHAR2(44) | Número da Chave de acesso da Nfe recebida para exportação | OPERACIONAL | — |
| NUMREGEXP | NUMBER(12,0) | Número do registro de Exportação | OPERACIONAL | — |
| QTDERRUBADAPARCIAL | NUMBER(20,6) | Define a quantidade parcial da derrubada de carga | OPERACIONAL | — |
| CODMOVINSERVIVEL | NUMBER(8,0) | Codigo da movimentação do inservivel | OPERACIONAL | — |
| MODALIDADEBASESTFONTE | NUMBER(4,0) | Modalidade da Base de Cálculo do ST Fonte | OPERACIONAL | — |
| CODBENEFICIOFISCAL | VARCHAR2(10) | Código do beneficio fiscal utilizado na UF | OPERACIONAL | — |
| INDESCALARELEVANTE | VARCHAR2(1) | Indicador de escala relevante - 'S' ou 'N' | OPERACIONAL | — |
| CODAGREGACAO | VARCHAR2(20) | Código de agregação do produto | OPERACIONAL | — |
| CNPJFABRICANTE | VARCHAR2(18) | CNPJ do fabricante da mercadoria | OPERACIONAL | — |
| FABRICANTE | VARCHAR2(60) | Razão social do fabricante | OPERACIONAL | — |
| UNIDADETRIBEX | VARCHAR2(6) | Unidade tributável exterior | OPERACIONAL | — |
| FATORCONVTRIBEX | NUMBER(12,6) | Fator de conversão do exterior a ser utilizado na NF-e | OPERACIONAL | — |
| DESCANP | VARCHAR2(95) | Descrição do produto conforme ANP | OPERACIONAL | — |
| CODOFERTA | NUMBER(6,0) | Código da oferta programada utilizado na venda. | OPERACIONAL | — |
| CAGREG | VARCHAR2(20) | Chave para rastreio de lote | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| CODBENEFICIONOTA | VARCHAR2(10) | Armazena o código de benefício fiscal que veio na nota (xml) | OPERACIONAL | — |
| TIPOENTREGA | VARCHAR2(2) | TIPO DE ENTREGA DO ITEM | OPERACIONAL | — |
| VLSTOUTRASDESP | NUMBER(18,6) | Valor do ST calculado na venda triangular | OPERACIONAL | — |
| NUMSEQPEDAGRUPADO | VARCHAR2(50) | Sequência de itens agrupados | OPERACIONAL | — |
| QTSOBRA | NUMBER(18,6) | Quantidade sobra de matéria prima | OPERACIONAL | — |
| VLMATERIAPRIMA | NUMBER(18,6) | Valor da composição da matéria prima | OPERACIONAL | — |
| QTRETORNOTV13 | NUMBER(20,6) | Gravar neste campo a quantidade do saldo que não teve geração de TV14 (pcest.qttransitotv13), para a pkg de estoque saber quantos deverá movimentar o estoque. | OPERACIONAL | — |
| CODPOLITICADESC | NUMBER(10,0) | Código da Política de Desconto Financeiro | OPERACIONAL | — |
| UTILIZOUMOTORCALCULO | VARCHAR2(1) | Indica se o produto teve o seu cálculo de impostos feitos pelo motor de cálculo | OPERACIONAL | — |
| PGLP | NUMBER(7,4) | Sem descrição | OPERACIONAL | — |
| PGNN | NUMBER(7,4) | Sem descrição | OPERACIONAL | — |
| PGNI | NUMBER(7,4) | Sem descrição | OPERACIONAL | — |
| VPART | NUMBER(23,10) | Deve ser informado neste campo o valor por quilograma sem ICMS. | OPERACIONAL | — |
| STATUSPREDEVOLUCAO | VARCHAR2(2) | Status da pré-devolução | OPERACIONAL | — |
| VLTAXAPRAZOMEDCMV | NUMBER(18,6) | Valor da Taxa de Prazo no CMV | OPERACIONAL | — |
| PARTICIPACOMISSGARANTIDA | VARCHAR2(1) | Participa da Comissão Garantida | OPERACIONAL | — |
| PERCOMREGIAOMED | NUMBER(8,4) | Perc. Comissão Região Medicamento | OPERACIONAL | — |
| PERCOMREGIAOMED2 | NUMBER(8,4) | Perc. Comissão Região Med. RCA 2 | OPERACIONAL | — |
| PERCTAXAPRAZOMEDCMV | NUMBER(18,6) | Perc. Taxa Prazo CMV Medicamento | OPERACIONAL | — |
| PRECOMAXCONSUMLICITTAB | NUMBER(18,6) | Preço Máx. Consumidor Licitação | OPERACIONAL | — |
| QTDEDOACAOPEDLICIT | NUMBER(20,6) | Quantidade Doação Licitação | OPERACIONAL | — |
| QTPEDLICIT | NUMBER(20,6) | Quantidade Pedido Licitação | OPERACIONAL | — |
| REGIMEESPISENSTFONTE | VARCHAR2(1) | Regime Especial Isenção ST Fonte | OPERACIONAL | — |
| STREPASSEBCRMED | NUMBER(18,6) | Valor do ST Destacado como BCR | OPERACIONAL | — |
| TIPOCONVERSAOPEDLICIT | NUMBER(2,0) | Tipo de Conversão de Licitação | OPERACIONAL | — |
| TIPOMEDICAMENTO | VARCHAR2(1) | Tipo de Medicamento | OPERACIONAL | — |
| UNIDADECONVERSAOPEDLICIT | VARCHAR2(2) | Unidade Produto para Conversão Licitação | OPERACIONAL | — |
| VLDESCBOLETOCMV | NUMBER(18,6) | Valor Desconto Financeiro no CMV | OPERACIONAL | — |
| ANVISANUMREGMED | VARCHAR2(20) | Número Registro ANVISA | OPERACIONAL | — |
| CLASSEVENDA | VARCHAR2(1) | Classe de Venda do Produto | OPERACIONAL | — |
| CODCONFIGFUNCEPMED | NUMBER(4,0) | Cód. Configuração FUNCEP Medicamento | OPERACIONAL | — |
| CODEDITAL | NUMBER(9,0) | Código do Edital | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Código da Promoção Medicamento | OPERACIONAL | — |
| CODUSUR2 | NUMBER(4,0) | Código do RCA 2 | OPERACIONAL | — |
| FATORCONVERSAOPEDLICIT | NUMBER(30,16) | Fator Conversão Licitação | OPERACIONAL | — |
| INICIOINTERVALODESCQUANT | NUMBER(10,4) | Inicio Intervalo Desconto por Qtde | OPERACIONAL | — |
| LOTECONTRATO | VARCHAR2(10) | Lote do Contrato do Edital | OPERACIONAL | — |
| MIXACORDOPARCERIA | VARCHAR2(1) | Mix Participante Acordo Parceria | OPERACIONAL | — |
| NUMEMPENHO | VARCHAR2(20) | Número Empenho Edital | OPERACIONAL | — |
| NUMTRANSPEPS | NUMBER(10,0) | Número Transação Entrada PEPS | OPERACIONAL | — |
| OBSERVACAOCOMERCIALMED | VARCHAR2(20) | Observação Comercial NF Medicamento | OPERACIONAL | — |
| USAMAIORVALORPARACALCULOICMS | VARCHAR2(1) | Usa maior valor para calculo do ICMS (Pauta de ICMS e preço de compra) | OPERACIONAL | — |
| QTINDUSTRIA | NUMBER(20,6) | Estoque indústira na movimentação de entrada, saída e cancelamento | OPERACIONAL | — |
| OBSDEVOLUCAO | VARCHAR2(100) | Observação sobre o item que esta sendo devolvido | OPERACIONAL | — |
| CUSTOREALLIQ | NUMBER(18,6) | Custo real médio sem acréscimo | OPERACIONAL | — |
| CUSTOREALLIQANT | NUMBER(18,6) | Custo real médio sem acréscimo anterior | OPERACIONAL | — |
| CUSTOULTENTLIQ | NUMBER(18,6) | Custo da última entrada real sem acréscimo | OPERACIONAL | — |
| CUSTOULTENTLIQANT | NUMBER(18,6) | Custo da última entrada real sem acréscimo anterior | OPERACIONAL | — |
| CODCONTACONTSPED | VARCHAR2(255) | Código da conta contábil que será utilizada no sped | OPERACIONAL | — |
| DATACONSOLIDACAOPREFAT | DATE | Data consolidação Pré-Faturamento | OPERACIONAL | — |
| USABASESTNOFCP | VARCHAR2(1) | Base FCP ST - Considera base do ST | OPERACIONAL | — |
| PERCREDBASEEFET | NUMBER(8,4) | Percentual de redução de base de calculo efetiva | OPERACIONAL | — |
| VLBASEEFET | NUMBER(18,6) | Valor da base de calculo efetiva | OPERACIONAL | — |
| PERCICMSEFET | NUMBER(8,4) | Percentual do ICMS efetivo | OPERACIONAL | — |
| VLICMSEFET | NUMBER(18,6) | Valor do ICMS efetivo | OPERACIONAL | — |
| GUID_JSON_DEV | VARCHAR2(37) | GUID do JSON do serviço de custo para devolução | OPERACIONAL | — |
| PAUTAICMSFRETEFOB | NUMBER(18,6) | Valor de pauta do ICMS | OPERACIONAL | — |
| CUSTOREALEST | NUMBER(22,6) | Correção da rotina que não estava estornando as quantidades quando era estorno da avaria.Custo real estoque | OPERACIONAL | — |
| NUMTRANSULTENTETANT | NUMBER(10,0) | Transação de entrada de transferência | OPERACIONAL | — |
| NUMTRANSULTENTEDANT | NUMBER(10,0) | Transação de entrada de devolução | OPERACIONAL | — |
| VLSERVPRODUCAO | NUMBER(18,6) | Valor do serviço para produzir um item | OPERACIONAL | — |
| VLSERVPRODUCAOICMS | NUMBER(18,6) | Valor do icms para produzir um item | OPERACIONAL | — |
| VLSERVPRODUCAOCREDPIS | NUMBER(18,6) | Valor do pis para produzir um item | OPERACIONAL | — |
| VLSERVPRODUCAOCREDCOFINS | NUMBER(18,6) | Valor do cofins para produzir um item | OPERACIONAL | — |
| CUSTOREPCANC | NUMBER(18,6) | Custo médio de reposição de cancelamento | OPERACIONAL | — |
| CUSTOREALCANC | NUMBER(18,6) | Custo médio real de cancelamento | OPERACIONAL | — |
| CUSTOREALSEMSTCANC | NUMBER(18,6) | Custo médio real sem st de cancelamento | OPERACIONAL | — |
| CUSTOFINCANC | NUMBER(18,6) | Custo médio financeiro de cancelamento | OPERACIONAL | — |
| CUSTOFINSEMSTCANC | NUMBER(18,6) | Custo médio financeiro sem st de cancelamento | OPERACIONAL | — |
| CUSTOCONTCANC | NUMBER(18,6) | Custo médio contabil de cancelamento | OPERACIONAL | — |
| CUSTOREPANTCANC | NUMBER(18,6) | Custo médio de resposição anterior ao cancelamento | OPERACIONAL | — |
| CUSTOREALANTCANC | NUMBER(18,6) | Custo médio real anterior ao cancelamento | OPERACIONAL | — |
| CUSTOREALSEMSTANTCANC | NUMBER(18,6) | Custo médio real sem st anterior ao cancelamento | OPERACIONAL | — |
| CUSTOFINANTCANC | NUMBER(18,6) | Custo médio financeiro anterior ao cancelamento | OPERACIONAL | — |
| CUSTOFINSEMSTANTCANC | NUMBER(18,6) | Custo médio financeiro sem st anterior ao cancelamento | OPERACIONAL | — |
| CUSTOCONTANTCANC | NUMBER(18,6) | Custo médio contabil anterior ao cancelamento | OPERACIONAL | — |
| VLDESPFIN | NUMBER(18,6) | Valor da despesa financeira | OPERACIONAL | — |
| GUID_JSON | VARCHAR2(37) | Identificar único Json para o registro | OPERACIONAL | — |
| AGREGARICMSNOVLTRANSF | VARCHAR2(1) | Agregar o ICMS ao valor da transferência | OPERACIONAL | — |
| VLPAUTABCR | NUMBER(18,6) | Valor pauta do ST BCR | OPERACIONAL | — |
| VLADICIONALBCSTBCR | NUMBER(18,6) | Valor adicional base de cálc. ST BCR | OPERACIONAL | — |
| REDBASEIVABCR | NUMBER(18,6) | Redução da Base de IVA BCR | OPERACIONAL | — |
| REDBASEALIQEXTBCR | NUMBER(18,6) | Redução alíq. Externa BCR | OPERACIONAL | — |
| PERCIVABCR | NUMBER(10,2) | Percentual IVA BCR | OPERACIONAL | — |
| PERCICMSFRETEFOBSTBCR | NUMBER(12,4) | Percentual ICMS Frete FOB ST BCR | OPERACIONAL | — |
| PERCALIQINTBCR | NUMBER(12,4) | Percentual alíq. Interna BCR | OPERACIONAL | — |
| PERCALIQEXTBCR | NUMBER(12,4) | Percentual alíq. Externa BCR | OPERACIONAL | — |
| PERICMBCR | NUMBER(12,4) | Percentual ICMS BCR | OPERACIONAL | — |
| VLBASEIPIECF | NUMBER(18,6) | Valor Base IPI | OPERACIONAL | — |
| PERCIPIECF | NUMBER(18,6) | Percentual IPI | OPERACIONAL | — |
| VLIPIECF | NUMBER(18,6) | Valor IPI | OPERACIONAL | — |
| BASESTTRANSFCD | NUMBER(18,6) | Base do ST utilizado na transferência do CD Virtual | OPERACIONAL | — |
| VLSTTRANSFCD | NUMBER(18,6) | Valor do ST utilizado na transferência do CD Virtual | OPERACIONAL | — |
| BASEICMSTRANSFCD | NUMBER(18,6) | Base do ICMS utilizado na transferência do CD Virtual | OPERACIONAL | — |
| VLICMSTRANSFCD | NUMBER(18,6) | Valor do ICMS utilizado na transferência do CD Virtual | OPERACIONAL | — |
| CODSERVISS | VARCHAR2(4) | Código Serviço ISS | OPERACIONAL | — |
| VLCREDICMSBKP | NUMBER(18,6) | Valor do crédito de ICMS | OPERACIONAL | — |
| PERCREDICMSBKP | NUMBER(12,4) | Percentual do crédito de ICMS | OPERACIONAL | — |
| NUMTRANSULTENTSTANT | NUMBER(16,0) | Transação da última entrada com ST Retido | OPERACIONAL | — |
| ALIQICMS1RET | NUMBER(12,4) | Aliquota de ICMS 1 retido | OPERACIONAL | — |
| NUMVERBACAMPANHA | NUMBER(8,0) | Nr. da verba atribuída a campanha. | OPERACIONAL | — |
| PERCCUSTFORNEC | NUMBER(12,4) | Percentual custeado pelo fornecedor. | OPERACIONAL | — |
| VLCUSTFORNEC | NUMBER(18,6) | Valor unitário custeado pelo fornecedor. | OPERACIONAL | — |
| CODPRECOCESTA | NUMBER(22,0) | Código do preço fixo da cesta básica. | OPERACIONAL | — |
| ESTBONIFIC | VARCHAR2(1) | ESTOQUE BONIFICADO | OPERACIONAL | — |
| PERCREDBASCALPC | NUMBER(12,4) | Perc. de red. base de cálculo PIS/COFINS | OPERACIONAL | — |
| DESCRICAONFE | VARCHAR2(120) | Descrição do produto na NFE | OPERACIONAL | — |
| CODMOTISENCAOANVISA | VARCHAR2(255) | Informação de código de isenção para registro da Anvisa | OPERACIONAL | — |
| DESCPRODNFE | VARCHAR2(120) | Descrição do Produto conforme NFe | OPERACIONAL | — |
| USAICMSDESONERACAO | VARCHAR2(1) | Indica se o ICMS desonerado será aproveitado na nota | OPERACIONAL | — |
| CONSIDERACREDSTFCPBCRCUSTOCONT | VARCHAR2(1) | Considera Crédito ST e FCP BCR custo contábil | OPERACIONAL | — |
| CONSIDERACREDSTFCPBCRCUSTOGER | VARCHAR2(1) | Considera Crédito ST e FCP BCR custo gerencial | OPERACIONAL | — |
| CONSIDERACREDICMSBCRCUSTOCONT | VARCHAR2(1) | Considera Crédito ICMS BCR custo contábil | OPERACIONAL | — |
| CONSIDERACREDICMSBCRCUSTOGER | VARCHAR2(1) | Considera Crédito ICMS BCR custo gerencial | OPERACIONAL | — |
| VLICMSBCRANT | NUMBER(18,6) | Valor de ICMS Substituto anterior. | OPERACIONAL | — |
| BASEICMSBCRANT | NUMBER(18,6) | Base de ICMS Substituto anterior. | OPERACIONAL | — |
| PERMITECREDITOPRESUMIDO | CHAR(1) | Identifica os produtos que podem calcular o crédito presumido. | OPERACIONAL | — |
| CODFABRICA | VARCHAR2(30) | Código de fábrica do produto | OPERACIONAL | — |
| UNIDADECOMERCIAL | VARCHAR2(6) | Unidade comercial do produto | OPERACIONAL | — |
| ALIQICMSFECPSTGUIA | NUMBER(12,4) | Alíquota de FECP ST Guia | OPERACIONAL | — |
| VLFECPSTGUIA | NUMBER(18,6) | Valor do FECP ST Guia | OPERACIONAL | — |
| VLBASEFCPSTGUIA | NUMBER(18,6) | Base do FECP ST Guia | OPERACIONAL | — |
| NUMTRANSENTULTENTBNFANT | NUMBER(12,0) | Transação bonificada anterior a entrada bonificada | OPERACIONAL | — |
| EXCLUIRICMSBASEPISCOFINS | VARCHAR2(1) | Exclusão do icms da base do Pis/Cofins | OPERACIONAL | — |
| VLPISEXIGIBSUSPENSA | NUMBER(18,6) | Valor PIS exigibilidade suspensa (Valor Inteiro sem deduzir ICMS) | OPERACIONAL | — |
| VLCOFINSEXIGIBSUSPENSA | NUMBER(18,6) | Valor da COFINS exigibilidade suspensa  (Valor Inteiro sem deduzir ICMS) | OPERACIONAL | — |
| VLBASEPISCOFINSEXIGIBSUSP | NUMBER(18,6) | Valor Base PIS/COFINS Exigibilidade suspensa (Valor Inteiro sem deduzir ICMS) | OPERACIONAL | — |
| NATUREZARECEITA | VARCHAR2(30) | Determina o código de natureza da receita | OPERACIONAL | — |
| FATORCALCULADOXML | NUMBER(18,9) | Fator calculado no XML | OPERACIONAL | — |
| GERABONUS | VARCHAR2(1) | Indica se irá gerar bônus para produto tintométrico | OPERACIONAL | — |
| VLDESCCOMERCIALICMISENCAO | NUMBER(18,6) | Valor Desc. Isenção ICM destaque Comercial | OPERACIONAL | — |
| USABASEREDICMSPRESUMIDO | VARCHAR2(1) | Utilizar Base Reduzida para Crédito Presumido | OPERACIONAL | — |
| CODEXCECAOPISCOFINS | NUMBER(6,0) | CODIGO DA EXCEÇÃO DE PIS/COFINS | OPERACIONAL | — |
| PRODUSAEXCECAOPISCOFINS | VARCHAR2(2) | SE O PRODUTO USOU EXCEÇÃO DE DE PIS/COFINS NA ENTRADA | OPERACIONAL | — |
| NAOPERSISTEIVAPCMOV | VARCHAR2(1) | Indica se sistema irá gravar o campo iva na pocmov se for ST FONTE | OPERACIONAL | — |
| NITEMXML | NUMBER(38,0) | Sem descrição | OPERACIONAL | — |
| PERCBASEREDSTFONTEORIGINAL | NUMBER(8,4) | Perc. Base Red. St. Fonte Original | OPERACIONAL | — |
| VLDESCCMVPROMOCAOMED | NUMBER(18,6) | Vl. Verba Fornec. Promocao | OPERACIONAL | — |
| VLFECPTRANSFCD | NUMBER(18,6) | Valor do FECP utilizado na transferência do CD Virtual | OPERACIONAL | — |
| PERCFECPTRANSFCD | NUMBER(18,6) | Percentual do FECP utilizado na transferência do CD Virtual | OPERACIONAL | — |
| BASEFECPTRANSFCD | NUMBER(18,6) | Base do FECP utilizado na transferência do CD Virtual | OPERACIONAL | — |
| VLFUNCEPTRANSFCD | NUMBER(20,8) | Valor do FECP ICMS utilizado na transferência do CD Virtual | OPERACIONAL | — |
| PERCFUNCEPTRANSFCD | NUMBER(8,4) | Percentual do FECP ICMS utilizado na transferência do CD Virtual | OPERACIONAL | — |
| BASEFUNCEPTRANSFCD | NUMBER(18,6) | Base do FECP ICMS utilizado na transferência do CD Virtual | OPERACIONAL | — |
| BCSTRETANTERIOR | NUMBER(18,6) | Base de calculo do ST recolhido anteriormente | OPERACIONAL | — |
| VLICMSSUBSTITUTOANTERIOR | NUMBER(18,6) | Valor do ICMS substituto recolhido anteriormente | OPERACIONAL | — |
| VLICMSSTRETANTERIOR | NUMBER(18,6) | Valor do ST recolhido anteriormente | OPERACIONAL | — |
| DESTACICMSSTANTERIOR | VARCHAR2(1) | Destacar o ICMS ST recolhido anteriormente em tags proprias | OPERACIONAL | — |
| XML_QCOM | NUMBER(18,6) | Quantidade comercial no XML | OPERACIONAL | — |
| XML_QTRIB | NUMBER(18,6) | Quantidade tributada do XML | OPERACIONAL | — |
| RATEAR_FRETE | VARCHAR2(1) | Indicar se houve o rateio de frete na inclusão do registro; | OPERACIONAL | — |
| NUMLOTEFORNEC | VARCHAR2(20) | Numero do lote no fornecedor | OPERACIONAL | — |
| USAPMPFBASEST | VARCHAR2(1) | Usa Preço Máximo Pessoa Física como Base de ST | OPERACIONAL | — |
| USAPFABBASEST | VARCHAR2(1) | Usa Preço de Fábrica como Base de ST | OPERACIONAL | — |
| PERCREDPMPF | NUMBER(12,4) | Alíquota de redução do Preço Máximo Pessoa Física | OPERACIONAL | — |
| PERCREDPFAB | NUMBER(12,4) | Alíquota de redução do Preço de Fábrica | OPERACIONAL | — |
| PMPFMEDICAMENTO | NUMBER(18,6) | Preço Máximo Pessoa Física | OPERACIONAL | — |
| PRECOFABRICA | NUMBER(18,6) | Preço de Fábrica | OPERACIONAL | — |
| SOMARVALORDIFBCICMS | VARCHAR2(1) | Somar Valor Diferido a BC ICMS | OPERACIONAL | — |
| CALCULAPISCOFINSCOMIPI | VARCHAR2(1) | Considera IPI para cálculo PIS/COFINS | OPERACIONAL | — |
| EXCLUIRDIFALBASEPISCOFINS | VARCHAR2(1) | Campo responsável por definir a exclusão do DIFAL da base do pis/cofins conforme tributação | OPERACIONAL | — |
| VLFCPDIF | NUMBER(20,8) | Valor FCP diferido | OPERACIONAL | — |
| VICMSSTDESON | NUMBER(18,6) | Valor do icms st desonerado | OPERACIONAL | — |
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
| VICMSMONORET | NUMBER(23,10) | Valor do ICMS retido anteriormente | OPERACIONAL | — |
| CODBENEFICIOFISCALCOMPLE | VARCHAR2(100) | Código de beneficio fiscal complementar | OPERACIONAL | — |
| CUSTOULTENTFISCAL | NUMBER(18,6) | Custo Ultima Entrada Fiscal | OPERACIONAL | — |
| CUSTOFISCAL | NUMBER(18,6) | Custo Medio Fiscal | OPERACIONAL | — |
| USAMAIORVALORPARACALCULOIPI | VARCHAR2(1) | Considera maior entre Preço Líquido e Pauta IPI/Valor IPI | OPERACIONAL | — |
| CUSTOFISCALANT | NUMBER(18,6) | Custo Fiscal Anterior | OPERACIONAL | — |
| CUSTOFISCALANTCANC | NUMBER(18,6) | Custo Fiscal Anterior ao Cancelamento | OPERACIONAL | — |
| CUSTOFISCALCANC | NUMBER(18,6) | Custo Fiscal do Cancelamento | OPERACIONAL | — |
| VLIISUSPENSOULTENT_ANT | NUMBER(18,6) | Valor II Suspenso de Ultima Entrada Anterior | OPERACIONAL | — |
| VLIPISUSPENSOULTENT_ANT | NUMBER(18,6) | Valor de IPI Suspenso de Ultima Entrada Anterior | OPERACIONAL | — |
| PLIQULTENT | NUMBER(18,6) | Preço de compra da última entrada. | OPERACIONAL | — |
| PLIQULTENTANT | NUMBER(18,6) | Preço de compra da entrada anterior. | OPERACIONAL | — |
| SOMACREDCUSTOICMSVLUTENT | VARCHAR2(1) | Somar CredCusto ICMS ao vlultent em nota de importação 3010 | OPERACIONAL | — |
| INDDEDUZDESONERACAO | VARCHAR2(1) | Indica se deduz desoneração do total da nota 0 não 1 sim. | OPERACIONAL | — |
| REGIMEESPECIALBA | VARCHAR2(1) | Regime Especial BA | OPERACIONAL | — |
| REGIMEESPECIALPBMED | VARCHAR2(1) | Regime Especial PB MED. | OPERACIONAL | — |
| QTCONSUMIDA | NUMBER(20,6) | Quantidade consumida do produto acabado | OPERACIONAL | — |
| USAPMPFBASESTMG | VARCHAR2(1) | Usa PMPF Base ST MG | OPERACIONAL | — |
| REPROCESSO | VARCHAR2(1) | Reprocessamento de movimentação interna de produtos | OPERACIONAL | — |
| CCREDPRESUMIDO | VARCHAR2(10) | Código de Benefício Fiscal de Crédito Presumido na UF aplicado ao item | OPERACIONAL | — |
| PERCICMBKPDIFPR | NUMBER(22,4) | Alíquota de ICMS para destaque no XML Diferimento Paraná | OPERACIONAL | — |
| ALIQEFETIVAFEEF | NUMBER(12,4) | ALIQEFETIVAFEEF | OPERACIONAL | — |
| IVAFEEF | NUMBER(12,4) | PERCIVAFEEF | OPERACIONAL | — |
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
| FATORAUTOMATICO | VARCHAR2(1) | Fator automático (rotina 253) | OPERACIONAL | — |
| SITTRIBUTORIG | VARCHAR2(3) | Armazena o CST (Código de Situação Tributária) informado no XML do fornecedor, exatamente como recebido. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| IBANC | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| PRACA | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| CUSTOULTENTFISCALANT | NUMBER(18,6) | Custo Ultima Entrada Fiscal Anterior | OPERACIONAL | — |
| UTILIZAPMPFSTMG | VARCHAR2(1) | Usa PMPF ST MG | OPERACIONAL | — |
| CBENEFRBC | VARCHAR2(10) | Código de Benefício Fiscal RBC | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
