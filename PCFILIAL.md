# 📊 Tabela: PCFILIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | VARCHAR2(2) | Código | CHAVE PRIMÁRIA (PK) | — |
| RAZAOSOCIAL | VARCHAR2(40) | Razão social | OPERACIONAL | — |
| ENDERECO | VARCHAR2(40) | Endereço | OPERACIONAL | — |
| CIDADE | VARCHAR2(30) | Cidade | OPERACIONAL | — |
| UF | VARCHAR2(2) | UF | OPERACIONAL | — |
| CEP | VARCHAR2(11) | CEP | OPERACIONAL | — |
| TELEFONE | VARCHAR2(18) | Telefone | OPERACIONAL | — |
| CGC | VARCHAR2(14) | CNPJ | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código como cliente ¿ Código da filial como cliente | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código como fornecedor ¿ Código da filial como fornecedor | OPERACIONAL | — |
| PROXNUMNOTA | NUMBER(10,0) | Próximo Nº de nota fiscal | OPERACIONAL | — |
| NUMPROXVEND | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| RAZAOTRANSP | VARCHAR2(40) | Razão social | OPERACIONAL | — |
| CGCTRANSP | VARCHAR2(20) | CNPJ | OPERACIONAL | — |
| IETRANSP | VARCHAR2(20) | Inscrição estadual | OPERACIONAL | — |
| ENDTRANSP | VARCHAR2(40) | Endereço | OPERACIONAL | — |
| CIDADETRANSP | VARCHAR2(20) | Cidade | OPERACIONAL | — |
| UFTRANSP | VARCHAR2(2) | UF | OPERACIONAL | — |
| NUMERO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| BAIRRO | VARCHAR2(20) | Bairro | OPERACIONAL | — |
| CONTATO | VARCHAR2(30) | Contato | OPERACIONAL | — |
| IE | VARCHAR2(20) | Inscrição estadual | OPERACIONAL | — |
| TAXA0 | NUMBER(8,4) | Taxa 0 | OPERACIONAL | — |
| TAXA7 | NUMBER(8,4) | Taxa 7 | OPERACIONAL | — |
| TAXA14 | NUMBER(8,4) | Taxa 14 | OPERACIONAL | — |
| TAXA21 | NUMBER(8,4) | Taxa 21 | OPERACIONAL | — |
| TAXA28 | NUMBER(8,4) | Taxa 28 | OPERACIONAL | — |
| TAXA35 | NUMBER(8,4) | Taxa 35 | OPERACIONAL | — |
| TAXA42 | NUMBER(8,4) | Taxa 42 | OPERACIONAL | — |
| CODDOCNF | NUMBER(8,0) | Venda | OPERACIONAL | — |
| CODDOCDEVOL | NUMBER(8,0) | Devolução de cliente | OPERACIONAL | — |
| CODDOCSR | NUMBER(8,0) | Simples remessa | OPERACIONAL | — |
| MENSNF | VARCHAR2(60) | Mensagem NF | OPERACIONAL | — |
| PROXNUMAVERBACAO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| PROXNUMNFDEVCLI | NUMBER(10,0) | Próximo Nº nota dev.cliente | OPERACIONAL | — |
| NUMSEQENTR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMIDF | VARCHAR2(30) | AIDF | OPERACIONAL | — |
| NUMIDFDEVCLI | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| PROXNUMNOTATRANSF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| PROXNUMNOTAD | NUMBER(10,0) | Próximo Nº nota devolução ¿ Campo exclusivo para varejo | OPERACIONAL | — |
| CODFILIALPREFESTBALCAO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODFILIALPREFESTTLMK | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| MONTANDO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| INDUSTRIA | VARCHAR2(1) | Indústria | OPERACIONAL | — |
| NUMERO2 | VARCHAR2(6) | Nº | OPERACIONAL | — |
| EANEMISSOR | NUMBER(14,0) | Código EAN emissor de fatura | OPERACIONAL | — |
| CODDOCTRANSF | NUMBER(8,0) | Transferência | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFILIALPRODUCAO | VARCHAR2(2) | Filial produção | OPERACIONAL | — |
| USAESTOQUEDEPFECHADO | VARCHAR2(1) | Utiliza filial retira | OPERACIONAL | — |
| PROXNUMLOTE | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODGRUPO | VARCHAR2(2) | Código grupo | OPERACIONAL | — |
| USANUMNFDEVCLI | VARCHAR2(1) | Utilizar sequencia Nº NF devolução cliente | OPERACIONAL | — |
| CODDOCDEVFORNEC | NUMBER(8,0) | Devolução fornecedor | OPERACIONAL | — |
| AUTOSERVICO | VARCHAR2(1) | Auto servico | OPERACIONAL | — |
| CAE | VARCHAR2(30) | Código atividade econômica | OPERACIONAL | — |
| CODDOCENTRADAMERC | NUMBER(8,0) | Entrada de mercadoria | OPERACIONAL | — |
| PERFRETECONHEC | NUMBER(8,4) | % Frete conhecimento | OPERACIONAL | — |
| LIMPARBASECALCENTRADA | VARCHAR2(1) | Limpar base de calculos de entradas | OPERACIONAL | — |
| USAWMS | VARCHAR2(1) | Usa WMS | OPERACIONAL | — |
| OPISENTOSICMSALTOCUSTO | VARCHAR2(1) | Órgãos públicos tem isenção de ICMS para produtos de alto custo | OPERACIONAL | — |
| ALIQICMOUTRASDESP | NUMBER(4,2) | Alíquota estadual ¿ Alíquota estadual p/ despesas acessórias(PCFILIAL.ALIQICMOUTRASDESP),esta definição só pode ser feita na filial quando o parâmetro Utilizar alíquota e CFOP de despesas acessórias definido em (PCCONSUM.TIPOALIQOUTRASDESP),estiver como "F - Filial". | OPERACIONAL | — |
| ALIQICMINTEROUTRASDESP | NUMBER(4,2) | Alíquota interestadual ¿ Alíquota interestadual p/desp.acessórias(PCFILIAL.ALIQICMINTEROUTRASDESP). Só pode ser feita na filial quando o parâm. "Utilizar Alíquota e CFOP de desp. acessórias definido em:"(PCCONSUM.TIPOALIQOUTRASDESP)", estiver como "F-Filial" | OPERACIONAL | — |
| CODFISCALOUTRASDESP | NUMBER(4,0) | CFOP estadual ¿ Código fiscal estadual p/ despesas acessórias (PCFILIAL.CODFISCALOUTRASDESP). Só pode ser feita na filial quando o parâmetro "Utiliza alíquota e CFOP de despesas acessórias definido em" (PCCONSUM.TIPOALIQOUTRASDESP), estiver como "F - Filial" | OPERACIONAL | — |
| CODFISCALINTEROUTRASDESP | NUMBER(4,0) | CFOP interestadual ¿ Cód Fiscal Estadual p/ Desp. Acessórias (PCFILIAL.CODFISCALINTEROUTRASDESP). Só pode ser feita na filial quando o parâmetro "Utilizar Alíquota e CFOP de Despesas acessórias definido em "(PCCONSUM.TIPOALIQOUTRASDESP), estiver como "F -Filial" | OPERACIONAL | — |
| ACEITAVENDASEMEST | VARCHAR2(1) | Aceita vendas sem estoque | OPERACIONAL | — |
| CALCCREDICMS | VARCHAR2(1) | Calcular custo com crédito ICMS | OPERACIONAL | — |
| CALCCREDPISCOFINS | VARCHAR2(1) | Calcular custo com crédito de PIS/COFINS | OPERACIONAL | — |
| NUMREGIAOPADRAO | NUMBER(4,0) | Nº região | OPERACIONAL | — |
| PERVENDAPF | NUMBER(8,4) | % Venda PF | OPERACIONAL | — |
| AREAVENDA | NUMBER(10,4) | Area de venda (m²) | OPERACIONAL | — |
| CODFISCALDEVOUTRASDESP | NUMBER(10,0) | Dev outras desp ¿ Alíquota interestadual p/ despesas acessórias (PCFILIAL.ALIQICMINTEROUTRASDESP), só pode ser feita na filial quando o parâmetro "Utilizar alíquota e CFOP de despesas acessórias definido em "(PCCONSUM.TIPOALIQOUTRASDESP),estiver como "F-Filial" | OPERACIONAL | — |
| CODFISCALINTERDEVOUTRASDESP | NUMBER(10,0) | Inter. dev. outras desp ¿ Código fiscal estadual p/despesas acessórias (PCFILIAL.CODFISCALINTEROUTRASDESP).Só pode ser feita na filial quando o parâm."Utilizar alíquota e CFOP de desp. acessórias definido em:"(PCCONSUM.TIPOALIQOUTRASDESP),estiver como "F-Filial" | OPERACIONAL | — |
| NUMDIASVENCFRETE | NUMBER(4,0) | Nº de dias para o vencimento de contas a pagar e receber do frete | OPERACIONAL | — |
| CALCCREDIPI | VARCHAR2(1) | Calcular custo com crédito IPI (compra) | OPERACIONAL | — |
| NUMCONTRATOCORREIO | NUMBER(8,0) | Nº contrato correio | OPERACIONAL | — |
| CODMUN | NUMBER(10,0) | Cidade IBGE | OPERACIONAL | — |
| CODESTADO | NUMBER(10,0) | UF IBGE | OPERACIONAL | — |
| CODPAIS | NUMBER(4,0) | Pais (DDI) ¿ Código do pais, seguindo o código internacional de DDI Por exemplo: Brasil: 55; México: 52; Alemanha: 49; etc... | OPERACIONAL | — |
| NOMEPAIS | VARCHAR2(40) | Pais | OPERACIONAL | — |
| FAX | VARCHAR2(18) | Fax | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | Email | OPERACIONAL | — |
| VLTARIFA | NUMBER(8,2) | Valor boleto bancário | OPERACIONAL | — |
| VLMINTARIFABANC | NUMBER(18,6) | Descricao coluna VLMINTARIFABANC | OPERACIONAL | — |
| VLMAXTARIFABANC | NUMBER(18,6) | Descricao coluna VLMAXTARIFABANC | OPERACIONAL | — |
| SOMATARIFABANCDUPLIC | VARCHAR2(1) | Somar boleto bancário na NF | OPERACIONAL | — |
| CODDOCNFC | NUMBER(8,0) | Complementar | OPERACIONAL | — |
| PRODPORETAPA | CHAR(1) | Produto por etapa | OPERACIONAL | — |
| PROXNUMORC | NUMBER(10,0) | Próximo Nº orçamento | OPERACIONAL | — |
| GERARNUMLOTEAUTOMATICPA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PROXNUMETAPA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| ATACADISTA | VARCHAR2(1) | Atacadista | OPERACIONAL | — |
| PERMITECREDICMCOMST | VARCHAR2(1) | Permite % ICMS e % de ST na mesma entrada ¿ Este parâmetro é utilizado nas rotinas ( 209 e 1301) | OPERACIONAL | — |
| CALCCREDICMCUSTOCONT | CHAR(1) | Calcular custo contábil com crédito ICMS | OPERACIONAL | — |
| CALCCREDPISCUSTOCONT | CHAR(1) | Calcular custo contábil com crédito PIS/COFINS | OPERACIONAL | — |
| USAENDERECOFILIAL | VARCHAR2(1) | Usa endereço filial para o consumidor final do auto-serviço | OPERACIONAL | — |
| CODCLICONSUMIDOR | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| FANTASIA | VARCHAR2(25) | Nome de fantasia | OPERACIONAL | — |
| PERCDESPADM | NUMBER(10,4) | Despesas ADM ¿ Alíquota interestadual p/ despesas acessórias(PCFILIAL.ALIQICMINTEROUTRASDESP), só pode ser feita na filial quando o parâmetro Utilizar alíquota e CFOP de despesas acessórias definido em (PCCONSUM.TIPOALIQOUTRASDESP), estiver como "F - Filial" | OPERACIONAL | — |
| TIPONUMNFENTRADA | VARCHAR2(1) | Indica se irá utilizar para a sequencia de número de nota fiscal tipo descarga 4, a partir da NF Venda ou da NF Devolução de Cliente | OPERACIONAL | — |
| PERMITIRVENDAINTERESTADUALPF | VARCHAR2(1) | Indica se é permitida a venda interestadual para Pessoa Física. | OPERACIONAL | — |
| PERMITIRVENDAESTADUALPFCOMIE | VARCHAR2(1) | Indica se é permitida a venda estadual para Pessoa Física, com Inscrição Estadual. | OPERACIONAL | — |
| PERMITIRVENDAESTADUALPFSEMIE | VARCHAR2(1) | Indica se é permitida a venda estadual para Pessoa Física, sem Inscrição Estadual. | OPERACIONAL | — |
| INCLUIRITEMPCEMBALAGEM | VARCHAR2(1) | Criar embalagem ao cadastrar produto | OPERACIONAL | — |
| ALIQUOTAFRETEEST | NUMBER(2,0) | Valor da Alíquota de Frete Estadual, parametrizado na rotina 535 - Cadastro de Filial, na pasta Outros.\|Atender a legislação de frete para clientes, isentos e tributados. | OPERACIONAL | — |
| BROKER | VARCHAR2(1) | Broker | OPERACIONAL | — |
| TIPOBROKER | VARCHAR2(3) | Tipo broker | OPERACIONAL | — |
| PROXNUMEROORCAMENTO | NUMBER(8,0) | Descricao coluna PROXNUMEROORCAMENTO. | OPERACIONAL | — |
| PERBASEREDOUTRASDESP | NUMBER(8,4) | Percentual de Redução da Base ICMS de Despesas Acessórias. | OPERACIONAL | — |
| CALCREDPISFRETE | VARCHAR2(1) | Indica se o % de Pis irá abater o valor do frete, e com isso afetar os custos, exceto o custo contábil. | OPERACIONAL | — |
| CALCREDPISFRETECONT | VARCHAR2(1) | Indica se o % de Pis irá abater o valor do frete, afetando o custo contábil. | OPERACIONAL | — |
| TIPONUMMAPA | VARCHAR2(1) | Indica tipo de sequencia do NUMMAPA na rotina 1064, que pode ser Dia [D] ou Mês [M]. | OPERACIONAL | — |
| IESUBSTTRIB | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| UTILIZAPERCBASEREDOUTRASDESPPF | VARCHAR2(1) | Utiliza % redução de base de ICMS de despesas acessórias ¿ Este parâmetro é utilizado pelo faturamento de vendas e indica se a base de cálculo de ICMS para despesas acessórias será reduzida ou não para clientes pessoas físicas e isentos,caso o sistema esteja parametrizado para considerar isentos como PF. | OPERACIONAL | — |
| EXIGIREMISSAOMAPABALCAO | VARCHAR2(1) | Indica a obrigação da emissão de mapa de separação na venda balcão. | OPERACIONAL | — |
| CODDOCSS | NUMBER(8,0) | Indicação do layout de nota fiscal de serviçõ a ser usado na rotina 1446. | OPERACIONAL | — |
| PROXNUMORCAFILIAL | NUMBER(10,0) | Indica o próximo número de orçamento. | OPERACIONAL | — |
| PROXNUMENTMEX | NUMBER(10,0) | Indica o próximo número sequencial único de entrada. Trata-se de um numerador independente para controle fiscal e sequencial das notas de compra (México). | OPERACIONAL | — |
| PROXNSU | NUMBER(10,0) | Indica o próximo NSU (número sequencial único) que dever ser gerado e impresso em todas as notas fiscais geradas (entrada ou saída). Esta informação é referente a legislação do estado de Santa Catarina. | OPERACIONAL | — |
| GERARNSU | VARCHAR2(1) | Indica o se será gerado o NSU (número sequencial único) para todas as notas fiscais emitidas (entradas e saídas). Esta informação é referente a legislação do estado de Santa Catarina. | OPERACIONAL | — |
| USACONTROLELOCALIZACAOVEICULO | VARCHAR2(1) | Indica se será utilizado controle de localização por veículo. | OPERACIONAL | — |
| PROXNUMPREVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| OPERADORLOGISTICO | VARCHAR2(1) | Indica se a filial é do tipo Operador Logístico. | OPERACIONAL | — |
| CONSIDERARICMSANTECIPCUSTO | VARCHAR2(1) | Considerar ICMS antecipado para o cálculo do custo do produto ¿ Este parâmetro caso esteja marcado, irá afetar a rotina 1301 quando for fazer calculo de custo, caso esteja marcado a rotina 1301 irá considerar o % de Pis/Cofins sobre o valor de frete com isso irá afetar somente o valor do custo contábil | OPERACIONAL | — |
| CODGRUPOFILIAL | NUMBER(6,0) | Código do Grupo da Filial | OPERACIONAL | — |
| CODCONTADOR | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| CODSOCIO | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| ATIVIDADE | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| IM | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| VALORCAPITAL | NUMBER(18,2) | Sem descrição | OPERACIONAL | — |
| DTINIATIVIDADE | DATE | Sem descrição | OPERACIONAL | — |
| DTFIMATIVIDADE | DATE | Sem descrição | OPERACIONAL | — |
| ORGAO | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| CODREGISTRO | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| DTREGISTRO | DATE | Sem descrição | OPERACIONAL | — |
| PERCALTERCUSTOENT | NUMBER(8,4) | Indica o percentual de acréscimo de Custo dos Produtos. | OPERACIONAL | — |
| PROXNUMTRANSCONHEC | NUMBER(10,0) | Indica o próximo número de transação para geração dos conhecimento de frete. | OPERACIONAL | — |
| PROXNUMCONHEC | NUMBER(10,0) | Indica o próximo número do conhecimento de frete. | OPERACIONAL | — |
| CALCULARCOMISSAOPVENDA1 | VARCHAR2(1) | Indica se irá calcular comissão sobre preço de venda a vista. | OPERACIONAL | — |
| USADISTRIB | VARCHAR2(1) | Usa distribuição | OPERACIONAL | — |
| IPISOMENTEVLCONT | VARCHAR2(1) | Indica se irá agregar valor do IPI somente no valor contábil na geração do Livro Fiscal. | OPERACIONAL | — |
| CODCONTAENTIMPORTACAO | NUMBER(10,0) | Campo para armazenar o código da conta para lançamento de receita ou despesa realizado na entrada de mercadoria de importação. | OPERACIONAL | — |
| GERABASENORMALQUANDOST | VARCHAR2(1) | Indica se será gerado no livro fiscal valores de base de calculo e ICMS normal quando o produto possuir substituição tributária. \|Campo texto de tamanho 1. | OPERACIONAL | — |
| VALIDAVLMAXISENCAOSTPF | VARCHAR2(1) | Habilita o parâmetro parâmetro (Vl. Máximo para Isenção de ST para Pessoas Físicas). | OPERACIONAL | — |
| VLMAXISENCAOSTPF | NUMBER(12,2) | Indica se trabalham com a opção de mostrar preço de venda sem st. | OPERACIONAL | — |
| UTILIZAVENDAPOREMBALAGEM | VARCHAR2(1) | Indica o uso de venda por embalagem nos programas de venda (316, 336, 382). | OPERACIONAL | — |
| PRECOPOREMBALAGEM | VARCHAR2(1) | Indica o preço de venda pela embalagem (2015) nos programas de venda (2075, 316, 336, 382). | OPERACIONAL | — |
| VALIDAENDPICKINGPEDCOMPRA | VARCHAR2(1) | Informação do endereço de Picking do Produto (utilizado na rotina 209 ). | OPERACIONAL | — |
| USASERVINTERMEDIARIO | VARCHAR2(1) | Indica o uso de servidor intermediário no auto-serviço (PCSIS2016), alterando o tratamento do PCAUX2075. | OPERACIONAL | — |
| USANUMNOTAECF | VARCHAR2(1) | Indica se será utilizada numeração diferenciada para as notas fiscais emitidas pelo ECF. É válida quando feito o uso de servidor intermediário de ECF. | OPERACIONAL | — |
| PROXNUMNOTAECF | NUMBER(10,0) | Numerador de notas fiscais Usado para as vendas ECF (PCAUX2075) e para a emissão de nota fiscal espelho se usado servidor intermediário. | OPERACIONAL | — |
| PROXNUMTRANSVENDAECF | NUMBER(10,0) | Transação de venda usado para as vendas ECF (PCAUX2075) e para a emissão de nota fiscal espelho se usado servidor intermediário. | OPERACIONAL | — |
| PROXNUMCARECF | NUMBER(10,0) | Numerador de carregamento usado para as vendas ECF (PCAUX2075) se usado servidor intermediário. | OPERACIONAL | — |
| PROXNUMTRANSECF | NUMBER(10,0) | Numerador usado para movimentação de saldo caixa/banco para vales do ECF (PCAUX2075) na emissão de boleto bancário se usado servidor intermediário. | OPERACIONAL | — |
| USAPRECOETIQPRODPESADO | VARCHAR2(1) | Indica se obtem na rotina 2075 o preço de venda contido no codigo de barras dos produtos pesados. | OPERACIONAL | — |
| CODDOCSE | NUMBER(6,0) | Código do Documento para Nota Fiscal de Serviço. | OPERACIONAL | — |
| UTILIZANFE | VARCHAR2(1) | Indica se a filial utiliza o processo de Nota Fiscal Eletrônica. | OPERACIONAL | — |
| SERIENFE | VARCHAR2(3) | Número de Série da Nota Fiscal Eletrônica. | OPERACIONAL | — |
| SERIENFESCAN | VARCHAR2(3) | Série da Nota Fiscal Eletrônica e SCAN. | OPERACIONAL | — |
| TIPODANFE | VARCHAR2(1) | Tipo de Impressão do da NF-e: Retrato ou Paisagem. | OPERACIONAL | — |
| PROXNUMNFE | NUMBER(10,0) | Próximo Número da Nota Fiscal Eletrônica. | OPERACIONAL | — |
| INCLUIFRETEOUTRASDESPBASEST | VARCHAR2(1) | Indica se o faturamento irá recalcular a base de substituição tributária dos itens para lançar outras despesas e frete. | OPERACIONAL | — |
| CODCONTAPERCACRESCENT | NUMBER(10,0) | Código da Conta que será creditado valor referente ao acréscimo de mercadoria. | OPERACIONAL | — |
| PRECIFICAAUTOMATICO | VARCHAR2(1) | Indica se precificação para as 7 colunas Varejo/Atacado na rotina 201 serão replicadas automaticamente. | OPERACIONAL | — |
| TIPOPRECIFICACAO | VARCHAR2(1) | Indica se a precificação na rotina 201 é por Varejo (Preço normal é o maior) ou se precifica por Atacado (Preço normal é o menor). Valores possíveis "V" ou "A". | OPERACIONAL | — |
| DESTACARIMPOSTOSVENDATV14 | VARCHAR2(1) | Indica se irá destacar impostos na venda manifesto TV14. | OPERACIONAL | — |
| PERMITEAGRUPARBOLETOS | VARCHAR2(1) | Indica se será permitido agrupar títulos de um mesmo carregamento, cliente, vencimento e cobrança, através da módulo 15. | OPERACIONAL | — |
| BLOQDEVCLI | VARCHAR2(1) | Indica se bloqueia estoque na entrada de devolução de cliente. | OPERACIONAL | — |
| USAPVENDAATACCONFQTMULTIPLA | VARCHAR2(1) | . | OPERACIONAL | — |
| DTUTILIZANFE | DATE | Indica a data que a NF-e começou a ser utilizada na filial. | OPERACIONAL | — |
| GERARPEDCONSIGNACAOVASILHAME | VARCHAR2(1) | Indica se será gerado pedido de consignação para os vasilhames aos produtos associados. | OPERACIONAL | — |
| TIPOAVALIACAOCOMISSAO | NUMBER(2,0) | Campo para indicar o tipo de avaliação da comissão para RCA. | OPERACIONAL | — |
| CONSIDERARCOMISSAOZERO | VARCHAR2(1) | Campo para indicar se as comissões com valor zero ou nulo serão utilizadas para avaliação. | OPERACIONAL | — |
| LANCARFRETEPESOAUTFAT | VARCHAR2(1) | Lançar frete referente ao peso das mercadorias automáticamente no faturamento. | OPERACIONAL | — |
| BLOQDESDEMITENTEDIF | VARCHAR2(1) | Indica se desdobramento de títulos (402, 1210) será permitido com títulos/notas de emitentes diferentes. | OPERACIONAL | — |
| DEVFORNECESTOQUEAVARIA | VARCHAR2(1) | Devolução de fornecedor somente com estoque de avaria. | OPERACIONAL | — |
| ALTERAPEDIDORETORNADOWMS | VARCHAR2(1) | Altera pedido retornado pelo WMS. | OPERACIONAL | — |
| CANCELAPEDIDORETORNADOWMS | VARCHAR2(1) | Cancela pedido retornado pelo WMS. | OPERACIONAL | — |
| CANCELANFENTRADACOMWMS | VARCHAR2(1) | Cancela nota fiscal de entrada com WMS. | OPERACIONAL | — |
| CANCELANFDEVCLICOMWMS | VARCHAR2(1) | Cancela nota fiscal de devolução a cliente com WMS. | OPERACIONAL | — |
| CANCELANFVENDACOMWMS | VARCHAR2(1) | Cancela nota fiscal de venda a cliente com WMS. | OPERACIONAL | — |
| INTEGRADORAWMS | NUMBER(3,0) | Indica o código da empresa integradora de WMS. | OPERACIONAL | — |
| USUARIOBANCODADOSWMS | VARCHAR2(40) | Indica o usuário do banco de dados da integradora WMS. | OPERACIONAL | — |
| SENHABANCODADOSWMS | VARCHAR2(40) | Indica a senha do banco de dados da integradora WMS. | OPERACIONAL | — |
| NOMEBANCODADOSWMS | VARCHAR2(40) | Indica o nome do banco de dados da integradora WMS. | OPERACIONAL | — |
| CONSOLIDADADOS504 | VARCHAR2(1) | Indica se a filial consolida dados na execução da 504. | OPERACIONAL | — |
| GERARPCHISTEST | VARCHAR2(1) | Indica se a filial mantem historico do estoque. | OPERACIONAL | — |
| INDICECUSTOTRANSF | NUMBER(8,4) | Indice a ser aplicado no custo da transferência. | OPERACIONAL | — |
| BLOQESTOQUETRANSF | VARCHAR2(1) | Bloqueia estoque na transferência entre filiais. | OPERACIONAL | — |
| ATUALIZACUSTOULTENTRANSF | VARCHAR2(1) | Atualiza custos da ultima entrada na transferência. | OPERACIONAL | — |
| PONDCUSNOTATRANSF | VARCHAR2(1) | Ponderar custo na transferência. | OPERACIONAL | — |
| PROXNUMOS | NUMBER(15,0) | Próximo número de O.S. | OPERACIONAL | — |
| EXIBIRIMPOSTOSFORANFIMPORTACAO | VARCHAR2(1) | Exibir impostos Fora NF importação pedido compra. | OPERACIONAL | — |
| CODFISCALOPCIONALNFIMPORTACAO | VARCHAR2(1) | Código fiscal opcional na entrada de importação. | OPERACIONAL | — |
| SITTRIBUTOPCIONALNFIMPORTACAO | VARCHAR2(1) | Situação tributária opcional na entrada de importação. | OPERACIONAL | — |
| PESOLIMITEOS | NUMBER(8,2) | Indica o peso limite para quebra de OS. | OPERACIONAL | — |
| QTDMAXITENSOS | NUMBER(6,0) | Indica a quantidade máxima de itens por OS. | OPERACIONAL | — |
| QTDMINITENSMODULOOS | NUMBER(8,2) | Indica a quantidade minima de itens por módulo na quebra de OS. | OPERACIONAL | — |
| TEMPOSEPPRODOS | NUMBER(6,0) | Indica o tempo de separação por produto. | OPERACIONAL | — |
| TEMPOSEPCAIXAOS | NUMBER(6,0) | Indica o tempo de separação por caixa. | OPERACIONAL | — |
| TEMPOSEPINICIALOS | NUMBER(6,0) | Indica o tempo inicial de separação. | OPERACIONAL | — |
| DESTACARIMPOSTOSVENDATV13 | VARCHAR2(1) | Destaca imposto no TV13. | OPERACIONAL | — |
| MONTACARGAWINTHOR | VARCHAR2(1) | Indica se o carregamento será montado no Winthor. | OPERACIONAL | — |
| TIPOFRETEAUTO | VARCHAR2(1) | Indica o tipo do cálculo do Frente. | OPERACIONAL | — |
| BLOQUEARPEDIDOSABAIXOVLMINIMO | VARCHAR2(1) | Indicar se pedido de venda sera bloqueado se o valor for inferior ao mínimo. | OPERACIONAL | — |
| ORDEMAGRUPDESD | VARCHAR2(900) | Indica os campos para desdobramento por agrupamento onde o padrão(CODFILIAL, CODCLI, DTVENC,CODCOB)(PCPREST). | OPERACIONAL | — |
| USAINTEGRACAOWMS | VARCHAR2(1) | Indica se no processo de expedição usa integração com algum sistema WMS. | OPERACIONAL | — |
| CALCESTDISPCOMQTMINAUTOSERV | VARCHAR2(1) | Calcula est. disponível com qtde mínima Auto-Serviço. | OPERACIONAL | — |
| USAPOLITICADESCVALOR | VARCHAR2(1) | Indica se usa política de desconto baseada no valor total do pedido. | OPERACIONAL | — |
| UTILIZAVENDAASSISTIDA | VARCHAR2(1) | Indica se utiliza venda assistida. | OPERACIONAL | — |
| CODCONTAVENDAENTREGAFUT | NUMBER(10,0) | Indica o código da conta de venda entrega futura. | OPERACIONAL | — |
| DTULTATUALIZACAODRVINTER | DATE | Campo que armazena a última data da atualização de um servidor intermediário. | OPERACIONAL | — |
| VALIDARENDAPANHAAUTOSERVICO | VARCHAR2(1) | Campo para validar endereço de apanha auto-serviço. | OPERACIONAL | — |
| USADIAUTILFILIAL | VARCHAR2(1) | Campo para armazenar o código da filial para cada dia útil. | OPERACIONAL | — |
| REDUZIRICMSPROPRIOTRANSF | VARCHAR2(1) | Indica que reduzir o ICMS próprio na transferência. | OPERACIONAL | — |
| NAOGERARCREDITOENTRADATRANSF | VARCHAR2(1) | Indica que não gerar crédito de ICMS na entrada de transferência. | OPERACIONAL | — |
| IMPEDETIPO14_LIVROFISCAL | VARCHAR2(1) | Impede geração tipo 14. | OPERACIONAL | — |
| CORTEAUTOMATICOPEDVENDAWMS | VARCHAR2(1) | Indica que realiza corte automático na importação de pedidos de venda com WMS. | OPERACIONAL | — |
| PRAZOMAXIMPPEDPENDECF | NUMBER(4,0) | Indica o prazo máximo para importação pedido pendente Auto-serviço. | OPERACIONAL | — |
| USACONSULTACHEQUE | VARCHAR2(1) | Indica se usa ou não consulta de cheques. | OPERACIONAL | — |
| TIPOIDENTIFICACAOECF | VARCHAR2(2) | Identifica como vai ser a autenticação do cartão. | OPERACIONAL | — |
| CONSIDERAMONTAGEMGIROMERC | VARCHAR2(1) | Indica que considera a montagem de produto no giro da mercadoria. | OPERACIONAL | — |
| USACODBARRAEMBALAGEM | VARCHAR2(1) | Indica o codigo do produto que será impresso no cupom fiscal da 2075. | OPERACIONAL | — |
| REGRAARREDONDAMENTOECF | VARCHAR2(1) | Indica o tipo de arredondamento para a rotina 2075. | OPERACIONAL | — |
| RETIRARDESCNABAIXA | VARCHAR2(1) | Indica retira o desconto na baixa. | OPERACIONAL | — |
| SOMAICMSTRANSF | VARCHAR2(1) | Indica se soma o ICMS na transferência. | OPERACIONAL | — |
| CODCONTACREDFORNEC | NUMBER(10,0) | Indica o código da conta para geração de crédito a fornecedor. | OPERACIONAL | — |
| GERAPEDIDOCOMITENSSEMEST | VARCHAR2(1) | Indica se gerar pedidos das faltas. | OPERACIONAL | — |
| CONFERIRSOMENTEPEDACERTADOCX | VARCHAR2(1) | Indica se conferi somente pedidos faturados acertados no caixa (rotinas 402 e 409). | OPERACIONAL | — |
| MONTARKITAUTOMATICAMENTE | VARCHAR2(1) | Indica se monta kit\cesta-básica automáticamente. | OPERACIONAL | — |
| APLICAPERCVARNAOCONTRIB | VARCHAR2(1) | Indica se aplica % de acréscimo no preço de varejo para não contribuinte. | OPERACIONAL | — |
| APLICAPERCATACNAOCONTRIB | VARCHAR2(1) | Indica se aplica % de acréscimo no preço de atacado para não contribuinte. | OPERACIONAL | — |
| UTILIZAORIGEMVENDANF | VARCHAR2(1) | Utiliza numeração diferenciada por origem de venda. | OPERACIONAL | — |
| ORIGEMVENDANF | VARCHAR2(1) | Indica a origem de venda para emissão da nota fiscal. | OPERACIONAL | — |
| PROXNUMNOTAORIGVENDA | NUMBER(10,0) | Campo para o próximo número de nota fiscal por origem de venda. | OPERACIONAL | — |
| CODDOCORIGEMNF | NUMBER(8,0) | Indica o código do documento layout) por origem de venda. | OPERACIONAL | — |
| CLICREPENDENTE | VARCHAR2(1) | Definir se o crédito ao cliente vai ser lançado de forma padrão com situação igual a pendente. | OPERACIONAL | — |
| PERMITECANCELARNFENTWMS | VARCHAR2(1) | Campo para indicar se será permito cancelar as notas fiscais de entrada já exportadas para o WMS de integração. | OPERACIONAL | — |
| ARREDVLITENSNFSAIDA | VARCHAR2(1) | Indica se arredonda ou não o valor dos intens na NF saida. | OPERACIONAL | — |
| APROVEITAIPI_PISCOFINS | VARCHAR2(1) | Indica se aproveita IPI. | OPERACIONAL | — |
| APROVEITAFRETE_PISCOFINS | VARCHAR2(1) | Indica se aproveita Frete. | OPERACIONAL | — |
| APROVEITADESP_PISCOFINS | VARCHAR2(1) | Indica se aproveita despesa acessoria. | OPERACIONAL | — |
| QTMULTIPLAINICIALECF | NUMBER(2,0) | Indica o parametro para definir quantidade múltipla inicial. | OPERACIONAL | — |
| TIPOMONTAGEM | VARCHAR2(1) | Indica o tipo de montagem de carregamento (Rota ou Transportadora). | OPERACIONAL | — |
| CALCULARIPIVENDA | VARCHAR2(1) | Indica se calcula IPI na venda. | OPERACIONAL | — |
| USAORCAMENTOECF | VARCHAR2(1) | Indica se utiliza orçamento frente de loja. | OPERACIONAL | — |
| RECALCDVPRODUTO | VARCHAR2(1) | Indica se recalcula o DV do produto ao alterar o cadastro. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Indica a data de inativação da filial. | OPERACIONAL | — |
| MENSNFIMUNIDADETRIB | VARCHAR2(300) | Mensagem NF Imunidade Tributária. | OPERACIONAL | — |
| TRANSFEREVLSTBASESTNATRANSF | VARCHAR2(1) | Indica se utiliza valor ST na transferência. | OPERACIONAL | — |
| PROXNUMNOTACOBRANCA | NUMBER(10,0) | Indica o próximo número nota de cobrança. | OPERACIONAL | — |
| CODDOCNOTACOBRANCA | NUMBER(8,0) | Indica o código do layout da nota de cobrança. | OPERACIONAL | — |
| BLOQUEIARISKSCORING | VARCHAR2(1) | Indica se irá bloquear o cliente na importação do arquivo SERASA. | OPERACIONAL | — |
| LIMRISKSCORING | NUMBER(6,0) | Limite para bloqueio do cliente por Risk Scoring (SERASA). | OPERACIONAL | — |
| STSOMENTEVLCONT | VARCHAR2(1) | Indica se utiliza ST. | OPERACIONAL | — |
| USATRANSPORTADOPADRAONFE | VARCHAR2(1) | Indica se utiliza transportador padão quando utiliza NFE. | OPERACIONAL | — |
| OSPRODMANUTOBRIG | VARCHAR2(1) | Produto em manutenção é obrigatorio na ordem de serviço. | OPERACIONAL | — |
| NUMMAXDIASRETRODTCOMPENSACAO | NUMBER(3,0) | Informar o número máximo de dias retroativos para data de compensação. | OPERACIONAL | — |
| NUMMAXITENSNFE | NUMBER(4,0) | Indica o número de itens na nota fiscal eletrônica. | OPERACIONAL | — |
| USABRINDEECF | VARCHAR2(1) | Indica se utiliza brinde na rotina 2075. | OPERACIONAL | — |
| HORAINICIALDIGITACAOPED | DATE | Indica a data/hora inicial para digitação de pedidos. | OPERACIONAL | — |
| HORAFINALDIGITACAOPED | DATE | Indica a data/hora final para digitação de pedidos. | OPERACIONAL | — |
| HORAINICIALIMPORTACAOPED | DATE | Indica a data/hora inicial para importação de pedidos. | OPERACIONAL | — |
| HORAFINALIMPORTACAOPED | DATE | Indica a data/hora final para importação de pedidos. | OPERACIONAL | — |
| PERCMAXDIFPRODSIMIL | NUMBER(8,4) | Indica o percentual máximo diferença produto similar. | OPERACIONAL | — |
| ALTERARCOBBKCHAUTOMATICO | VARCHAR2(1) | Indica se alterar BK para CH automáticamente. | OPERACIONAL | — |
| ACEITAVENDAAVISTACLIBLOQ | VARCHAR2(1) | Indica se aceita venda a vista para cliente bloqueado. | OPERACIONAL | — |
| CODCONTARECARGA | NUMBER(10,0) | Indica o código da conta para recargas. | OPERACIONAL | — |
| ORIGEMCUSTOFILIALRETIRA | VARCHAR2(1) | Indica a origem do custo para filial retira. | OPERACIONAL | — |
| UTILIZACONTROLEBIOMETRICO | VARCHAR2(1) | Indica a utiliza controle biometrico. | OPERACIONAL | — |
| NUMREGIAOBALCAOINTER | NUMBER(4,0) | Indica a região para venda balcão interestadual. | OPERACIONAL | — |
| USAREGIAOFILIALVENDAESTADUAL | VARCHAR2(1) | Indica se utiliza região da filial para venda estadual. | OPERACIONAL | — |
| USAREGIAOFILIALVENDAINTEREST | VARCHAR2(1) | Indica se utiliza região da filial para venda Interestadual. | OPERACIONAL | — |
| VALIDARDESCFLEXAUTOSERV | VARCHAR2(1) | Parâmetro para permitir aplicar desconto no item - desconto flexivel cadastrado na rotina 201. | OPERACIONAL | — |
| CODDOCSRAUTO | NUMBER(8,0) | Indica a simples remessa do auto serviço. | OPERACIONAL | — |
| USACODCLIVENDA | VARCHAR2(1) | Indica se utiliza cliente faturamento. | OPERACIONAL | — |
| USACONTABIL | VARCHAR2(1) | Indica se utiliza o módulo contábil. | OPERACIONAL | — |
| PERCOMFILIALBROKER | NUMBER(8,4) | Indica o percentual de comissão a ser paga pela indústria para uma filial que seja Broker. | OPERACIONAL | — |
| PERFRETEBROKER | NUMBER(8,4) | Indica o percentual de frete pago pela indústria para uma filial que seja Broker. | OPERACIONAL | — |
| BLOQVENDAPF | VARCHAR2(1) | Indica se as vendas para pessoa física deverão ou não ser permitidas. | OPERACIONAL | — |
| PERMITEFATURAR | VARCHAR2(1) | Indica se e permitido faturar orçamento(PCVAR339). | OPERACIONAL | — |
| PERCOMRCABROKER | NUMBER(6,2) | Indica o % de comissão RCA Broker. | OPERACIONAL | — |
| PERCOMMOTBROKER | NUMBER(6,2) | Indica o % de comissão motorista Broker. | OPERACIONAL | — |
| DIAVENCICMSANTECIP | NUMBER(2,0) | Indica o dia de vencimento do ICMS antecipado. | OPERACIONAL | — |
| ESTORNACUSTODEVFORNEC | VARCHAR2(1) | Indica se estorna custo na devolução do fornecedor. | OPERACIONAL | — |
| CONTROLAGARANTIASERVICO | VARCHAR2(1) | Indica se controla garantia do serviço. | OPERACIONAL | — |
| USADADOSEMBALAGEMNFE | VARCHAR2(1) | Indica se usa embalagem quando utiliza NFE. | OPERACIONAL | — |
| NUMDIASMAXIMOLIBERARPEDIDO | NUMBER(3,0) | Indica número de dias máximo para liberar pedido. | OPERACIONAL | — |
| HRINICIOEXPEDIENTE | DATE | Indica a hora do inicio expediente. | OPERACIONAL | — |
| HRINICIOALMOCO | DATE | Indica a hora do inicio do almoço. | OPERACIONAL | — |
| HRFIMALMOCO | DATE | Indica a hora fim do almoço. | OPERACIONAL | — |
| HRFIMEXPEDIENTE | DATE | Indica a hora do fim de expediente. | OPERACIONAL | — |
| INFORMARPROFISSIONALVENDA | VARCHAR2(1) | Informar o profissional na venda. | OPERACIONAL | — |
| PERMITIRDESDDIFPROF | VARCHAR2(1) | Permitir desdobramento de títulos de diferentes profissionais. | OPERACIONAL | — |
| CONCEDERDESCISENCAOSTPF | VARCHAR2(1) | Conceder desconto referente a isenção de ST para pessoa física. | OPERACIONAL | — |
| VALIDARPRECOVENDATV8 | VARCHAR2(1) | Valida o preço de venda no pedido entrega fatura (TV8). | OPERACIONAL | — |
| VERSAOWMS | NUMBER(3,0) | Indica a versão do WMS que o cliente utiliza. | OPERACIONAL | — |
| VALIDARPRECOVENDATV20 | VARCHAR2(1) | Valida o preço de venda no pedido de consignação (TV20). | OPERACIONAL | — |
| TIPOEXPORTACAO | VARCHAR2(1) | Campo para posibilitar a exportação de dados por arquivos na rotina 2001. | OPERACIONAL | — |
| CONSIDERAESTPENDSUGCOMPRA | VARCHAR2(1) | Considera estq. Pendente na sugestão de compra. | OPERACIONAL | — |
| USAINTEGRACAOOPERLOG | VARCHAR2(1) | Indica a integração com o operador logístico. | OPERACIONAL | — |
| CGC_OPERADORLOGISTICO | VARCHAR2(14) | Indica o CGC do operador logístico. | OPERACIONAL | — |
| PERCICMSSIMPLESNAC | NUMBER(6,2) | Indica o percentual de ICMS do simples nacional. | OPERACIONAL | — |
| OPTANTESIMPLESNAC | VARCHAR2(1) | Indica se e optante ao simples nacional. | OPERACIONAL | — |
| OBRIGACONSFINALDEV | VARCHAR2(1) | Obriga a identificação do cons. final na devol. de cliente. | OPERACIONAL | — |
| UTILIZASEQNFENT | VARCHAR2(1) | Indica se utiliza sequencia de NF de entrada. | OPERACIONAL | — |
| USAPVENDATRANSF | VARCHAR2(1) | Indica se utiliza o preço de venda na transferencia. | OPERACIONAL | — |
| PERCACRESCIMOBALCAO | NUMBER(10,6) | Indica o percentual de acrescimo na venda balcão. | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(1) | Indica o ambiente da NF-e. | OPERACIONAL | — |
| USAMULTIPLOPORDESCONTO | VARCHAR2(1) | Usa multiplo por desconto. | OPERACIONAL | — |
| USAINVENTLOCAL | VARCHAR2(1) | Utiliza inventário por local. | OPERACIONAL | — |
| ENVIACONTASPAGARNFE | VARCHAR2(1) | Envia os dados de cobranças(ENTRADA) para o SEFAZ. | OPERACIONAL | — |
| ENVIACONTASRECEBERNFE | VARCHAR2(1) | Envia dados de cobrança(SAÍDA) para o SEFAZ. | OPERACIONAL | — |
| UTILIZACREDICMSESTCUSTOCONT | VARCHAR2(1) | Utilizar créd. custo ICMS estoque no custo contábil. | OPERACIONAL | — |
| QTDEMAXDIASVENCVERBAS | NUMBER(4,0) | Quantidade máxima de dias para o vencimento de novas verbas. | OPERACIONAL | — |
| PERBASEREDOUTRASDESPPF | NUMBER(8,4) | Percentual de redução da base de ICMS de outras desp. para PF. | OPERACIONAL | — |
| PERLIMVENDAPF | NUMBER(8,4) | Percentual limite de venda para pessoa física. | OPERACIONAL | — |
| LIBPEDCOMPRASEMDIVERG | VARCHAR2(1) | Mensagem NF Imunidade Tributária. | OPERACIONAL | — |
| LOGOMARCA | BLOB | Imagem da logomarca da filial. | OPERACIONAL | — |
| VLPESODESCARGA | NUMBER(10,2) | Valor peso descarga. | OPERACIONAL | — |
| VLVOLDESCARGA | NUMBER(10,2) | Valor volume descarga. | OPERACIONAL | — |
| VLPESODESCARGAPAL | NUMBER(10,2) | Valor peso descarga palete. | OPERACIONAL | — |
| VLVOLUMEDESCARGAFD | NUMBER(10,2) | Valor volume descarga FD. | OPERACIONAL | — |
| VLREMONTEDESCARGA | NUMBER(12,6) | Valor remonte descarga. | OPERACIONAL | — |
| VLPALETEDESCARG | NUMBER(10,2) | Valor palete descarga. | OPERACIONAL | — |
| GRAVARVALORDESCFIN | VARCHAR2(1) | Gravar valor desconto financeiro | OPERACIONAL | — |
| TIPOCNPJ | VARCHAR2(1) | Tipo de CNPJ da empresa se é M ¿ Matriz ou F ¿ Filial. | OPERACIONAL | — |
| DTUTILIZACTE | DATE | Indica a data que a CT-e começou a ser utilizada na filial. | OPERACIONAL | — |
| UTILIZACTE | VARCHAR2(1) | Indica se a filial utiliza o processo de Conhecimento de Transporte Eletrônico. | OPERACIONAL | — |
| CONTROLENFEPORSERIE | VARCHAR2(2) | Controle número NF-e por Série. | OPERACIONAL | — |
| PROXNUMNFEENTRADA | NUMBER(9,0) | Próximo número de nota para o envio normal da NF-e; Operações de entrada.. | OPERACIONAL | — |
| PROXNUMNFESCAN | NUMBER(9,0) | Próximo número de nota para o envio Scan da NF-e. | OPERACIONAL | — |
| SERIENFEENTRADA | VARCHAR2(3) | Série da nota para envio normal da NF-e; Operações de entrada. | OPERACIONAL | — |
| PROXNUMNFESCANENTRADA | NUMBER(9,0) | Próximo número de nota para o envio Scan da NF-e; Operações de entrada. | OPERACIONAL | — |
| SERIENFESCANENTRADA | VARCHAR2(3) | Série da nota para envio Scan da NF-e; Operações de entrada. | OPERACIONAL | — |
| PROXNUMCTE | NUMBER(10,0) | Próximo Número de nota de Conhecimento de Frete eletrônico | OPERACIONAL | — |
| SERIECTE | VARCHAR2(3) | Próximo Número de Série de Conhecimento de Frete eletrônico | OPERACIONAL | — |
| CNPJ_PAF | VARCHAR2(14) | CNPJ EMPRESA DESENVOLVEDORA | OPERACIONAL | — |
| NOME_PAF | VARCHAR2(40) | NOME COMERCIAL DA ROTINA 2030 | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | ROTINA QUE GRAVOU A INFORMACAO | OPERACIONAL | — |
| CODMD5_PAF | VARCHAR2(40) | CODIGO MD5 DA ROTINA 2030 | OPERACIONAL | — |
| PROXNUMNFS | NUMBER(15,0) | Próximo numero para nota fiscal de serviço. | OPERACIONAL | — |
| SERIENFS | VARCHAR2(3) | Série para uso da nota fiscal de serviço. | OPERACIONAL | — |
| SERIENFEREMMANISFESTOSCAN | VARCHAR2(3) | Número de Série de nota fiscal eletrônica para remessa de venda manifesto Scan | OPERACIONAL | — |
| PROXNUMNFEREMMANISFESTOSCAN | NUMBER(9,0) | Contador de numero de nota fiscal eletrônica para remessa de venda manifesto Scan | OPERACIONAL | — |
| SERIENFEDEVMANIFESTOSCAN | VARCHAR2(3) | Número de Série de nota fiscal eletrônica para devolução de venda manifesto Scan | OPERACIONAL | — |
| PROXNUMNFEDEVMANISFESTOSCAN | NUMBER(9,0) | Contador de numero de nota fiscal eletrônica para devolução de venda manifesto Scan | OPERACIONAL | — |
| SERIENFEREMMANISFESTO | VARCHAR2(3) | Número de Série de nota fiscal eletrônica para remessa de venda manifesto | OPERACIONAL | — |
| PROXNUMNFEREMMANISFESTO | NUMBER(9,0) | Contador de numero de nota fiscal eletrônica para remessa de venda manifesto | OPERACIONAL | — |
| SERIENFEDEVMANIFESTO | VARCHAR2(3) | Número de Série de nota fiscal eletrônica para devolução de venda manifesto | OPERACIONAL | — |
| PROXNUMNFEDEVMANISFESTO | NUMBER(9,0) | Contador de numero de nota fiscal eletrônica para devolução de venda manifesto | OPERACIONAL | — |
| USUARIOSERV | VARCHAR2(40) | Usuário do servidor de email NFE | OPERACIONAL | — |
| SENHASERV | VARCHAR2(10) | Senha do servidor de email NFE | OPERACIONAL | — |
| DOMINIOSERV | VARCHAR2(150) | Domínio do servidor de email NFE | OPERACIONAL | — |
| NOMEREMETENTE | VARCHAR2(150) | Nome do remetente do servidor de email NFE | OPERACIONAL | — |
| EMAILREMETENTE | VARCHAR2(150) | Email do remetente do servidor de email NFE | OPERACIONAL | — |
| SERVIDORSMTP | VARCHAR2(150) | Endereço do servidor SMTP da NFE | OPERACIONAL | — |
| EMAILRESPOSTA | VARCHAR2(150) | Email para resposta do servidor NFE | OPERACIONAL | — |
| EMAILCOPIARESPOSTA | VARCHAR2(150) | Email de copia para resposta do servidor NFE | OPERACIONAL | — |
| PORTASERV | NUMBER(5,0) | Porta do servidor NFE | OPERACIONAL | — |
| USUARIOPROXY | VARCHAR2(40) | Usuário do Proxy NFE | OPERACIONAL | — |
| SENHAPROXY | VARCHAR2(10) | Senha do Proxy NFE | OPERACIONAL | — |
| ENDERECOPROXY | VARCHAR2(150) | Endereço do Proxy NFE | OPERACIONAL | — |
| PORTAPROXY | NUMBER(5,0) | Porta do Proxy NFE | OPERACIONAL | — |
| PROXNUMNFEIMPORTACAO | NUMBER(9,0) | Próximo número nota para envio de notas fiscais de importação em ambiente normal | OPERACIONAL | — |
| SERIENFEIMPORTACAO | VARCHAR2(3) | Série para envio de notas fiscal de importação em ambiente normal | OPERACIONAL | — |
| PROXNUMNFESCANIMPORTACAO | NUMBER(9,0) | Próximo número nota para envio de notas fiscais de importação em ambiente SCAN | OPERACIONAL | — |
| SERIENFESCANIMPORTACAO | VARCHAR2(3) | Série para envio de notas fiscal de importação em ambiente SCAN | OPERACIONAL | — |
| MATRICULASNGPC | NUMBER(8,0) | Matricula de usuário SNGPC | OPERACIONAL | — |
| MATRICULASNGPCANT | NUMBER(8,0) | Matricula de usuário SNGPC Anterior | OPERACIONAL | — |
| DTALTMATRICSNGPC | DATE | Data da Alteração da Matrícula do Usuário SNGPC | OPERACIONAL | — |
| DIREXPXMLSNGPC | VARCHAR2(200) | Diretório de Exportação do XML SNGPC | OPERACIONAL | — |
| DEPFECHADO | VARCHAR2(1) | Depósito fechado ou não | OPERACIONAL | — |
| CODGLN | NUMBER(13,0) | Global Localization Number | OPERACIONAL | — |
| CODGRUPOLOJA | NUMBER(6,0) | Grupo de Filiais classificadas como Lojas | OPERACIONAL | — |
| DATAHORA_PRIMEIRODOCUMENTO_ECF | VARCHAR2(19) | Data Hora Primeiro Doc. ECF | OPERACIONAL | — |
| TIPOFILIAL | VARCHAR2(1) | Informa se a filial é um CD ou uma loja  1=CD, 2=LOJA  Valor Default = "1" | OPERACIONAL | — |
| DIASCURVATURA | NUMBER(6,0) | Dias de Curvatura | OPERACIONAL | — |
| PERCEVOLUCAOABC | NUMBER(6,0) | Percentual de Evolução da Curva ABC | OPERACIONAL | — |
| PERCDECLINIOABC | NUMBER(6,0) | Percentual de Declinio da Curva ABC | OPERACIONAL | — |
| MIXMINIMO | NUMBER(6,0) | Quantidade mínima de mix que será utilizado na reposição de lojas | OPERACIONAL | — |
| MIXMAXIMO | NUMBER(6,0) | Quantidade máxima de mix que será utilizado na reposição de lojas | OPERACIONAL | — |
| QTMAXPEDIDO | NUMBER(6,0) | Quantidade máxima de itens do pedido de transferência | OPERACIONAL | — |
| ARREDONDAQTGIRODIA | VARCHAR2(1) | Arredonda o valor do campo PCEST.QTGIRODIA ao fazer o cálculo da recomposição de estoque. (S)im ou (N)ao. | OPERACIONAL | — |
| PERCPARTICIPACLASSEA | NUMBER(5,2) | Percentual minimo de participacao para o produto ser classificado na Classe A. | OPERACIONAL | — |
| PERCPARTICIPACLASSEB | NUMBER(5,2) | Percentual minimo de participacao para o produto ser classificado na Classe B. | OPERACIONAL | — |
| PERCPARTICIPASUBCLASSEA1 | NUMBER(5,2) | % minimo de participacao para o produto ser classificado na Classe A1. | OPERACIONAL | — |
| PERCPARTICIPASUBCLASSEB1 | NUMBER(5,2) | % minimo de participacao para o produto ser classificado na Classe B1. | OPERACIONAL | — |
| PERCPARTICIPASUBCLASSEA2 | NUMBER(5,2) | % minimo de participacao para o produto ser classificado na Classe A2. | OPERACIONAL | — |
| PERCPARTICIPASUBCLASSEB2 | NUMBER(5,2) | % minimo de participacao para o produto ser classificado na Classe B2. | OPERACIONAL | — |
| PERCPARTICIPASUBCLASSEA3 | NUMBER(5,2) | % minimo de participacao para o produto ser classificado na Classe A3. | OPERACIONAL | — |
| PERCPARTICIPASUBCLASSEB3 | NUMBER(5,2) | % minimo de participacao para o produto ser classificado na Classe B3. | OPERACIONAL | — |
| PERCPARTICIPASUBCLASSEC1 | NUMBER(5,2) | % minimo de participacao para o produto ser classificado na Sub-Classe C1. | OPERACIONAL | — |
| PERCPARTICIPASUBCLASSEC2 | NUMBER(5,2) | % minimo de participacao para o produto ser classificado na Sub-Classe C2. | OPERACIONAL | — |
| DIASPRAZOTRANSF | NUMBER(4,0) | Dias prazo transferência Filial Retira | OPERACIONAL | — |
| NSU | NUMBER(15,0) | Número Sequencial Único | OPERACIONAL | — |
| DTULTCONSULTAMANIF | DATE | Data da ultima consulta das notas destinatario | OPERACIONAL | — |
| PERCMINDIFPRODSIMIL | NUMBER(8,4) | % MIn. Dif. P.Venda do prod. similar | OPERACIONAL | — |
| PROXNUMMDFE | NUMBER(10,0) | Proximo numero de MDF-e | OPERACIONAL | — |
| SERIEMDFE | VARCHAR2(3) | Serie MDF-e | OPERACIONAL | — |
| CONTROLENFEPORROTA | VARCHAR2(1) | Controlar NF-e Manifesto (tv 14) por rota | OPERACIONAL | — |
| EMPRESAGRANDEPORTE | VARCHAR2(1) | Define se a empresa é de grande porte. | OPERACIONAL | — |
| ENDERECOCOMP | VARCHAR2(60) | Endereço Complementar será utilizado para envio do sped fiscal | OPERACIONAL | — |
| FIID | VARCHAR2(50) | Identificação do modulo no FLUIG Identity | OPERACIONAL | — |
| CODNATUREZAJURIDICA | NUMBER(4,0) | Código da Natureza Jurídica. | OPERACIONAL | — |
| CODCNAEFISCAL | NUMBER(7,0) | Código do CNAE Fiscal | OPERACIONAL | — |
| COMPLEMENTOENDERECO | VARCHAR2(50) | Complemento do endereço da filial. | OPERACIONAL | — |
| UTILIZAKITABERTO | VARCHAR2(1) | Indica se utiliza o processo de kit aberto | OPERACIONAL | — |
| CGCAUTORIZAXML | VARCHAR2(14) | CGC autorizado para baixa XML | OPERACIONAL | — |
| CONTROLENFEPORSERIEDEPOFECHADO | VARCHAR2(1) | Utiliza controle de série deposito fechado | OPERACIONAL | — |
| PROXNUMNOTAREMDEP | NUMBER(10,0) | Próx. Num Remessa Dep | OPERACIONAL | — |
| SERIEREMDEP | VARCHAR2(3) | Série Remessa Dep | OPERACIONAL | — |
| FILIALCONTRATANTESERASA | VARCHAR2(1) | Define se a filial é a Contratante do Serasa | OPERACIONAL | — |
| SEQUENCIACRC | VARCHAR2(20) | Sequencia do CRC | OPERACIONAL | — |
| DTVALIDADEDHPC | DATE | Dt. Validade DHPC | OPERACIONAL | — |
| USARFWINTHOR | VARCHAR2(1) | Confirmar se a filial usa ou não RF no winthor | OPERACIONAL | — |
| DTVIRADARF | DATE | Data de virada para utilização do RF no Winthor | OPERACIONAL | — |
| PROXNUMRPS | NUMBER(10,0) | Proximo Numero RPS | OPERACIONAL | — |
| SERIERPS | VARCHAR2(3) | Serie RPS | OPERACIONAL | — |
| CODIGOTSS | VARCHAR2(20) | Codigo TSS | OPERACIONAL | — |
| UTILIZATSS | VARCHAR2(1) | Utiliza TSS | OPERACIONAL | — |
| INFOAMBIENTEINTEGRADOTSS | VARCHAR2(1) | Informação do Ambiente Integrada ao TSS | OPERACIONAL | — |
| INFOCERTIFICADOINTEGRADOTSS | VARCHAR2(1) | Informação do certificado integrada ao TSS | OPERACIONAL | — |
| SENHACERTIFICADO | VARCHAR2(50) | Senha certificado A1 envio dados Bloco X PAF-ECF | OPERACIONAL | — |
| CODFILIALENTCUSTO | VARCHAR2(2) | Código de filial de entrada do custo | OPERACIONAL | — |
| CODFILIALENTRADA | VARCHAR2(2) | Define o código da filial de entrada no deposito | OPERACIONAL | — |
| IDTOKENCERTIFICADOA1 | VARCHAR2(50) | Id Token Certificado A1 | OPERACIONAL | — |
| TOKENCERTIFICADOA1 | VARCHAR2(50) | Token Certificado A1 | OPERACIONAL | — |
| CERTIFICADOA1 | BLOB | Certificado A1 | OPERACIONAL | — |
| VERSAOLAYOUTNFCE | VARCHAR2(4) | Define se a 2097 e 2075 irá utilizar versão 3.10 ou 4.0 da NFC-e | OPERACIONAL | — |
| UTILIZARECALCULOSTCHECKOUT | VARCHAR2(1) | HABILITA PROCESSO RECALCULO ST NO CHECKOUT | OPERACIONAL | — |
| CODIGONACIONALOBRAS | VARCHAR2(14) | Código Nacional de Obras | OPERACIONAL | — |
| VERSAOQRCODE | VARCHAR2(4) | Versão qrcode nfc-e | OPERACIONAL | — |
| CODFILIALCIASHOP | NUMBER(22,0) | ID da filial e-commerce Ciashop | OPERACIONAL | — |
| CONTRATANTESERASA | VARCHAR2(1) | Filial é contratante do Serasa | OPERACIONAL | — |
| CODFILIALRETIRAREPLOJA | VARCHAR2(2) | Código da Filial Retira da Loja | OPERACIONAL | — |
| LOJAREALIZAREPOSICAO | VARCHAR2(1) | Loja realiza reposição | OPERACIONAL | — |
| PROXCODDEPOSITO | NUMBER(10,0) | Próximo número de Depósito da Filial | OPERACIONAL | — |
| CODIGORNTRC | VARCHAR2(30) | Código RNTRC referente ao emitente | OPERACIONAL | — |
| CODCONTROLEIMS | NUMBER(1,0) | Sem descrição | OPERACIONAL | — |
| PROXNUMNOTAAJUSTE | NUMBER(10,0) | Próximo número para notas de ajuste | OPERACIONAL | — |
| SERIENFEAJUSTE | VARCHAR2(3) | Serie para notas fiscais de ajuste | OPERACIONAL | — |
| UTILIZACONCENTRADORPDV | VARCHAR2(1) | Utiliza concentrador nos PDVs | OPERACIONAL | — |
| UTILIZAPAYMENTHUB | VARCHAR2(1) | Utiliza Payment Hub | OPERACIONAL | — |
| HUBUSERNAME | VARCHAR2(50) | Usuario Payment Hub | OPERACIONAL | — |
| HUBPASSWORD | VARCHAR2(50) | Senha Payment Hub | OPERACIONAL | — |
| HUBCLIENTID | VARCHAR2(100) | Client ID Payment Hub | OPERACIONAL | — |
| HUBCLIENTSECRET | VARCHAR2(100) | Client Secret Payment Hub | OPERACIONAL | — |
| HUBAPI | VARCHAR2(200) | URL API Payment Hub | OPERACIONAL | — |
| HUBTOKEN | VARCHAR2(200) | URL Token Payment Hub | OPERACIONAL | — |
| MAXNSUSEFAZ | NUMBER(15,0) | Sem descrição | OPERACIONAL | — |
| STATUSULTCONSULTANSUSEFAZ | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| ESTOQUEHASH | VARCHAR2(64) | Valor Hash da atualização diária do estoque | OPERACIONAL | — |
| HUBNUMCAIXAPADRAO | NUMBER(4,0) | Caixa padrão para Pagamento Digital | OPERACIONAL | — |
| DTINICIOLICENCAPDV | DATE | Data de início validação licença de pdv | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| IRREGULARIDADECADSEFAZ | VARCHAR2(3) | Situação Cadastral do certificado do cliente na SEFAZ | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| DTULTALTER | DATE | Data de alteração | OPERACIONAL | — |
| CODFILIALINTEGRACAO | NUMBER(3,0) | Código da Filial Integração | OPERACIONAL | — |
| CONTRATOSERASA | VARCHAR2(1) | Campo para descrição do tipo de contrato Serasa | OPERACIONAL | — |
| RAZAOSOCIALRESPTEC | VARCHAR2(60) | Razão Social do responsável técnico do ERP\t | OPERACIONAL | — |
| CNPJRESPTEC | VARCHAR2(14) | CNPJ do responsável técnico do ERP\t | OPERACIONAL | — |
| TELEFONERESPTEC | VARCHAR2(14) | Telefone do responsável técnico do ERP\t | OPERACIONAL | — |
| EMAILRESPTEC | VARCHAR2(60) | Email do responsável técnico do ERP\t | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data alteracao | OPERACIONAL | — |
| STATUSULTCONSULTANSUSEFAZCTE | VARCHAR2(4) | Status da ultima consulta de NSU na Sefaz para CTe | OPERACIONAL | — |
| NSUCTE | NUMBER(15,0) | NSU de CTe | OPERACIONAL | — |
| MAXNSUSEFAZCTE | NUMBER(15,0) | Máximo nsu na Sefaz para CTe | OPERACIONAL | — |
| DTULTCONSULTACTESDESTINADOS | DATE | Data da última consulta de CTes destinados | OPERACIONAL | — |
| QTMINMODULO | NUMBER(4,2) | Quantidade mínima de itens por módulo para ordem de separação (referente ao processo da rotina 940) | OPERACIONAL | — |
| CONTROLENFECHMORADIA | VARCHAR2(1) | Indica se controla numerador de NFe para venda com pagamento em cheque moradia | OPERACIONAL | — |
| PROXNUMNFECHMORADIA | NUMBER(10,0) | Sequencia de nota para pagamento com cheque moradia | OPERACIONAL | — |
| SERIENFECHMORADIA | VARCHAR2(3) | Serie de nota para pagamento com cheque moradia | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Filiais ativas:** filtre `F.DTEXCLUSAO IS NULL AND F.CODIGO < 99` (a coluna `CODIGO` em `PCFILIAL` é referenciada como `CODFILIAL` nas demais tabelas `PC*`).

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
