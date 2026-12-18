# 📊 Tabela: PCTRIBUT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODST | NUMBER(4,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| IVA | NUMBER(8,4) | Iva | OPERACIONAL | — |
| ALIQICMS1 | NUMBER(8,4) | 1 | OPERACIONAL | — |
| ALIQICMS2 | NUMBER(8,4) | 4 | OPERACIONAL | — |
| IVATAB | NUMBER(8,4) | % IVA Subst.Tributária | OPERACIONAL | — |
| ALIQICMS1TAB | NUMBER(8,4) | Aliq. Icms 1 (Interna) | OPERACIONAL | — |
| ALIQICMS2TAB | NUMBER(8,4) | Aliq. Icms 2 (Externa) | OPERACIONAL | — |
| PERDESTAB | NUMBER(8,4) | % Desc. Tabela | OPERACIONAL | — |
| PERDESCCUSTO | NUMBER(8,4) | % Desc. Custo | OPERACIONAL | — |
| PAUTA | NUMBER(18,6) | 8 | OPERACIONAL | — |
| PAUTATAB | NUMBER(18,6) | Vl. Pauta | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situação Tributária Pessoa Juridica | OPERACIONAL | — |
| INDICEST | NUMBER(8,4) | Indicest | OPERACIONAL | — |
| CODICM | NUMBER(8,4) | % ICMS NF | OPERACIONAL | — |
| CODICMTAB | NUMBER(8,4) | % Impostos CMV | OPERACIONAL | — |
| PERCBASERED | NUMBER(8,4) | % Base Red. ICMS | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(40) | Descrição | OPERACIONAL | — |
| CODICMANTECIPADO | NUMBER(8,4) | Codicmantecipado | OPERACIONAL | — |
| OBS | VARCHAR2(100) | Pessoa juridica - mensagem 1 | OPERACIONAL | — |
| CALCBCICMSNF | VARCHAR2(1) | Calcbcicmsnf | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | CodFiscal Venda Estadual | OPERACIONAL | — |
| CODFISCALINTER | NUMBER(8,0) | CodFiscal Venda Interestadual | OPERACIONAL | — |
| CODICMTRANSF | NUMBER(8,4) | % ICMS Transferencia | OPERACIONAL | — |
| SITTRIBUTTRANSF | VARCHAR2(3) | Sittributtransf | OPERACIONAL | — |
| CALCSTTRANSF | VARCHAR2(1) | Calcsttransf | OPERACIONAL | — |
| IVATRANSF | NUMBER(8,4) | % IVA Transferencia | OPERACIONAL | — |
| PAUTATRANSF | NUMBER(8,4) | Valor Pauta Transferencia | OPERACIONAL | — |
| ALIQICMS1TRANSF | NUMBER(8,4) | Aliq. ICMS Transf 1 (interna) | OPERACIONAL | — |
| ALIQICMS2TRANSF | NUMBER(8,4) | Aliq. ICMS Transf 2 (externa) | OPERACIONAL | — |
| CODICMPF | NUMBER(8,4) | % ICMS PF | OPERACIONAL | — |
| CODICMPRODRURAL | NUMBER(10,4) | % ICMS Prod. Rural | OPERACIONAL | — |
| CODICMCONSUMIDOR | NUMBER(8,2) | Codicmconsumidor | OPERACIONAL | — |
| PERACRESCISMOPF | NUMBER(8,4) | % Acrésc. P. Física | OPERACIONAL | — |
| CODECF | VARCHAR2(4) | Código de ECF | OPERACIONAL | — |
| CODFISCALPF | NUMBER(8,0) | CodFiscal Pessoa Fisica Estadual | OPERACIONAL | — |
| CODFISCALINTERPF | NUMBER(8,0) | CodFiscal Pessoa Fisica Interestadual | OPERACIONAL | — |
| CODFISCALDEVCLI | NUMBER(8,0) | CodFiscal Dev. de Cliente Estadual | OPERACIONAL | — |
| CODFISCALDEVCLIINTER | NUMBER(8,0) | CodFiscal Dev. de Cliente Interestadual | OPERACIONAL | — |
| CODFISCALTRANSF | NUMBER(8,0) | CodFiscal Transferência (rot 316) Estadual | OPERACIONAL | — |
| CODFISCALTRANSFINTER | NUMBER(8,0) | CodFiscal Transferência (rot 316) Interestadual | OPERACIONAL | — |
| CODFISCALBONIFIC | NUMBER(8,0) | CodFiscal Bonificação Estadual | OPERACIONAL | — |
| CODFISCALBONIFICINTER | NUMBER(8,0) | CodFiscal Bonificação Interestadual | OPERACIONAL | — |
| CODFISCALDEVCLIBONIFIC | NUMBER(8,0) | CodFiscal Dev. de Client. Bonific. Estadual | OPERACIONAL | — |
| CODFISCALDEVCLIBONIFICINTER | NUMBER(8,0) | CodFiscal Dev. de Client. Bonific. Interestadual | OPERACIONAL | — |
| CODFISCALDEVCLIPRONTAENT | NUMBER(8,0) | CodFiscal Dev. Manifesto Estadual | OPERACIONAL | — |
| CODFISCALDEVCLIPRONTAENTINTER | NUMBER(8,0) | CodFiscal Dev. Manifesto Interestadual | OPERACIONAL | — |
| CODFISCALPRONTAENT | NUMBER(8,0) | CodFiscal Manifesto Estadual | OPERACIONAL | — |
| CODFISCALPRONTAENTINTER | NUMBER(8,0) | CodFiscal Manifesto Interestadual | OPERACIONAL | — |
| IVAFONTE | NUMBER(8,4) | % IVA Fonte | OPERACIONAL | — |
| ALIQICMS1FONTE | NUMBER(8,4) | Aliq. Icms 1 Fonte | OPERACIONAL | — |
| ALIQICMS2FONTE | NUMBER(8,4) | Aliq. Icms 2 Fonte | OPERACIONAL | — |
| OBSPF | VARCHAR2(100) | Pessoa física - mensagem 1 | OPERACIONAL | — |
| CALCBASEREDICMSTRANSF | VARCHAR2(1) | Calc. da Base Red.ICMS da Transferência | OPERACIONAL | — |
| PERDESCSUFRAMA | NUMBER(8,4) | % Desc. Suframa | OPERACIONAL | — |
| SITTRIBUTTRANSFENT | VARCHAR2(3) | Sittributtransfent | OPERACIONAL | — |
| PERBASEREDTRANSFENT | NUMBER(8,4) | % Base Rec. ICMS Transferencia Entrada | OPERACIONAL | — |
| CODFISCALINTERNASC | NUMBER(8,0) | CodFiscal Venda Internacional | OPERACIONAL | — |
| CODFISCALINTERNASCPF | NUMBER(8,0) | CodFiscal Pessoa Fisica Internacional | OPERACIONAL | — |
| CODFISCALDEVCLIINTERNASC | NUMBER(8,0) | CodFiscal Dev. de Cliente Internacional | OPERACIONAL | — |
| CODFISCALTRANSFINTERNASC | NUMBER(8,0) | CodFiscal Transferência (rot 316) Internacional | OPERACIONAL | — |
| CODFISCALBONIFICINTERNASC | NUMBER(8,0) | CodFiscal Bonificação Internacional | OPERACIONAL | — |
| CODFISCALDEVCLIBONINTERNASC | NUMBER(8,0) | CodFiscal Dev. de Client. Bonific. Internacional | OPERACIONAL | — |
| CODFISCALDEVCLIPROENTINTERNASC | NUMBER(8,0) | CodFiscal Dev. Manifesto Internacional | OPERACIONAL | — |
| CODFISCALPRONTAENTINTERNASC | NUMBER(8,0) | CodFiscal Manifesto Internacional | OPERACIONAL | — |
| SITTRIBUTPF | VARCHAR2(3) | Situação tributária pessoa física | OPERACIONAL | — |
| PERDESCICMISENCAO | NUMBER(8,4) | % Desc. ICMS Isenção | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Codfuncultalter | OPERACIONAL | — |
| DTULTALTER | DATE | Dtultalter | OPERACIONAL | — |
| CODFISCALVENDACONSIG | NUMBER(10,0) | CodFiscal Venda Consignada Estadual | OPERACIONAL | — |
| CODFISCALVENDACONSIGINTER | NUMBER(10,0) | CodFiscal Venda Consignada Interestadual | OPERACIONAL | — |
| CODFISCALVENDACONSIGINTERNASC | NUMBER(10,0) | CodFiscal Venda Consignada Internacional | OPERACIONAL | — |
| OBSTRANSF | VARCHAR2(100) | Transferência | OPERACIONAL | — |
| CODFISCALVENDAENTFUT | NUMBER(8,0) | CodFiscal Venda Ent. Futura Estadual | OPERACIONAL | — |
| CODFISCALVENDAENTFUTINTER | NUMBER(8,0) | CodFiscal Venda Ent. Futura Interestadual | OPERACIONAL | — |
| CODFISCALSIMPENTFUT | NUMBER(8,0) | CodFiscal Simples Entrega Futura Estadual | OPERACIONAL | — |
| CODFISCALSIMPENTFUTINTER | NUMBER(8,0) | CodFiscal Simples Entrega Futura Interestadual | OPERACIONAL | — |
| CODFISCALMERCCONSIG | NUMBER(8,0) | CodFiscal Venda Merc. Consignada Estadual | OPERACIONAL | — |
| CODFISCALMERCCONSIGINTER | NUMBER(8,0) | CodFiscal Venda Merc. Consignada Interestadual | OPERACIONAL | — |
| CODFISCALMERCCONSIGINTERNASC | NUMBER(8,0) | CodFiscal Venda Merc. Consignada Internacional | OPERACIONAL | — |
| PERCBASEREDCONSUMIDOR | NUMBER(8,4) | % Base Red. ICMS Consumidor Final | OPERACIONAL | — |
| OBS2 | VARCHAR2(100) | Pessoa jurídica - mensagem 2 | OPERACIONAL | — |
| OBSPF2 | VARCHAR2(100) | Pessoa física - mensagem 2 | OPERACIONAL | — |
| PERBASEREDNRPA | NUMBER(8,4) | % Base Red. ICMS NRPA | OPERACIONAL | — |
| SITTRIBUTNRPA | VARCHAR2(3) | Situação tributária NRPA | OPERACIONAL | — |
| CODICMNRPA | NUMBER(8,4) | Codicmnrpa | OPERACIONAL | — |
| CODICMTABNRPA | NUMBER(8,4) | Codicmtabnrpa | OPERACIONAL | — |
| PERACRESCIMONRPA | NUMBER(8,4) | Peracrescimonrpa | OPERACIONAL | — |
| CODFISCALDEVTRANSF | NUMBER(8,0) | CodFiscal Dev. Transf. | OPERACIONAL | — |
| CODFISCALDEVTRANSFINTER | NUMBER(8,0) | CodFiscal Dev. Transf. Interestadual | OPERACIONAL | — |
| UTILIZAPERCBASEREDPF | VARCHAR2(1) | Usa % Base Red. p/ Pessoa Física | OPERACIONAL | — |
| USAREDBASEICMSFONTEST | VARCHAR2(1) | Usaredbaseicmsfontest | OPERACIONAL | — |
| APLICAACRESCPJISENTA | VARCHAR2(1) | Aplica Acrésc. de PF p/ PJ Isenta? | OPERACIONAL | — |
| TIPOCALCULOGNRE | VARCHAR2(1) | Tipocalculognre | OPERACIONAL | — |
| TIPOCALCULOGNRETAB | VARCHAR2(1) | Tipo de Cálculo GNRE | OPERACIONAL | — |
| PERCBASEREDST | NUMBER(8,4) | % Red. Base Cálc. ST | OPERACIONAL | — |
| PERCBASEREDSTFONTE | NUMBER(8,4) | % Red. Base Cálc. ST Fonte | OPERACIONAL | — |
| PERCBASEREDSTTRANSF | NUMBER(8,4) | % Red. Base Calc. ST | OPERACIONAL | — |
| CODFISCALVENDAPRONTAENT | NUMBER(8,0) | CodFiscal Venda de Manifesto Estadual | OPERACIONAL | — |
| CODFISCALVENDAPRONTAENTINTER | NUMBER(8,0) | CodFiscal Venda de Manifesto Interestadual | OPERACIONAL | — |
| ALIQISS | NUMBER(8,4) | % Aliquota ISS | OPERACIONAL | — |
| CODFISCALDEVMERCCONSIG | NUMBER(8,0) | CodFiscal Dev. Merc. Consig. Estadual | OPERACIONAL | — |
| CODFISCALDEVMERCCONSIGINTER | NUMBER(8,0) | CodFiscal Dev. Merc. Consig. Interestadual | OPERACIONAL | — |
| PERDESCREPASSE | NUMBER(8,4) | Perdescrepasse | OPERACIONAL | — |
| CODICMTABPF | NUMBER(8,4) | % Impostos CMV PF | OPERACIONAL | — |
| CODFISCALISENTOST | NUMBER(8,0) | CodFiscal Venda p/ Isento ST Estadual | OPERACIONAL | — |
| CODFISCALISENTOSTINTER | NUMBER(8,0) | CodFiscal Venda p/ Isento ST Interestadual | OPERACIONAL | — |
| CODFISCALISENTOSTINTERNASC | NUMBER(8,0) | CodFiscal Venda p/ Isento ST Internacional | OPERACIONAL | — |
| SITTRIBUTISENTOST | VARCHAR2(3) | Situação tributária isento ST | OPERACIONAL | — |
| PERCACRESCBASEPFEST | NUMBER(8,4) | % acréscimo base ICMS estadual para pessoa física | OPERACIONAL | — |
| CODFISCALDEVISENTOST | NUMBER(8,0) | CodFiscal Dev. Cli. Isento ST Estadual | OPERACIONAL | — |
| CODFISCALDEVISENTOSTINTER | NUMBER(8,0) | CodFiscal Dev. Cli. Isento ST Interestadual | OPERACIONAL | — |
| CODFISCALDEVISENTOSTINTERNASC | NUMBER(8,0) | CodFiscal Dev. Cli. Isento ST Internacional | OPERACIONAL | — |
| USAPERCBASEREDHOSP | VARCHAR2(1) | Usapercbaseredhosp | OPERACIONAL | — |
| USAPERCBASEREDFARMA | VARCHAR2(1) | Usapercbaseredfarma | OPERACIONAL | — |
| USAPERCBASEREDOPF | VARCHAR2(1) | Usapercbaseredopf | OPERACIONAL | — |
| USAPERCBASEREDOPE | VARCHAR2(1) | Usapercbaseredope | OPERACIONAL | — |
| USAPERCBASEREDOPM | VARCHAR2(1) | Usapercbaseredopm | OPERACIONAL | — |
| USAPERCBASEREDASSOC | VARCHAR2(1) | Usapercbaseredassoc | OPERACIONAL | — |
| USAPERCBASEREDDIST | VARCHAR2(1) | Usapercbasereddist | OPERACIONAL | — |
| PERDESCPISSUFRAMA | NUMBER(8,4) | Perdescpissuframa | OPERACIONAL | — |
| USAPERCBASEREDMEDICO | VARCHAR2(1) | Usapercbaseredmedico | OPERACIONAL | — |
| NUMSEQATU | NUMBER | Numseqatu | OPERACIONAL | — |
| CODFISCALTRANSFENT | NUMBER(8,0) | CFOP de Entrada Estadual | OPERACIONAL | — |
| CODFISCALTRANSFENTINTER | NUMBER(8,0) | CFOP de Entrada Interestadual | OPERACIONAL | — |
| USAVALORULTENTBASEST | VARCHAR2(1) | Utilizar Valor da Última Entrada como Base ST (Decreto Nº 40.016/2006 RJ.) | OPERACIONAL | — |
| CODFISCALTROCA | NUMBER(8,0) | CodFiscal Troca de Mercadoria Estadual | OPERACIONAL | — |
| CODFISCALTROCAINTER | NUMBER(8,0) | CodFiscal Troca de Mercadoria Interestadual | OPERACIONAL | — |
| CODFISCALTROCAINTERNASC | NUMBER(8,0) | CodFiscal Troca de Mercadoria Internacional | OPERACIONAL | — |
| CODFISCALSRESTSR | NUMBER(8,0) | CFOP Simples Remessa Estadual\|Código Fiscal de Simples Remessa para Operações Estaduais (dentro do estado). | OPERACIONAL | — |
| CODFISCALSRINTE | NUMBER(8,0) | CFOP Simples Remessa Interestadual\|Código Fiscal de Simples Remessa para Operações Interestaduais (fora do estado) | OPERACIONAL | — |
| CODFISCALSREXT | NUMBER(8,0) | CFOP Simples Remessa Exterior\|Código Fiscal de Simples Remessa para Operações no Exterior (fora do país) | OPERACIONAL | — |
| ALIQSTSAIDA | NUMBER(8,4) | Alíquota de Substituição Tributária para uso em casos de redução de base de st conforme legilasção estadual, como exemplo legislação do estado de Alagoas. | OPERACIONAL | — |
| ALIQSTSAIDAPF | NUMBER(8,4) | Alíquota de Substituição Tributária para pessoa física para uso em casos de redução de base de st conforme legilasção estadual, como exemplo legislação do estado de Alagoas. | OPERACIONAL | — |
| PERCIVAMEX | NUMBER(8,4) | Utilizado no cálculo do IVA (México) | OPERACIONAL | — |
| MENSAGEMNRPA | VARCHAR2(100) | Mensagem de vendas para clientes com regime especial NRPA. | OPERACIONAL | — |
| PERCBASECALCREPASSE | NUMBER(18,6) | Valor do percentual base de cálculo de repasse. | OPERACIONAL | — |
| PERCBASEREDTRANFSAID | NUMBER(8,4) | Valor do percentual base de redução do ICMS de transferência de saída. | OPERACIONAL | — |
| DESCICMSREDUZBASEICMS | VARCHAR2(1) | Indica se o percentual de desconto do ICMS reduz a base do ICMS. | OPERACIONAL | — |
| PERCAGREGADORST | NUMBER(8,4) | Percentual agregador a ser utilizado no cálculo do ST, porém somente quando o estado de origem do produto(Lote) seja igual ao estado da filial de venda. | OPERACIONAL | — |
| PERPAUTAICMS | NUMBER(18,6) | %Pauta ICMS Estadual: Este campo altera a forma de cálculo da base de ICMS estadual para cliente contribuinte (PCCLIENT.CONTRIBUINTE = [S]). | OPERACIONAL | — |
| PERPAUTAICMSINTER | NUMBER(18,6) | Este campo altera a forma de cálculo da base de ICMS interestadual para cliente contribuinte (PCCLIENT.CONTRIBUINTE = [S]). | OPERACIONAL | — |
| PERCBASEREDADICIONAL | NUMBER(18,6) | Este campo permite informar apenas para impressão nos dados adicionais da nota fiscal, qual seria a redução de base de ICMS, quando usada pauta de ICMS. | OPERACIONAL | — |
| PERCBASEREDADICIONALINTER | NUMBER(18,6) | Este campo permite informar apenas para impressão nos dados adicionais da nota fiscal, qual seria a redução de base de ICMS, quando usada pauta de ICMS. | OPERACIONAL | — |
| USACFOPBNFPARABRINDE | VARCHAR2(1) | Utiliza CFOP de bonificação para brinde. | OPERACIONAL | — |
| PERDESCCUSTOTRANSF | NUMBER(8,4) | % Desconto custo transferência. | OPERACIONAL | — |
| PAGTONOMEDOCLIENTE | VARCHAR2(1) | Indicação para efetuar pagamento em nome do cliente, quando Tipo Cálculo GNRE é Próprio. | OPERACIONAL | — |
| USAVALORULTENTBASEST2 | VARCHAR2(1) | Usar valor ultima entrada p/ cálculo do ICMS a ser deduzido do valor do ST. | OPERACIONAL | — |
| OBSTRIBUT_GNRE | VARCHAR2(80) | Indica a observação GNRE. | OPERACIONAL | — |
| MOSTRARPVENDASEMST | VARCHAR2(1) | Mostrar o Preço de Venda sem ICMS Substituição.\|. | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(8,4) | Percentual de diferença de tributação. | OPERACIONAL | — |
| OBSSUFRAMA | VARCHAR2(80) | Observação cliente suframa. | OPERACIONAL | — |
| CODFISCALTRANSFF | NUMBER(8,0) | Indica o CFOP de devolução de transf. entre filiais na mesma UF | OPERACIONAL | — |
| CODFISCALTRANSFFINTER | NUMBER(8,0) | Indica o CFOP de devolução de transf. entre filiais em UF diferentes | OPERACIONAL | — |
| CODFISCALTRANSFFINTERNASC | NUMBER(8,0) | Indica o CFOP de devolução de transf. entre filiais Internacionais | OPERACIONAL | — |
| CODFISCALDEVTRANSFENTINTER | NUMBER(8,0) | Indica CFOP de devolução de transf. interestadual. | OPERACIONAL | — |
| CODFISCALDEVTRANSFENT | NUMBER(8,0) | Indica CFOP de devolução de transf. dentro do estado | OPERACIONAL | — |
| CALCULARICMSSITTRIBUT060 | VARCHAR2(1) | Indica se calcula ICMS para sittribut 060. | OPERACIONAL | — |
| CODFISCALBROKERENT | NUMBER(8,0) | Indica o CFOP de entrada do broker. | OPERACIONAL | — |
| CODFISCALBROKERSAID | NUMBER(8,0) | Indica o CFOP de saída no broker. | OPERACIONAL | — |
| CODFISCALBROKERDEVENT | NUMBER(8,0) | Indica o CFOP de entrada por devolução no broker. | OPERACIONAL | — |
| CODFISCALBROKERDEVSAID | NUMBER(8,0) | Indica o CFOP de saída por devolução no broker. | OPERACIONAL | — |
| CODFISCALCONSIG | NUMBER(8,0) | Indica o código fiscal venda estadual de produtos em consignação. | OPERACIONAL | — |
| CODFISCALCONSIGINTER | NUMBER(8,0) | Indica o código fiscal venda interestadual de produtos em consignação. | OPERACIONAL | — |
| CODFISCALCONSIGINTERNAC | NUMBER(8,0) | Indica o código fiscal venda internacional de produtos em consignação. | OPERACIONAL | — |
| PERACRESCIMOFUNCEP | NUMBER(8,4) | Indica o percentual de acréscimo FUNCEP. | OPERACIONAL | — |
| PERACRESCIMOCUSTO | NUMBER(8,4) | Indica o percentual de acréscimo sobre custo. | OPERACIONAL | — |
| CODFISCALTV9 | NUMBER(8,0) | Indica o código fiscal venda TV9. | OPERACIONAL | — |
| CODFISCALINTERTV9 | NUMBER(8,0) | Indica o código fiscal interestadual venda TV9. | OPERACIONAL | — |
| CODFISCALINTERNASCTV9 | NUMBER(8,0) | Indica o código fiscal internacional venda TV9. | OPERACIONAL | — |
| PERCDESCPIS | NUMBER(12,4) | Indica o % de desconto PIS. | OPERACIONAL | — |
| PERCDESCCOFINS | NUMBER(12,4) | Indica o % de desconto COFINS. | OPERACIONAL | — |
| PAGTONOMEDOREMETENTE | VARCHAR2(1) | Indica efetuar pagto. no nome do remetente. | OPERACIONAL | — |
| PERCDIFALIQUOTASTAB | NUMBER(8,4) | Indica % diferencial de alíquotas. | OPERACIONAL | — |
| CODFISCALTRANSFSAIDAEST | NUMBER(8,0) | Código fisca de Saída Interestadual. | OPERACIONAL | — |
| CODFISCALTRANSFSAIDAINT | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PERACRESCIMOPF | NUMBER(6,2) | Indica o percentual de acréscimo pessoa física. | OPERACIONAL | — |
| PERCACRESCBASEPFINT | NUMBER(8,4) | Indica o percentual de acrescimo base de ICMS interestadual pessoa física. | OPERACIONAL | — |
| PERCICMSCOMPLEMENTAR | NUMBER(8,4) | % de acréscimo complementar. | OPERACIONAL | — |
| PERCACREPFVLACIMAPERMITIDO | NUMBER(6,2) | % de acréscimo para pessoa física quando valor total da NF for acima de X reais. | OPERACIONAL | — |
| ALIQUOTAICMSENTTRANSF | NUMBER(8,4) | Alíquota de ICMS para entrada de mercadoria de transferencia. | OPERACIONAL | — |
| CODFISCALTRIANGULAR | NUMBER(8,0) | Código fiscal venda triangular estadual. | OPERACIONAL | — |
| CODFISCALTRIANGULARINTER | NUMBER(8,0) | Código fiscal venda triangular interestadual. | OPERACIONAL | — |
| CODFISCALTRIANGULARINTERNASC | NUMBER(8,0) | Código fiscal venda triangular internacional. | OPERACIONAL | — |
| OBS_INFORMATIVO | VARCHAR2(2000) | Observação informativo. | OPERACIONAL | — |
| CODECFFUNCEP | VARCHAR2(4) | Fundo Nacional para Erradicação da Pobreza. | OPERACIONAL | — |
| VLPAUTASEMIVA | NUMBER(8,4) | Valor de pauta sem iva. | OPERACIONAL | — |
| PERCIVAPAUTA | NUMBER(8,4) | Percentual de iva e pauta. | OPERACIONAL | — |
| USAPAUTASEMIVA | VARCHAR2(1) | Usa pauta sem iva. | OPERACIONAL | — |
| MENSAGEM2 | VARCHAR2(200) | Descrição detalhada da figurada tributária. | OPERACIONAL | — |
| PERCREDPVENDASIMPLESNAC | NUMBER(8,4) | Percentual de redução preço de venda optante simples nacional. | OPERACIONAL | — |
| OBSSIMPLES | VARCHAR2(100) | Observação simples nacional. | OPERACIONAL | — |
| CODFISCALTRIANGULARPF | NUMBER(8,0) | Cód. Fiscal Triangular Pessoa Fisica. | OPERACIONAL | — |
| CODFISCALTRIANGULARINTERPF | NUMBER(8,0) | Cód. Fiscal Triangular Interestadual Pessoa Fisica. | OPERACIONAL | — |
| CODFISCALTRIANGULARINTERNASCPF | NUMBER(8,0) | Cód. Fiscal Triangular Interna Pessoa Fisica. | OPERACIONAL | — |
| PERDIFEREIMENTOICMS | NUMBER(8,4) | Percentual Diferimento Icms. | OPERACIONAL | — |
| SITTRIBUTTV7 | VARCHAR2(3) | Código de situação tributária do tipo de venda 7 | OPERACIONAL | — |
| USABASEICMSREDUZIDA | VARCHAR2(1) | Usa base de ICMS reduzida para calcular ST | OPERACIONAL | — |
| CODFISCALDEVCLIPFINTER | NUMBER(8,0) | Código fiscal devolução cliente pessoa fisica interestadual | OPERACIONAL | — |
| CODFISCALDEVCLIPFINTERNASC | NUMBER(8,0) | Código fiscal devolução cliente pessoa fisica internacional | OPERACIONAL | — |
| USAPMCBASEST | VARCHAR2(1) | Utilizar PMC (Preço Máximo ao Consumidor) como Base ST (Decreto 47.363) | OPERACIONAL | — |
| CODFISCALDEVCLIPF | NUMBER(8,0) | Código fiscal devolução cliente pessoa fisica | OPERACIONAL | — |
| REDUZBASEICMDECRETOMARANHAO | VARCHAR2(1) | Aplica redução de base de calculo ICMS decreto 20.969/2004 - MA | OPERACIONAL | — |
| PAGTONOMEDESTTRANSFTAB | VARCHAR2(1) | Efetuar pagamento em nome do destinatário futuro | OPERACIONAL | — |
| PAGTONOMEDESTTRANSF | VARCHAR2(1) | Efetuar pagamento em nome do destinatário | OPERACIONAL | — |
| PAGTONOMEREMETTRANSFTAB | VARCHAR2(1) | Efetuar pagmento em nome do remetente futuro | OPERACIONAL | — |
| PAGTONOMEREMETTRANSF | VARCHAR2(1) | Efetuar pagmento em nome do remetente | OPERACIONAL | — |
| TIPOCALCULOGNRETRANSFTAB | VARCHAR2(1) | Tipo calculo GNRE transferencias futuro | OPERACIONAL | — |
| TIPOCALCULOGNRETRANSF | VARCHAR2(1) | Tipo calculo GNRE transferencias futuro | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(255) | Código MD-5 | OPERACIONAL | — |
| CODFISCALSAIDBENEFEST | NUMBER(8,0) | CFOP de Saída Beneficiamento Estadual. | OPERACIONAL | — |
| CODFISCALSAIDBENEFINTEREST | NUMBER(8,0) | CFOP de Saída Beneficiamento Interestadual. | OPERACIONAL | — |
| CODFISCALSAIDBENEFINTERNAC | NUMBER(8,0) | CFOP de Saída Beneficiamento Internacional. | OPERACIONAL | — |
| CODFISCALENTBENEFICEST | NUMBER(8,0) | CFOP de Entrada Beneficiamento Estadual. | OPERACIONAL | — |
| CODFISCALENTBENEFICINTEREST | NUMBER(8,0) | CFOP de Entrada Beneficiamento Interestadual. | OPERACIONAL | — |
| CODFISCALENTBENEFINTERNAC | NUMBER(8,0) | CFOP de Entrada Beneficiamento Internancional. | OPERACIONAL | — |
| CODFISCALCONTAORDEM | NUMBER(8,0) | CFOP venda estadual conta e ordem. | OPERACIONAL | — |
| CODFISCALCONTAORDEMINTER | NUMBER(8,0) | CFOP venda interestadual conta e ordem. | OPERACIONAL | — |
| CODFISCALCONTAORDEMSIMPENT | NUMBER(8,0) | CFOP Simples entrega estadual conta e ordem. | OPERACIONAL | — |
| CODFISCALCONTAORDEMSIMPENTINTE | NUMBER(8,0) | CFOP Simples entrega interestadual conta e ordem. | OPERACIONAL | — |
| ZERARBASEICMSORGPUBSUFRAMA | VARCHAR2(1) | Zerar Base de Icms Orgão Público ou Suframados. | OPERACIONAL | — |
| UTILIZAPARCADICFECP | VARCHAR2(1) | Utilizar o pagamento  da parcela adicional do FECP(RESOLUÇÃO SEF N.º 6.556/RJ). | OPERACIONAL | — |
| ALIQICMSFECP | NUMBER(8,4) | Aliquota do FECP | OPERACIONAL | — |
| ISENTAICMSBONIFIC | VARCHAR2(1) | Isenta ICMS das bonificações(TV5) estaduais | OPERACIONAL | — |
| SITTRIBUTTV8 | VARCHAR2(3) | Situação Tributária das vendas Tipo 8 | OPERACIONAL | — |
| SITTRIBUTBONIFIC | VARCHAR2(3) | Situação Tributária das bonificações isentas. Utilizado quando a venda for tributada e a bonificação for Isenta | OPERACIONAL | — |
| CODFISCALENVCOMODATOEST | NUMBER(8,0) | Campo para armazenar  o CFOP de Envio  de Comodato - Estadual | OPERACIONAL | — |
| CODFISCALENVCOMODATOINTER | NUMBER(8,0) | Campo para armazenar o CFOP de Envio  de Comodato - Interestadual | OPERACIONAL | — |
| CODFISCALDEVCOMODATOEST | NUMBER(8,0) | Campo para armazenar o CFOP de Devolução de Comodato - Estadual | OPERACIONAL | — |
| CODFISCALDEVCOMODATOINTER | NUMBER(8,0) | Campo para armazenar  o CFOP de Devolução  de Comodato -  Interestadual | OPERACIONAL | — |
| CODICMTABTRANSF | NUMBER(8,4) | Percentual de acréscimo ao CMV na transferência | OPERACIONAL | — |
| SITTRIBUTECF | VARCHAR2(3) | Situação Tributária Varejo | OPERACIONAL | — |
| ISENCAOSTORGAOPUB | VARCHAR2(1) | Isenção ICMS/ST Orgão Pub. | OPERACIONAL | — |
| CODFISCALVENISEORGAOPUBEST | NUMBER(8,0) | CFOP Venda c/ Isenção ICMS Órgãos Públicos Estadual | OPERACIONAL | — |
| CODFISCALVENISEORGAOPUBINTER | NUMBER(8,0) | CFOP Venda c/ Isenção ICMS Órgãos Públicos Interstadual | OPERACIONAL | — |
| CODFISCALDEVISEORGAOPUBEST | NUMBER(8,0) | CFOP Devolução Venda c/ Isenção ICMS Órgãos Públicos Estadual | OPERACIONAL | — |
| CODFISCALDEVISEORGAOPUBINTER | NUMBER(8,0) | CFOP Devolução Venda c/ Isenção ICMS Órgãos Públicos Interstadual | OPERACIONAL | — |
| SITTRIBUTISEORGAOPUB | VARCHAR2(3) | CST Isenção ICMS Órgão Público | OPERACIONAL | — |
| OBSISEORGAOPUB1 | VARCHAR2(100) | Mensagem 1 Isenção ICMS Órgão Público | OPERACIONAL | — |
| OBSISEORGAOPUB2 | VARCHAR2(100) | Mensagem 2 Isenção ICMS Órgão Público | OPERACIONAL | — |
| CODFISCALSUFRAMAINTER | NUMBER(8,0) | Código Fiscal Suframa interestadual | OPERACIONAL | — |
| USAISENCAOICMSVP | VARCHAR2(1) | Usa isenção de ICMS nas vendas a prazo | OPERACIONAL | — |
| ALIQICMSTV9 | NUMBER(8,4) | Aliquota de ICMS da venda tipo 9 | OPERACIONAL | — |
| SITTRIBUTSUFRAMA | VARCHAR2(3) | Situação tributaria clientes suframa | OPERACIONAL | — |
| CODFISCALSUFRAMA | NUMBER(6,0) | Código fiscal para clientes suframa ou orgão público | OPERACIONAL | — |
| CODECFNRPA | VARCHAR2(4) | Código de tributação do produto que será utilizado em vendas com emissão de cupom fiscal para clientes NRPA. | OPERACIONAL | — |
| USAALIQICMSSIMPLESNACIONAL | VARCHAR2(1) | Usa alíq icms simples nacional. | OPERACIONAL | — |
| ALIQICMSSIMPLESNACIONAL | NUMBER(8,4) | Alíquota de ICMS que será utilizada quando a figura tributária estiver parametrizada para usar alíquota de ICMS Simples Nacional. | OPERACIONAL | — |
| ALIQSTSIMPLESNACIONAL | NUMBER(8,4) | Alíquota de ST que será utilizada quando a figura tributária estiver parametrizada para usar alíquota de ICMS Simples Nacional. | OPERACIONAL | — |
| APLICAREDICMSSEMIPIBA | VARCHAR2(1) | Aplicar redução na base de ICMS sem o IPI | OPERACIONAL | — |
| VLPAUTAICMSINTEREST | NUMBER(8,4) | Valor de Pauta ICMS | OPERACIONAL | — |
| SITTRIBUTPAUTAICMS | VARCHAR2(3) | CST para pauta de ICMS | OPERACIONAL | — |
| CODFISCALINTER_MC | NUMBER(8,0) | Cod. Fiscal Inter  para Material de Consumo | OPERACIONAL | — |
| CODFISCAL_MC | NUMBER(8,0) | Cod. Fiscal  para Material de Consumo | OPERACIONAL | — |
| SITTRIBUT_MC | VARCHAR2(3) | Sit. Tribut.  para Material de Consumo | OPERACIONAL | — |
| ALIQICMS2_MC | NUMBER(8,4) | Aliq. ICMS2  para Material de Consumo | OPERACIONAL | — |
| ALIQICMS1_MC | NUMBER(8,4) | Aliq. ICMS1  para Material de Consumo | OPERACIONAL | — |
| PAUTA_MC | NUMBER(8,4) | Vl. Pauta  para Material de Consumo | OPERACIONAL | — |
| IVA_MC | NUMBER(8,4) | %IVA  para Material de Consumo | OPERACIONAL | — |
| PERCBASERED_MC | NUMBER(8,4) | %Base Red. para Material de Consumo | OPERACIONAL | — |
| PERCBASEREDST_MC | NUMBER(8,4) | %Base Red.ST  para Material de Consumo | OPERACIONAL | — |
| CODICM_MC | NUMBER(8,4) | CODICM para Material de Consumo | OPERACIONAL | — |
| AGREGARIPICALCULOST | VARCHAR2(1) | Agregar IPI no cálculo do ST. | OPERACIONAL | — |
| SITTRIBUTPAUTAICMSPF | VARCHAR2(3) | Pauta de icmf de pessoa física. | OPERACIONAL | — |
| CODFISCALSAIDDEVTRANSFVIRINTER | NUMBER(8,0) | Código fiscal de saída de devolução de transferência de filial virtual interestadual | OPERACIONAL | — |
| CODFISCALSAIDDEVTRANSFVIR | NUMBER(8,0) | Código fiscal de saída de devolução de transferência de filial virtual | OPERACIONAL | — |
| CODFISCALSAIDTRANSFVIRINTER | NUMBER(8,0) | Código fiscal de saída de transferência de filial virtual interestadual | OPERACIONAL | — |
| CODFISCALSAIDTRANSFVIR | NUMBER(8,0) | Código fiscal de saída transferência de filial virtual | OPERACIONAL | — |
| CODFISCALENTDEVTRANSFVIRINTER | NUMBER(8,0) | Código fiscal de entrada de devolução de transferência de filial virtual interestadual | OPERACIONAL | — |
| CODFISCALENTDEVTRANSFVIR | NUMBER(8,0) | Código fiscal de entrada de devolução de transferência de filial virtual | OPERACIONAL | — |
| CODFISCALENTTRANSFVIRINTER | NUMBER(8,0) | Código fiscal de entrada de transferência de filial virtual interestadual | OPERACIONAL | — |
| CODFISCALENTTRANSFVIR | NUMBER(8,0) | Código fiscal de entrada de transferência de filial virtual | OPERACIONAL | — |
| MOSTRARPVENDASEMIPI | VARCHAR2(1) | Mostrar Preço de Venda Sem IPI. | OPERACIONAL | — |
| PERBASEREDSIMPLESNAC | NUMBER(8,4) | Percentual de redução da base de redução de icms para cliente simples nacional. | OPERACIONAL | — |
| CODFISCALENTTRFFILRET | NUMBER(8,0) | Código fiscal de entrada transferência de filial retira. | OPERACIONAL | — |
| CODFISCALSAIDTRFFILRET | NUMBER(8,0) | Código fiscal de saída transferência de filial retira. | OPERACIONAL | — |
| CODFISCALENTTRFFILRETINTER | NUMBER(8,0) | Código fiscal de entrada transferência de filial retira interestadual. | OPERACIONAL | — |
| CODFISCALSAIDTRFFILRETINTER | NUMBER(8,0) | Código fiscal de saída transferência de filial retira interestadual. | OPERACIONAL | — |
| CODFISCALENTDEVTRFFILRET | NUMBER(8,0) | Código fiscal de entrada de devolução de transferência de filial retira. | OPERACIONAL | — |
| CODFISCALSAIDDEVTRFFILRET | NUMBER(8,0) | Código fiscal de saída de devolução de transferência de filial retira. | OPERACIONAL | — |
| CODFISCENTDEVTRFFILRETINTER | NUMBER(8,0) | Código fiscal de entrada de devolução de transferência de filial retira interestadual. | OPERACIONAL | — |
| CODFISCSAIDDEVTRFFILRETINTER | NUMBER(8,0) | Código fiscal de saída de devolução de transferência de filial retira interestadual. | OPERACIONAL | — |
| SITTRIBUTSIMPLESNAC | VARCHAR2(3) | Situação Tributária simples nacional. | OPERACIONAL | — |
| CODICMSIMPLESNAC | NUMBER(8,4) | Percentual de alíquota de icms. | OPERACIONAL | — |
| UTILIZAPERCBASEREDVENCONSIGN | VARCHAR2(1) | Utiliza Percentual de Redução de ICMS na Venda Consignada. | OPERACIONAL | — |
| CODPRODGNRE | NUMBER(6,0) | CÓDIGO DO PRODUTO PARA GNRE. | OPERACIONAL | — |
| PERCTRIBUTOS | NUMBER(4,2) | PERCENTUAL DE TRIBUTOS. | OPERACIONAL | — |
| ISENCAOICMSORGAOPUB | VARCHAR2(1) | Isenção ICMS Orgão Pub. | OPERACIONAL | — |
| SITTRIBUTORGAOPUB | VARCHAR2(3) | Cst para clientes orgão públicos | OPERACIONAL | — |
| USAVLULTENTMEDIOBASEST | VARCHAR2(1) | Usa valor da última entrada mês como base de ST | OPERACIONAL | — |
| PERCBASESTRJ | NUMBER(8,4) | Percentual de comparação da base do ST para o Decreto 40.016/2006 RJ | OPERACIONAL | — |
| PAUTAFONTE | NUMBER(18,6) | Valor pauta ST Fonte | OPERACIONAL | — |
| ISENTNUMEMPENHO | VARCHAR2(1) | Isenção de ICMS somente com número de empenho | OPERACIONAL | — |
| CODECFREDUZIDO | VARCHAR2(4) | CODECF reduzido para cupom. | OPERACIONAL | — |
| GERACODFISCALSAIDTRANSFVIR | VARCHAR2(1) | SITTRIBUTSIMPLESNAC | OPERACIONAL | — |
| GERACODFISCALSAIDDEVTRANSFVIR | VARCHAR2(1) | GERACODFISCALSAIDDEVTRANSFVIR | OPERACIONAL | — |
| GERACODFISCALENTTRANSFVIR | VARCHAR2(1) | GERACODFISCALENTTRANSFVIR | OPERACIONAL | — |
| GERACODFISCALENTDEVTRANSFVIR | VARCHAR2(1) | GERACODFISCALENTDEVTRANSFVIR | OPERACIONAL | — |
| GERACODFISCALENTTRFFILRET | VARCHAR2(1) | GERACODFISCALENTTRFFILRET | OPERACIONAL | — |
| GERACODFISCENTDEVTRFFILRET | VARCHAR2(1) | GERACODFISCENTDEVTRFFILRET | OPERACIONAL | — |
| GERACODFISCALSAIDTRFFILRET | VARCHAR2(1) | GERACODFISCALSAIDTRFFILRET | OPERACIONAL | — |
| GERACODFISCSAIDDEVTRFFILRET | VARCHAR2(1) | GERACODFISCSAIDDEVTRFFILRET | OPERACIONAL | — |
| PERCBASESTRJTRANSF | NUMBER(8,4) | Percentual da base ST/RJ para transferências. | OPERACIONAL | — |
| PRODTRANSFTRIBRJ | VARCHAR2(1) | Define se é venda de produto de transferência com tributação do RJ. | OPERACIONAL | — |
| COMPARARPAUTACOMST | VARCHAR2(1) | Utiliza comparação entre Valor Pauta e Base ST | OPERACIONAL | — |
| DTINICIOVIGENCIA | DATE | Data do inicio de vigência da figura tributária | OPERACIONAL | — |
| DTFIMVIGENCIA | DATE | Data  final de vigência da figura tributária | OPERACIONAL | — |
| PERCACRESICMSPF_PI | NUMBER(8,4) | Valor do ICMS substituição do Piauí | OPERACIONAL | — |
| ALTERAFATORAJUSTEIVASN | VARCHAR2(1) | Faz o cálculo do SN conforme Decreto RICMS-SC/2001 — SÍNTESE Alt. 3.287 - Vigência 14/03/2014 SC. | OPERACIONAL | — |
| SITTRIBSTFONTEPF | VARCHAR2(3) | Situação Tributária p/ PF(ST Fonte) | OPERACIONAL | — |
| SITTRIBSTFONTEPJ | VARCHAR2(3) | Situação Tributária p/ PJ(ST Fonte) | OPERACIONAL | — |
| CODFISCALSTFONTEEST | NUMBER(8,0) | Código fiscal para venda estadual (ST Fonte) | OPERACIONAL | — |
| CODFISCALSTFONTEINTEREST | NUMBER(8,0) | Código fiscal para venda interestadual (ST Fonte) | OPERACIONAL | — |
| CODFISCALSTFONTEINTERNAC | NUMBER(8,0) | Código fiscal para venda internacional (ST Fonte) | OPERACIONAL | — |
| CODFISCALESTORNOSAIDAINTER | NUMBER(8,0) | Código fiscal para estorno de nota de saída interestadual | OPERACIONAL | — |
| CODFISCALESTORNO | NUMBER(8,0) | Código fiscal para estorno de nota de saída | OPERACIONAL | — |
| CODFISCALSIMPLESNACEST | NUMBER(8,0) | Código Fiscal de venda Estadual para Clientes Simples Nacional | OPERACIONAL | — |
| CODFISCALSIMPLESNACNAC | NUMBER(8,0) | Código Fiscal de Venda Nacional para Clientes Simples Nacional | OPERACIONAL | — |
| SITTRIBUTBNFTV1 | VARCHAR2(3) | Situação tributária de item bonificado em mercadoria no pedido de venda (TV1) | OPERACIONAL | — |
| USAVALORULTENTBASESTFONTE | VARCHAR2(1) | Utilizar valor da ultima entrada como base ST Fonte | OPERACIONAL | — |
| BNFNAOCALCULAICMS | VARCHAR2(1) | Não calcular ICMS de item bonificado em mercadoria no pedido de venda (TV1) | OPERACIONAL | — |
| USAVALORSTFONTE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| USAVALORULTENTBASEICMS | VARCHAR2(1) | Utilizar valor da ultima entrada como base de ICMS | OPERACIONAL | — |
| USAVALORULTENTBASEICMSFONTE | VARCHAR2(1) | Utilizar valor da ultima entrada como base de ICMS | OPERACIONAL | — |
| UTILIZANATOPSRTV20 | VARCHAR2(1) | Define se será utilizado natureza de operação de Simples Remessa em pedidos TV20 para clientes TIPOCLIMED = H | OPERACIONAL | — |
| AGREGASUFRAMAST2 | VARCHAR2(1) | Agregar valor do desconto SUFRAMA ao calcular ST2. | OPERACIONAL | — |
| AGREGAICMSISENCAOST2 | VARCHAR2(1) | Agregar valor do desconto de isenção ICMS ao calcular ST2. | OPERACIONAL | — |
| AGREGAPISCOFINSST2 | VARCHAR2(1) | Agregar valor da redução de PIS/COFINS ao calcular ST2. | OPERACIONAL | — |
| PERDIFERIMENTOCMSTRANSF | NUMBER(8,4) | Indica o % de diferimento ICMS em transferências | OPERACIONAL | — |
| CODFISCALSRVASILHAME | NUMBER(8,0) | Define o CFOP de Simples Remessa com Vasilhames estadual | OPERACIONAL | — |
| CODFISCALSRVASILHAMEINTERES | NUMBER(8,0) | Define o CFOP de Simples Remessa com Vasilhames para vendas Interestaduais | OPERACIONAL | — |
| SITTRIBUTSRVASILHAME | VARCHAR2(3) | CST para Simples Remessa de Vasilhames | OPERACIONAL | — |
| GERARICMSLIVROFISCAL | VARCHAR2(2) | Define se a figura tributária gerará ICMS no livro fiscal ou não | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Código Cest da figura tributária | OPERACIONAL | — |
| PERISS | NUMBER(8,4) | Percentual de ISS utilizado somente no processo de transferência feito pela 1124 | OPERACIONAL | — |
| PERDIFERENCIALTRANSF | NUMBER(8,4) | Percentual será utilizado somente no processo de transferência feito pela 1124 | OPERACIONAL | — |
| RIOLOGISENTOST | VARCHAR2(1) | Indica se os cliente Rio Log são isentos de ST | OPERACIONAL | — |
| SITTRIBUTTV9 | VARCHAR2(3) | Código da Situação tributaria para TV9 | OPERACIONAL | — |
| TV9ISENTOST | VARCHAR2(1) | Define se para o tipo de venda tv9 não irá calcular ST | OPERACIONAL | — |
| SITTRIBUTPRIORIT | VARCHAR2(3) | CST Prioritario | OPERACIONAL | — |
| FIGURAPARTILHA | VARCHAR2(1) | Identifica se a figura tributária é exclusiva de partilha | OPERACIONAL | — |
| ISENTAICMSUFDEST | VARCHAR2(1) | Define se o ICMS será isento para figura tributária destino | OPERACIONAL | — |
| PERCPISRETORGPUB | NUMBER(18,6) | Percentual do PIS que será retido pelo orgão publico | OPERACIONAL | — |
| PERCCOFINSRETORGPUB | NUMBER(18,6) | Percentual do Cofins que será retido pelo orgão publico | OPERACIONAL | — |
| PERCIRPJRETORGPUB | NUMBER(18,6) | Percentual do IRPJ que será retido pelo orgão publico | OPERACIONAL | — |
| PERCCSLLRETORGPUB | NUMBER(18,6) | Percentual do CSLL que será retido pelo orgão publico | OPERACIONAL | — |
| UTILIZARSTFONTEPRECIFIC | VARCHAR2(1) | Utilizar ST Fonte na Precificação | OPERACIONAL | — |
| IVAFONTESIMPLESNAC | NUMBER(8,4) | % IVA ST Fonte SIMPLES Nacional | OPERACIONAL | — |
| ALIQICMS1FONTESIMPLESNAC | NUMBER(8,4) | Aliq. ICMS 1 ST Fonte SIMPLES Nacional | OPERACIONAL | — |
| ALIQICMS2FONTESIMPLESNAC | NUMBER(8,4) | Aliq. ICMS 2 ST Fonte SIMPLES Nacional | OPERACIONAL | — |
| PERCBASEREDSTFONTESIMPLESNAC | NUMBER(8,4) | % Red. Base Cálc. ST Fonte SIMPLES Nacional | OPERACIONAL | — |
| PAUTAFONTESIMPLESNAC | NUMBER(18,6) | Vl. Pauta (Farmácia Popular) ST Fonte SIMPLES Nacional | OPERACIONAL | — |
| APLICAACRESPFJURIDICA | VARCHAR2(1) | Não aplicar acréscimo de Pessoa Física quando for Pessoa Jurídica, não contribuinte e consumidor final | OPERACIONAL | — |
| CODFISCALISENTOSTRAMO | NUMBER(8,0) | determina o CFOP de isenção de ST por ramo de atividade | OPERACIONAL | — |
| CODFISCALISENTOSTRAMOINTER | NUMBER(8,0) | determina o CFOP de isenção de ST por ramo de atividade para venda interestadual | OPERACIONAL | — |
| SITTRIBUTISENTOSTRAMO | VARCHAR2(3) | determina o CST de isenção de ST por ramo de atividade | OPERACIONAL | — |
| ACRESCALIQDESTICMSPART | VARCHAR2(1) | Deduzir aliquota interestadual e acrescentar alíquota interna na base da partilha ICMS. | OPERACIONAL | — |
| CONSIDERARCONTRIBICMSPART | VARCHAR2(1) | Considerar contribuinte no calculo da partilha ICMS. | OPERACIONAL | — |
| CODFISCALSRENVIODEPFECH | NUMBER(8,0) | Código fiscal estadual utilizado na rotina 1306 para notas de envio para deposito fechado | OPERACIONAL | — |
| CODFISSRENVIODEPFECHINTERES | NUMBER(8,0) | Código fiscal interestadual utilizado na rotina 1306 para notas de envio para deposito fechado | OPERACIONAL | — |
| CODFISSRRETORNODEPFECH | NUMBER(8,0) | Código fiscal estadual utilizado na rotina 1306 para notas de retorno para deposito fechado | OPERACIONAL | — |
| CODFISSRRETORNODEPFECHINTERES | NUMBER(8,0) | Código fiscal interestadual utilizado na rotina 1306 para notas de retorno para deposito fechado | OPERACIONAL | — |
| SITTRIBENVIODEPFEC | VARCHAR2(3) | CST utilizado na rotina 1306 para notas de envio para deposito fechado | OPERACIONAL | — |
| SITTRIBRETORNODEPFEC | VARCHAR2(3) | CST utilizado na rotina 1306 para notas de envio para deposito fechado | OPERACIONAL | — |
| AGREGAPISCOFINSST1 | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| AGREGAICMSISENCAOST1 | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| GREGASUFRAMAST1 | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| AGREGASUFRAMAST1 | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| AGREGADESCST1 | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODICMTABPFBONIF | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| CODICMTABBONIF | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| CODFISCALSERV | NUMBER(8,0) | Código fiscal para serviços | OPERACIONAL | — |
| SITTRIBUTTRIANG | VARCHAR2(3) | informar até qual dia do mês é permitido faturar para aquele cliente. | OPERACIONAL | — |
| CODFISCALTRANSFDEPFECHEST | NUMBER(8,0) | Código fiscal de transferencia de depósito fechandado estadual | OPERACIONAL | — |
| CODFISCALTRANSFDEPFECHINTEREST | NUMBER(8,0) | Código fiscal de transferencia de depósito fechandado interestadual | OPERACIONAL | — |
| IVATRANSFVIRT | NUMBER(8,4) | IVA Transf. Virt. | OPERACIONAL | — |
| ALIQICMS1TRANSFVIRT | NUMBER(8,4) | Aliquota Int (Aliq1) Transf. Virt. | OPERACIONAL | — |
| ALIQICMS2TRANSFVIRT | NUMBER(8,4) | Aliquota Ext (Aliq2) Transf. Virt. | OPERACIONAL | — |
| PAUTATRANSFVIRT | NUMBER(8,4) | Valor pauta de ST Transf. Virt. | OPERACIONAL | — |
| PERCBASEREDSTTRANSFVIRT | NUMBER(8,4) | % Base de red. Calculo de ST  Transf. Virt. | OPERACIONAL | — |
| CODICMTRANSFVIRT | NUMBER(8,4) | %ICMS Transf. Virt. | OPERACIONAL | — |
| SITTRIBUTTRANSFVIRT | VARCHAR2(3) | CST de saída Transf. Virt. | OPERACIONAL | — |
| SITTRIBUTTRANSVFVIRTENT | VARCHAR2(3) | CST de entrada Transf. Virt. | OPERACIONAL | — |
| PERDIFERENCIALTRANSFVIRT | NUMBER(8,4) | % Diferencial de Alíquota ICMS Transf. Virt. | OPERACIONAL | — |
| PERBASEREDTRANSFVIRTENT | NUMBER(8,4) | %Base Red ICMS Transf. Virt. Ent. | OPERACIONAL | — |
| PERCBASEREDTRANFVIRTSAID | NUMBER(8,4) | %Base Red ICMS Transf. Virt. Saida. | OPERACIONAL | — |
| CALCULAFECPCLIMEI | VARCHAR2(1) | Define se irá calcular o FECP para clientes MEI | OPERACIONAL | — |
| CODFIGVENDATRIANGULAR | NUMBER(4,0) | Define o código da figura tributaria para venda triangular | OPERACIONAL | — |
| CODFISCSUFRAMAISENTICMSINTER | NUMBER(8,0) | CFOP Interstadual de suframado tambem quando for informado isenção de ICMS | OPERACIONAL | — |
| CALCULARFECPISENTOIE | VARCHAR2(1) | "Defini se Calcula FECP para clientes Isentos de IE ICMS normal" | OPERACIONAL | — |
| CALCBASEICMSMEDIAENT | VARCHAR2(1) | determina que a base do ICMS será baseado na média da entrada. (conforme é feito para o ST de MG) | OPERACIONAL | — |
| CALCPARTISENTOICMS | VARCHAR2(1) | define Calcular ICMS partilha para CONTRIBUINTE | OPERACIONAL | — |
| USAALIQDESTPART | VARCHAR2(1) | Usa  alíquota do destino na base do ICMS de partilha | OPERACIONAL | — |
| MEINAOCALCDIF | VARCHAR2(1) | defini se não deve calcular o diferimento de ICMS, bem como não utilizar o CST para produtos diferidos | OPERACIONAL | — |
| SITTRIBUTMEI | VARCHAR2(3) | CST Para clientes MEI | OPERACIONAL | — |
| CODFISCALISENTOSTCONT | NUMBER(8,0) | CFOP para venda  para isento de ST contribuinte ou nao contribuinte | OPERACIONAL | — |
| CODFISCALISENTOSTCONTINTER | NUMBER(8,0) | CFOP interestadual para venda  para isento de ST contribuinte ou nao contribuinte | OPERACIONAL | — |
| CODFISCALISENTOSTCONTINTERNASC | NUMBER(8,0) | CFOP internacional para venda  para isento de ST contribuinte ou nao contribuinte | OPERACIONAL | — |
| CODFISCALCONSUFINAL | NUMBER(8,0) | CFOP para cliente que está cadastrado como consumidor final | OPERACIONAL | — |
| CODFISCALCONSUFINALINTER | NUMBER(8,0) | CFOP interestadual para cliente que está cadastrado como consumidor final | OPERACIONAL | — |
| CODFISCALCONSUFINALINTERNASC | NUMBER(8,0) | CFOP internacional para cliente que está cadastrado como consumidor final | OPERACIONAL | — |
| CALCULARFUNCEPISENTOIE | VARCHAR2(1) | Definir se calcula ou não FUNCEP para clientes isentos | OPERACIONAL | — |
| PERICMTRANSVIRTENT | NUMBER(18,6) | Percentual de ICMS na entrada de transferencia virtual. | OPERACIONAL | — |
| GRUPONFTRIBUT | NUMBER(1,0) | Agrupar produtos por grupo de tributação na nota fiscal | OPERACIONAL | — |
| PERACRESCISMOSIMPNAC | NUMBER(18,6) | % Acréscimo Simples Nacional" na aba "Vendas - Acréscimos e Descontos | OPERACIONAL | — |
| CODICMTABSIMPNASC | NUMBER(8,4) | % CMV Simples Nacional | OPERACIONAL | — |
| PERCPISRETORGPUBEST | NUMBER(18,6) | PERCENTUAL PIS RETIDO PELO ORGAO PUBLICO ESTADUAL | OPERACIONAL | — |
| PERCCOFINSRETORGPUBEST | NUMBER(18,6) | PERCENTUAL COFINS RETIDO PELO ORGAO PUBLICO ESTADUAL | OPERACIONAL | — |
| PERCIRPJRETORGPUBEST | NUMBER(18,6) | PERCENTUAL IRPJ RETIDO PELO ORGAO PUBLICO ESTADUAL | OPERACIONAL | — |
| PERCCSLLRETORGPUBEST | NUMBER(18,6) | PERCENTUAL CSLL RETIDO PELO ORGAO PUBLICO ESTADUAL | OPERACIONAL | — |
| PERCPISRETORGPUBMUN | NUMBER(18,6) | PERCENTUAL PIS RETIDO PELO ORGAO PUBLICO MUNICIPAL | OPERACIONAL | — |
| PERCCOFINSRETORGPUBMUN | NUMBER(18,6) | PERCENTUAL COFINS RETIDO PELO ORGAO PUBLICO MUNICIPAL | OPERACIONAL | — |
| PERCIRPJRETORGPUBMUN | NUMBER(18,6) | PERCENTUAL IRPJ RETIDO PELO ORGAO PUBLICO MUNICIPAL | OPERACIONAL | — |
| PERCCSLLRETORGPUBMUN | NUMBER(18,6) | PERCENTUAL CSLL RETIDO PELO ORGAO PUBLICO MUNICIPAL | OPERACIONAL | — |
| CODICMTABINTERNAC | NUMBER(8,4) | % Impostos CMV Internacional | OPERACIONAL | — |
| CODICMINTERNAC | NUMBER(8,4) | % Alíquota ICMS Internacional | OPERACIONAL | — |
| CODICMTABISENCAOICMS | NUMBER(8,4) | Indica o percentual de impostos do CMV para cliente com Isenção de ICMS. | OPERACIONAL | — |
| SITTRIBUTSIMPNACDEVFILNF | VARCHAR2(3) | Código de situação tributária para devolução de NF de Transferencia Virtual p/ Cli. Simples Nacional | OPERACIONAL | — |
| PERCBASEREDST2TRANSF | NUMBER(18,6) | Indica o percentual de redução na base do ST2 para transferencia | OPERACIONAL | — |
| PERCBASEREDST2TRANSFVIRT | NUMBER(18,6) | Indica o percentual de redução na base do ST2 para transferencia virtual | OPERACIONAL | — |
| CODICMDIFER | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| INDICECOMPBASESTMT | NUMBER(18,6) | Valor do indice de comparação do valor da base do ST com a Pauta | OPERACIONAL | — |
| PERCREDBCSTCLISN | NUMBER(18,6) | Valor do percentual de redução da base de ST para clientes optantes do Simples Nacional | OPERACIONAL | — |
| APLICAMVABASEICMS | VARCHAR2(1) | Define se irá aplicar o MVA do ST na base de ICMS | OPERACIONAL | — |
| INDICECOMPBASESTMG | NUMBER(18,6) | Indica o percentual de comparação da base de ST com a Pauta para MG | OPERACIONAL | — |
| CALCMEDIAPONDSTMG | VARCHAR2(1) | Define se irá calcular ST pela média ponderada para filiais situadas em MG | OPERACIONAL | — |
| GERAICMSLIVROFISCALTRANSFVIRT | VARCHAR2(2) | Indica se vai gerar ICMS fiscal para transferencias de filial virtual | OPERACIONAL | — |
| IDENTIFICARTRIB | VARCHAR2(200) | Indentificação do arquivo importado | OPERACIONAL | — |
| SITTRIBUTCONSFINAL | VARCHAR2(3) | Situação Tributária para cliente consumidor final | OPERACIONAL | — |
| CALCULASTMT | VARCHAR2(1) | Define se a figuta tributária utiliza ST de MT | OPERACIONAL | — |
| SITTRIBUTTV7ORDEM | VARCHAR2(3) | Código de situação tributária do tipo de venda 7 conta/ordem | OPERACIONAL | — |
| SITTRIBUTTV8ORDEM | VARCHAR2(3) | Código de situação tributária do tipo de venda 8 conta/ordem | OPERACIONAL | — |
| UTILIZAMOTORCALCULO | VARCHAR2(2) | Indica se a figura tributária irá utilizar o motor de cálculo | OPERACIONAL | — |
| FORMULAPVENDA | VARCHAR2(200) | Indica a formula do preço do produto para venda | OPERACIONAL | — |
| FORMULAPVENDATRANSF | VARCHAR2(200) | Indica a fórmula do preço do produto para transferência | OPERACIONAL | — |
| FORMULAPVENDATRANSFVIRT | VARCHAR2(200) | Indica a fórmula do preço do produto para transferência virtual | OPERACIONAL | — |
| PERDIFEREIMENTOICMSTV9 | NUMBER(8,4) | Indica o percentual de diferimento de ICMS  para pedidos TV9 | OPERACIONAL | — |
| SITTRIBUTBNFTV14 | VARCHAR2(3) | Situação tributária para bonificação na TV 14 | OPERACIONAL | — |
| BNFNAOCALCULAICMSTV14 | VARCHAR2(1) | Se marcado com valor "S", não irá calcular o ICMS para item bonificado na TV14 | OPERACIONAL | — |
| FORMULAFUNCEPICMS | VARCHAR2(200) | Indica a formula do FUNCEP para ICMS | OPERACIONAL | — |
| VLPAUTAICMSEST | NUMBER(8,4) | Valor de pauta de ICMS para operações estaduais | OPERACIONAL | — |
| FORMULAFUNCEPTRANSFRETIRA | VARCHAR2(200) | Indica a fórmula do FUNCEP para tranferência cliente retira | OPERACIONAL | — |
| FORMULAFUNCEPTRANSFVIRT | VARCHAR2(200) | Indica a fórmula do FUNCEP para tranferência virtual | OPERACIONAL | — |
| AGREGARICMSNOVLTRANSF | VARCHAR2(1) | Agregar o ICMS ao valor da transferência | OPERACIONAL | — |
| SITTRIBUTTRANSFVIRREGESPSAI | VARCHAR2(3) | Situação tributária para transf. virutal regime especial  Saida | OPERACIONAL | — |
| SITTRIBUTTRANSFVIRREGESPENT | VARCHAR2(3) | Situação tributária para transf. virutal regime especial Entrada | OPERACIONAL | — |
| SITTRIBUTTRANSFVIROPSAI | VARCHAR2(3) | Situação tributária para transf. virutal órgão público simples nacional sem st - Saida | OPERACIONAL | — |
| SITTRIBUTTRANSFVIROPENT | VARCHAR2(3) | Situação tributária para transf. virutal órgão público simples nacional sem st - Entrada | OPERACIONAL | — |
| SITTRIBUTTRANSFVIRSNSAI | VARCHAR2(3) | Situação tributária para transf. virutal simples naciona sem st - Saida | OPERACIONAL | — |
| SITTRIBUTTRANSFVIRSNENT | VARCHAR2(3) | Situação tributária para transf. virutal simples naciona sem st - Entrada | OPERACIONAL | — |
| CODFISCALTRANSFVIROPSAIEST | NUMBER(8,0) | Código fiscal transferência virtual órgão publico e simples nacional sem ST - Estadual - Saída | OPERACIONAL | — |
| CODFISCALTRANSFVIROPENTEST | NUMBER(8,0) | Código fiscal transferência virtual órgão publico e simples nacional sem ST - Estadual - Entrada | OPERACIONAL | — |
| CODFISCALTRANSFVIRSNSAIEST | NUMBER(8,0) | Código fiscal transferência virtual simples nacional sem ST - Estadual - Saída | OPERACIONAL | — |
| CODFISCALTRANSFVIRSNENTEST | NUMBER(8,0) | Código fiscal transferência virtual simples nacional sem ST - Estadual - Entrada | OPERACIONAL | — |
| CODFISCALTRANSFVIROPSAIINTER | NUMBER(8,0) | Código fiscal transferência virtual órgão publico e simples nacional sem ST - Interestadual - Saída | OPERACIONAL | — |
| CODFISCALTRANSFVIROPENTINTER | NUMBER(8,0) | Código fiscal transferência virtual órgão publico e simples nacional sem ST - Interestadual - Entrada | OPERACIONAL | — |
| CODFISCALTRANSFVIRSNSAIINTER | NUMBER(8,0) | Código fiscal transferência virtual simples nacional sem ST - Interestadual - Saída | OPERACIONAL | — |
| CODFISCALTRANSFVIRSNENTINTER | NUMBER(8,0) | Código fiscal transferência virtual simples nacional sem ST - Interestadual - Entrada | OPERACIONAL | — |
| SITTRIBUTMERCCONSIG | VARCHAR2(3) | Situação Tributária para venda de mercadoria consignada | OPERACIONAL | — |
| PERCACRESCBENFFIS | NUMBER(18,6) | Percentual para calculo de beneficio fiscal | OPERACIONAL | — |
| ALIQICMSEFETIVO | NUMBER(18,6) | Aliquota para calculo de ICMS efetivo | OPERACIONAL | — |
| PERCREDICMSEFETIVO | NUMBER(18,6) | Percentual de redução para calculo de ICMS efetivo | OPERACIONAL | — |
| FORUMAICMSEFETIVO | VARCHAR2(200) | Formula para calculo de ICMS efetivo | OPERACIONAL | — |
| USAREGIMEESPISENREDICMS | VARCHAR2(1) | Possui Regime Especial Isenção Redução ICMS | OPERACIONAL | — |
| FORMULAICMSEFETIVO | VARCHAR2(100) | Indica a formula de ICMS efetivo que será utilizada | OPERACIONAL | — |
| SNNAOCALCDIF | VARCHAR2(1) | Não aplicar diferimento ICMS para Simples Nac | OPERACIONAL | — |
| PRODRURALCALCDIFER | VARCHAR2(1) | Produtor Rural calcula Diferimento? | OPERACIONAL | — |
| SITTRIBUTPRODRURALCALCDIFER | VARCHAR2(3) | Situação Tributária Produtor Rural Calcula Diferimento | OPERACIONAL | — |
| SITTRIBUTBONIFICINT | VARCHAR2(3) | Situação Tributária das bonificações isentas. Utilizado quando a venda for tributada e a bonificação for Isenta, para fora do estado | OPERACIONAL | — |
| ISENTAICMSBONIFICINT | VARCHAR2(1) | Isenta ICMS das bonificações(TV5) interestaduais | OPERACIONAL | — |
| FORMULACMV | VARCHAR2(200) | Código da fórmula CMV | OPERACIONAL | — |
| NAOPERSISTEIVAPCMOV | VARCHAR2(1) | Indica se sistema irá gravar o campo iva na pocmov se for ST FONTE | OPERACIONAL | — |
| ISENTAICMSPARTUFDESTORGAOPUB | VARCHAR2(1) | Isenta ICMS Part. UF Dest. para Orgão Público | OPERACIONAL | — |
| CODFISCALDEVCONTAORDEM | NUMBER(8,0) | Código fiscal para devolução de operação Conta e Ordem | OPERACIONAL | — |
| ZERARPERCBASEREDSTFONTEDANFE | VARCHAR2(1) | Zerar Perc. Base Red. St. Fonte no DANFE | OPERACIONAL | — |
| CODFISCALDEVCONTORDINTERNASC | NUMBER(8,0) | Código fiscal para devolução de operação Conta e Ordem | OPERACIONAL | — |
| CODFISCALDEVCONTAORDEMINTER | NUMBER(8,0) | Código fiscal para devolução de operação Conta e Ordem | OPERACIONAL | — |
| PERDIFERIMENTOCMSTRANSFVIRT | NUMBER(8,4) | Indica o % de diferimento ICMS em transferências virtual | OPERACIONAL | — |
| CODFISCALVENDAEXPINDIRETA | NUMBER(8,0) | Cód. Fiscal Venda para Exportação Indireta Estadual | OPERACIONAL | — |
| CODFISCALVENDAEXPINDIRETAINTER | NUMBER(8,0) | Cód. Fiscal Venda para Exportação Indireta Interestadual | OPERACIONAL | — |
| SITTRIBUTVENDAEXPINDIRETA | VARCHAR2(3) | Situação Tributária de Venda para exportação indireta. | OPERACIONAL | — |
| ISENTAICMSSITTRIBUT041 | VARCHAR2(1) | Isenta ICMS para sittribut 041. | OPERACIONAL | — |
| USAFORMULAPVENDAFILRET | VARCHAR2(1) | Indica que será usada a fórmula de cálculo para transferência retira que usa Preço de Venda | OPERACIONAL | — |
| CODFISCALTRANSFVENDENT | NUMBER(8,0) | CFOP Entrada Transferência Estadual Tributada como Venda | OPERACIONAL | — |
| CODFISCALINTERTRANSFVENDENT | NUMBER(8,0) | CFOP Entrada Transferência Interestadual Tributada como Venda | OPERACIONAL | — |
| CODFISCALFILRETDEPTERCENTRADA | NUMBER(8,0) | Código fiscal transferência de filial retira para depósito de terceiros estadual | OPERACIONAL | — |
| CODFISCALFILRETDEPTERCENTRADAI | NUMBER(8,0) | Código fiscal transferência de filial retira para depósito de terceiros interestadual | OPERACIONAL | — |
| DESTACICMSSTANTERIOR | VARCHAR2(1) | Destacar o ICMS ST recolhido anteriormente em tags proprias | OPERACIONAL | — |
| NAOCALCULAFUNCEPAJUSTEESTOQUE | VARCHAR2(1) | Não calcular FUNCEP para ajuste de estoque. | OPERACIONAL | — |
| USARMEDULTENTBASICMSNFSR | VARCHAR2(1) | Usar média das ultimas entradas como base icms nas nfs simples remessa | OPERACIONAL | — |
| SOMARVALORDIFBCICMS | VARCHAR2(1) | Somar Valor Diferido à BC ICMS | OPERACIONAL | — |
| SITTRIBUTOPERLOGISTICOENTRADA | VARCHAR2(3) | Situação Tributária de Entrada para Operação Logístico / Depósito Fechado | OPERACIONAL | — |
| SITTRIBUTOPERLOGISTICOSAIDA | VARCHAR2(3) | Situação Tributária de Saída para Operação Logístico / Depósito Fechado | OPERACIONAL | — |
| SITTRIBUTSEMIMPOSTO_MC | VARCHAR2(3) | Situação tributária produto sem imposto atualização de inventário. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| COMPARARBASEICMSMEDULTENTMES | VARCHAR2(1) | Comparar base ICMS médio com o preço | OPERACIONAL | — |
| PERDIFEREIMENTOICMS_MC | NUMBER(8,4) | Percentual de diferimento ICMS para consumo interno | OPERACIONAL | — |
| REPLICADESONERACAOCOMERCIAL | VARCHAR2(1) | Define se a isenção do ICMS será replicada para o desconto comercial | OPERACIONAL | — |
| APLICARDIFVALORFUNCEP | VARCHAR2(1) | Define se aplica o valor de diferimento no valor do FUNCEP | OPERACIONAL | — |
| USAVLSTMAIORPERCMINPMC | VARCHAR2(1) | Usa Valor de ST Maior que Percentual Mínimo sobre PMC | OPERACIONAL | — |
| PERVLSTMAIORPERCMINPMC | NUMBER(8,2) | Percentual - Valor de ST Maior que Percentual Mínimo sobre PMC | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteracao | OPERACIONAL | — |
| CODFISCALESTNFEVENDA | NUMBER(8,0) | CFOP de Dev.Cliente Estorno NFe de Venda Estadual | OPERACIONAL | — |
| CODFISCALESTNFEVENDAINTER | NUMBER(8,0) | CFOP de Dev.Cliente Estorno NFe de Venda Interestadual | OPERACIONAL | — |
| CODFISCALESTNFEVENDAINTERNASC | NUMBER(8,0) | CFOP de Dev.Cliente Estorno NFe de Venda Internacional | OPERACIONAL | — |
| CODFISCALDEVCLISUFRAMAEST | NUMBER(8,0) | Código fiscal devolução cliente sulframa estadual | OPERACIONAL | — |
| CODFISCALDEVCLISUFRAMAINTE | NUMBER(8,0) | Código fiscal devolução de cliente sulframa interestadual | OPERACIONAL | — |
| DESVINCULARFECPSTFUNCEPICMS | VARCHAR2(1) | DESVINCULAR VALIDAÇÃO DO FECP ST DO FUNCEP ICMS | OPERACIONAL | — |
| UTILIZAICMTABFLEX | VARCHAR2(1) | Utiliza ICMTAB FLEXIVEL | OPERACIONAL | — |
| FORMULAICMTAB | VARCHAR2(200) | Campo que informa a Formula para calcular ICMTAB | OPERACIONAL | — |
| CODCOLECAOVAR | NUMBER(4,0) | Campo utilizado para informar qual coleção de variaveis será utilizada | OPERACIONAL | — |
| SITTRIBUTDEVSIMBOLCONSIG | VARCHAR2(3) | Código de CST relativo a  devolução simbólica | OPERACIONAL | — |
| SITTRIBUTTV1CONSIG | VARCHAR2(3) | CST utilizado para vendas originalizadas a partir de vendas de consignação | OPERACIONAL | — |
| FORMULAFCP | VARCHAR2(200) | Fórmula base FCP UF Dest | OPERACIONAL | — |
| UTILIZARCUSTOCONTBASEST | VARCHAR2(1) | Campo que indica se o Custo Contábil será utilizado na base de cálculo do ST (Substituição Tributária). | OPERACIONAL | — |
| FATORAJUSTECUSTOCONT | NUMBER(8,4) | Fator de ajuste do custo Contabil para o calculo do ST (Substituição Tributária). | OPERACIONAL | — |
| TIPOAPLICREPASSETRIBUT | VARCHAR2(2) | Tipo de Aplicação do Repasse | OPERACIONAL | — |
| FORMULAST | VARCHAR2(200) | Indica a formula do ST do produto para venda | OPERACIONAL | — |
| FORMULAIPI | VARCHAR2(200) | Indica a formula do IPI do produto para venda | OPERACIONAL | — |
| FORMULAFECP | VARCHAR2(200) | Indica a formula do FECP do produto para venda | OPERACIONAL | — |
| FORMULASTTRANSF | VARCHAR2(200) | Indica a formula do ST do produto para Transferencia | OPERACIONAL | — |
| FORMULAIPITRANSF | VARCHAR2(200) | Indica a fórmula do IPI do produto para transferência | OPERACIONAL | — |
| FORMULAFECPTRANSF | VARCHAR2(200) | Indica a fórmula do FECP do produto para transferência | OPERACIONAL | — |
| FORMULASTTRANSFVIRT | VARCHAR2(200) | Indica a fórmula do st do produto para transferência virtual | OPERACIONAL | — |
| FORMULAIPITRANSFVIRT | VARCHAR2(200) | Indica a fórmula do IPI do produto para transferência virtual | OPERACIONAL | — |
| FORMULAFECPTRANSFVIRT | VARCHAR2(200) | Indica a fórmula do FECP do produto para transferência virtual | OPERACIONAL | — |
| SITTRIBUTDEVCONSIG | VARCHAR2(3) | CST utilizado para devolução simbólica consignada | OPERACIONAL | — |
| TRANSFCREDCONVICMS1092024 | VARCHAR2(1) | Indica se a tributação permite transferência de créditos de   ICMS conforme Convênio ICMS 109/2024 (S - Sim, N - Não). | OPERACIONAL | — |
| FORMULAICMS | VARCHAR2(200) | Campo que irá armazenar o nome da formula que irá retornar seu conteúdo para calculo de ICMS | OPERACIONAL | — |
| USASTFONTEPORTARIASUTRIMED | VARCHAR2(1) | Indica se o ST ser calculado com base na Portaria Sutri, para os clientes Medicamentos | OPERACIONAL | — |
| APLICAREPASSEST2 | VARCHAR2(1) | Indica se vai aplicar repasse da ST2 | OPERACIONAL | — |
| USACALCONERADESONERACAO | VARCHAR2(1) | Utiliza Cálculo da Desoneração por Valor Onerado (Anexo II - RICMS-PA) | OPERACIONAL | — |
| SOMACBSIBSISICMS | VARCHAR2(1) | Define se irá seguir com a base de ICMS somando os impostos CBS/IBS/IS | OPERACIONAL | — |
| SOMACBSIBSISST | VARCHAR2(1) | Define se irá somar o CBS/IBS/IS na base de cálculo do ST/FECP | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
