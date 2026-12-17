# 📊 Tabela: PCMOVPREFAT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ALIQAVULSADARE | NUMBER(5,2) | Aliquota avulsa de DARE. | OPERACIONAL | — |
| ALIQICMFRETEENT | NUMBER(4,2) | Indicar a alíquota a ser utilizado para tributação do valor de frete CIF. | OPERACIONAL | — |
| ALIQICMOUTRASDESPENT | NUMBER(4,2) | Indicar a alíquota a ser utilizada para tributação do valor de outras despesas. | OPERACIONAL | — |
| ALIQICMS1 | NUMBER(12,4) | Alíquota de ICMS 1. | OPERACIONAL | — |
| ALIQICMS2 | NUMBER(12,4) | Alíquota de ICMS 2. | OPERACIONAL | — |
| ALIQICMSVIGENTE | NUMBER(5,2) | Aliq. ICMS vigente para o produto na UF. | OPERACIONAL | — |
| ALIQICST | NUMBER(4,2) | Alíquota de ICST. | OPERACIONAL | — |
| ALIQSTSAIDA | NUMBER(8,4) | Alíquota de Substituição Tributária para uso em casos de redução de base de st conforme legislação estadual como exemplo legislação do estado de Alagoas. Esta substituição tributária não afeta o valor da venda ou CMV. | OPERACIONAL | — |
| ALIQUOTATIS | NUMBER(5,2) | Aliquota TATIS | OPERACIONAL | — |
| ALTERNATIVO | VARCHAR2(10) | alternativa da formula de tinta. | OPERACIONAL | — |
| APLICPERCIVAPAUTA | VARCHAR2(1) | Aplica %IVA sobre a Pauta ST.. | OPERACIONAL | — |
| APROVEITACREDICMS | VARCHAR2(1) | Campo para indicar se o produto sera aproveitado credito de icms na entrada | OPERACIONAL | — |
| APROVEITACREDITOICMS | VARCHAR2(1) | Aproveita crédito de ICMS | OPERACIONAL | — |
| APROVEITACREDPISCOFINS | VARCHAR2(1) | Código do Vasilhame associado ao produto. \|Campo do tipo numérico, de tamanho 6, sem casas decimais. | OPERACIONAL | — |
| BASEACRESCIMOPF | NUMBER(18,6) | Base de acrescimo | OPERACIONAL | — |
| BASEBCR | NUMBER(18,6) | Base do BCR | OPERACIONAL | — |
| BASEDIFALIQUOTAS | NUMBER(18,6) | Base da diferença entre alíquotas. | OPERACIONAL | — |
| BASEICMS | NUMBER(18,6) | Base de ICMS 1. | OPERACIONAL | — |
| BASEICMS2 | NUMBER(18,6) | Base de ICMS 2. | OPERACIONAL | — |
| BASEICMSADICIONAL | NUMBER(18,6) | Indica o valor Base de ICMS Adicional. | OPERACIONAL | — |
| BASEICMSBCR | NUMBER(18,6) | Base de ICMS do BCR | OPERACIONAL | — |
| BASEICMSULTENT | NUMBER(18,6) | Base de ICMS para última entrada. | OPERACIONAL | — |
| BASEICMSULTENTANT | NUMBER(18,6) | Base de ICMS para última entrada / Anterior. | OPERACIONAL | — |
| BASEICST | NUMBER(18,6) | Base de ICST. | OPERACIONAL | — |
| BASEIVAMEX | NUMBER(18,6) | Utilizado no cálculo do IVA (México) | OPERACIONAL | — |
| BASESTSAIDA | NUMBER(18,6) | Base de Substituição Tributária para uso em casos de redução de base de st conforme legislação estadual, como exemplo legislação do estado de Alagoas. Esta substituição tributária não afeta o valor da venda ou CMV. | OPERACIONAL | — |
| BCISS | NUMBER(18,6) | Indica a base de ISSQN | OPERACIONAL | — |
| BRINDE | VARCHAR2(1) | Brinde. | OPERACIONAL | — |
| CALCBCRMANUAL | VARCHAR2(1) | Calcula BCR Manual ou automatico | OPERACIONAL | — |
| CALCCREDIPI | VARCHAR2(1) | Calcula custo com cred. IPI. | OPERACIONAL | — |
| CAPVOLDNF | NUMBER(5,0) | Capacidade volumetrica DNF. | OPERACIONAL | — |
| CLASSIFICFISCAL | VARCHAR2(20) | Classificação fiscal do produto. | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Cód.Auxiliar do produto. | OPERACIONAL | — |
| CODBASE | VARCHAR2(40) | código da base vendida. | OPERACIONAL | — |
| CODCERTIFIC | NUMBER(8,0) | Código de certificado. | OPERACIONAL | — |
| CODCLI | NUMBER(8,0) | Código do cliente. | OPERACIONAL | — |
| CODDESCONTO | NUMBER(8,0) | Código de desconto (rotina 561) | OPERACIONAL | — |
| CODDEVOL | NUMBER(4,0) | Código de devolução. | OPERACIONAL | — |
| CODECF | VARCHAR2(4) | Cód.de tributação do ECF . | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do Departamento. | OPERACIONAL | — |
| CODEQUIPAMENTO | NUMBER(10,0) | Código do Equipamento. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial. | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Código da filial NF. | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Código da Filial Retira. | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Código fiscal. | OPERACIONAL | — |
| CODFISCALFRETEENT | NUMBER(4,0) | Indicar CFOP a ser utilizado para tributação do valor de frete CIF. | OPERACIONAL | — |
| CODFISCALOUTRASDESPENT | NUMBER(4,0) | Indicar a CFOP a ser utilizado para a tributação do valor de outras despesas. | OPERACIONAL | — |
| CODFORMULA | VARCHAR2(20) | código da formula vendida. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor. | OPERACIONAL | — |
| CODFORNECPROD | NUMBER(6,0) | Código do fornecedor do produto. | OPERACIONAL | — |
| CODFUNCCONF | NUMBER(8,0) | Indica o código do funcionário que realizou a conferência. | OPERACIONAL | — |
| CODFUNCEMBAL | NUMBER(8,0) | Indica o código do funcionário embalador. | OPERACIONAL | — |
| CODFUNCEXPORTACAOWMS | NUMBER(8,0) | Código do funcionário da exportação WMS | OPERACIONAL | — |
| CODFUNCIMPORTACAOWMS | NUMBER(8,0) | Código do funcionário da importação WMS | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código do funcionário do lançamento. | OPERACIONAL | — |
| CODFUNCQUARENTENA | NUMBER(8,0) | Código do funcionário em quarentena. | OPERACIONAL | — |
| CODFUNCREQ | NUMBER(8,0) | Código do funcionário requisição | OPERACIONAL | — |
| CODGENEROFISCAL | NUMBER(6,0) | Código genero fiscal. | OPERACIONAL | — |
| CODICMTAB | NUMBER(8,4) | Código da tabela de ICMS | OPERACIONAL | — |
| CODINTERNO | VARCHAR2(20) | Código interno do produto da empresa | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Código do Motorista. | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | código do operador. | OPERACIONAL | — |
| CODPASSEFISCAL | NUMBER(8,0) | Código do passe fiscal. | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagamento | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto. | OPERACIONAL | — |
| CODPRODDNF | NUMBER(3,0) | Código do produto DNF. | OPERACIONAL | — |
| CODPRODPRINC | NUMBER(6,0) | Código do produto NF | OPERACIONAL | — |
| CODPRODRELEV | NUMBER(10,0) | Código de Produto Relevante. | OPERACIONAL | — |
| CODPRODSINTEGRA | VARCHAR2(20) | Cód.Prod. para envio no arquivo sintegra. | OPERACIONAL | — |
| CODPROMOCAO | VARCHAR2(10) | Código da promoção. | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Código da sequencia | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Código da Situação tributária do PIS/COFINS. | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Código ST | OPERACIONAL | — |
| CODUSUR | NUMBER(8,0) | Código do usuário | OPERACIONAL | — |
| CODVASILHAME | NUMBER(6,0) | Código do vasilhame | OPERACIONAL | — |
| COMPLEMENTO | VARCHAR2(40) | Complemento. | OPERACIONAL | — |
| COMPRACONSIGNADO | VARCHAR2(1) | Indica o produto adquirido em consignação | OPERACIONAL | — |
| CONTROLANUMSERIE | VARCHAR2(1) | Controla número de série. | OPERACIONAL | — |
| CUSTOCONT | NUMBER(18,6) | Custo contábil. | OPERACIONAL | — |
| CUSTOCONTANT | NUMBER(18,6) | Costo contábil anterior. | OPERACIONAL | — |
| CUSTOFIN | NUMBER(18,6) | Custo financeiro. | OPERACIONAL | — |
| CUSTOFINANT | NUMBER(18,6) | Custo financeiro anterior. | OPERACIONAL | — |
| CUSTOFINEST | NUMBER(18,6) | Custo financeiro do estoque | OPERACIONAL | — |
| CUSTOFORNEC | NUMBER(18,6) | Indica o último custo do produto no fornecedor. | OPERACIONAL | — |
| CUSTONFSEMST | NUMBER(18,6) | Custo da NF sem ST. | OPERACIONAL | — |
| CUSTONFSEMSTANT | NUMBER(18,6) | Custo da NF sem ST/anterior. | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Custo Real. | OPERACIONAL | — |
| CUSTOREALANT | NUMBER(18,6) | Custo real anterior. | OPERACIONAL | — |
| CUSTOREALSEMST | NUMBER(18,6) | Custo real sem ST. | OPERACIONAL | — |
| CUSTOREALSEMSTANT | NUMBER(18,6) | Custo real sem ST anterior. | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Custo Reposição | OPERACIONAL | — |
| CUSTOREPANT | NUMBER(18,6) | Custo reposição anterior. | OPERACIONAL | — |
| CUSTOULTENT | NUMBER(18,6) | Custo Última Entrada | OPERACIONAL | — |
| CUSTOULTENTANT | NUMBER(18,6) | Custo Última Entrada anterior. | OPERACIONAL | — |
| CUSTOULTENTANT2 | NUMBER(18,6) | Custo Última Entrada anterior 2. | OPERACIONAL | — |
| CUSTOULTENTFIN | NUMBER(18,6) | Custo Última Entrada financeira. | OPERACIONAL | — |
| CUSTOULTENTFINANT | NUMBER(18,6) | Custo Última Entrada financeira anterior. | OPERACIONAL | — |
| CUSTOULTENTMED | NUMBER(18,6) | Custo Última Entrada média. | OPERACIONAL | — |
| CUSTOULTENTMEDANT | NUMBER(18,6) | Custo Última Entrada média anterior. | OPERACIONAL | — |
| DATAFABRICACAO | DATE | Data de Fabricação. | OPERACIONAL | — |
| DATALIBQUARENTENA | DATE | Data de liberação da quarentena. | OPERACIONAL | — |
| DATAVALIDADE | DATE | Data de validade. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(40) | Descrição do produto. | OPERACIONAL | — |
| DESCRICAO1 | VARCHAR2(45) | Descrição secundaria do produto. | OPERACIONAL | — |
| DTAPURACAO | DATE | Indica a data de apuração rebaixa CMV. | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento. | OPERACIONAL | — |
| DTDENEGADA | DATE | Data denegada | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Campo para indicar se o produto sera aproveitado credito de icms na entrada\|Campo do tipo caracter, de tamanho 1. | OPERACIONAL | — |
| DTEXPORTACAOWMS | DATE | Data de exportação para WMS | OPERACIONAL | — |
| DTFIMCONF | DATE | Indica a data de fim da conferência. | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Data de importação do servidor principal. | OPERACIONAL | — |
| DTIMPORTACAOWMS | DATE | Data de importação para WMS | OPERACIONAL | — |
| DTINICIOCONF | DATE | Indica a data de inicio da conferência. | OPERACIONAL | — |
| DTMOV | DATE | Data de movimentação. | OPERACIONAL | — |
| DTMOVLOG | DATE | Data de movimentação de LOG. | OPERACIONAL | — |
| DTULTENTANT | DATE | Data de última entrada anterior. | OPERACIONAL | — |
| DTWMS | DATE | Data de gravação do WMS. | OPERACIONAL | — |
| DV | NUMBER(1,0) | Digito verificador do produto. | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(12) | Embalagem do produto. | OPERACIONAL | — |
| EQUIPLANC | VARCHAR2(64) | Equipamento Lançamento | OPERACIONAL | — |
| ESTOQUEDESBLOQUEADO | VARCHAR2(1) | Estoque desbloqueado | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Exportado servidor interno. | OPERACIONAL | — |
| FATORCONVDNF | NUMBER(18,6) | Fator de conversão DNF. | OPERACIONAL | — |
| FATORCUSTONATRANSF | NUMBER(18,6) | Indicar a alíquota a ser utilizado para tributação do valor de frete CIF. \|Campo do tipo numérico, de tamanho 4, com 2 casas decimais. | OPERACIONAL | — |
| FUNCLANC | VARCHAR2(30) | Funcionário Lançamento. | OPERACIONAL | — |
| FUNDAPIANO | VARCHAR2(1) | Produto pertencente ao FUNDAP, legislação do Espirito Santos, para impressão de livros fiscais. | OPERACIONAL | — |
| GERAGNRE_CNPJCLIENTE | VARCHAR2(1) | Campo para definir se a GNRE será paga pelo cliente. | OPERACIONAL | — |
| GERAICMSLIVROFISCAL | VARCHAR2(1) | Gera ICMS livro fiscal | OPERACIONAL | — |
| HISTORICO | VARCHAR2(1) | Gerou histórico para o registro, sim ou não. | OPERACIONAL | — |
| HORALANC | VARCHAR2(2) | Hora do lançamento. | OPERACIONAL | — |
| HORAPRODUCAO | DATE | Hora da produção. | OPERACIONAL | — |
| ICMSRESSARC | NUMBER(10,2) | Aliq. ICMS para ressarcimento. | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Indica se o produto é Importado. | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Importados servidor principal. | OPERACIONAL | — |
| INDLOCAL | VARCHAR2(1) | Indicador local | OPERACIONAL | — |
| ISSRETIDO | VARCHAR2(1) | Se ISS retido sobre o valor do serviço prestado. | OPERACIONAL | — |
| ITEMDIVERGENTE | VARCHAR2(1) | Item divergente | OPERACIONAL | — |
| IVA | NUMBER(8,4) | valor do IVA | OPERACIONAL | — |
| IVARESSARC | NUMBER(10,2) | IVA para ressarcimento. | OPERACIONAL | — |
| IVATRIBUT | NUMBER(8,4) | IVA da tributação do produto. | OPERACIONAL | — |
| LOCALIZACAO | VARCHAR2(40) | Localização. | OPERACIONAL | — |
| MINUTOLANC | VARCHAR2(2) | Minuto do lançamento. | OPERACIONAL | — |
| MOVESTOQUECONTABIL | VARCHAR2(1) | Movimenta estoque contabil | OPERACIONAL | — |
| MOVESTOQUEGERENCIAL | VARCHAR2(1) | Movimenta estoque gerencial | OPERACIONAL | — |
| MOVIMENTACONTACORRENTERCA | VARCHAR2(1) | Movimenta conta corrente RCA. | OPERACIONAL | — |
| NBM | VARCHAR2(15) | NCM do produto. | OPERACIONAL | — |
| NUMADICAO | NUMBER(3,0) | Indica o número de adição em que está ligados os produtos. | OPERACIONAL | — |
| NUMBONO | NUMBER(8,0) | Número do bonus | OPERACIONAL | — |
| NUMBONUS | NUMBER(10,0) | Número do bonus | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do carregamento. | OPERACIONAL | — |
| NUMCARANTERIOR | NUMBER(8,0) | Indica o numero do carregamento anterior. | OPERACIONAL | — |
| NUMFORMULARIO | NUMBER(10,0) | Número do formulário. | OPERACIONAL | — |
| NUMFORMULARIO2 | NUMBER(10,0) | Número do formulário 2 | OPERACIONAL | — |
| NUMIDF | VARCHAR2(30) | Número idenficador | OPERACIONAL | — |
| NUMLANCCP | NUMBER(8,0) | Número do lançamento CCP | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote. | OPERACIONAL | — |
| NUMLOTEFAB | VARCHAR2(20) | Indica o número de frabricação do lote. | OPERACIONAL | — |
| NUMNEGOCIACAO | NUMBER(12,0) | Número da negociação. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota. | OPERACIONAL | — |
| NUMNOTADEV | NUMBER(10,0) | Número da nota de devolução. | OPERACIONAL | — |
| NUMOP | NUMBER(8,0) | Número da Ordem de Produção | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido. | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Número da região. | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número da sequencia | OPERACIONAL | — |
| NUMSEQADICAO | NUMBER(3,0) | Indica o número sequencial de controle de adição. | OPERACIONAL | — |
| NUMSEQPED | NUMBER(6,0) | Identificar qual é o produto do pedido de compra que gerou o desdobramento do mesmo no Item da Nota. | OPERACIONAL | — |
| NUMTRANSAVULSA | NUMBER(10,0) | Número de transferência avulsa | OPERACIONAL | — |
| NUMTRANSDEV | NUMBER(10,0) | Número de transferência de devolução | OPERACIONAL | — |
| NUMTRANSDEVFOR | NUMBER(10,0) | Valor do PIS. \|Campo do tipo numérico, de tamanho 18, com 6 casas decimais. | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número de transação de entrada | OPERACIONAL | — |
| NUMTRANSENTORIGDESDLOTE | NUMBER(10,0) | Transação original do desdobramento do lote | OPERACIONAL | — |
| NUMTRANSENTULTENT | NUMBER(10,0) | Número de transação de entrada da ultima entrada | OPERACIONAL | — |
| NUMTRANSENTULTENTANT | NUMBER(10,0) | Número de transação de entrada da ultima entrada anterior | OPERACIONAL | — |
| NUMTRANSHISTORICO | NUMBER(18,0) | Número Transação Histórico Movimentação | OPERACIONAL | — |
| NUMTRANSITEM | NUMBER(18,0) | Número do item relacionado a tabela PCMOVCOMPLE. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSOP | NUMBER(10,0) | Número de transação de ordem de produção | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação de venda | OPERACIONAL | — |
| NUMVERBAOUTRAS | NUMBER(8,0) | Número de outras verbas | OPERACIONAL | — |
| NUMVERBAREBCMV | NUMBER(6,0) | Número da verba CMV | OPERACIONAL | — |
| NUMVOLUMESCONFERENCIA | NUMBER(4,0) | Indica o número de volumes na conferência. | OPERACIONAL | — |
| PAGTOGNRENOMEDOREMETENTE | VARCHAR2(1) | Gerar GNRE em nome do remetente. | OPERACIONAL | — |
| PASSELIVRE | VARCHAR2(1) | Passe Livre. | OPERACIONAL | — |
| PAUTA | NUMBER(18,6) | Pauta | OPERACIONAL | — |
| PBASERCA | NUMBER(18,6) | Preço base do RCA | OPERACIONAL | — |
| PBONIFIC | NUMBER(18,6) | Preço bonificação | OPERACIONAL | — |
| PERACRESCIMOCUSTO | NUMBER(8,4) | Indica o precentual de acrescimo para o produto informática. | OPERACIONAL | — |
| PERACRESCIMOPF | NUMBER(8,4) | Percentual acrescimo | OPERACIONAL | — |
| PERBONIFIC | NUMBER(12,4) | Percentual de bonificação | OPERACIONAL | — |
| PERCAGREGADORST | NUMBER(8,4) | Valor do preço a vista, para realização de cálculo de comissão sobre preço a vista. \|Campo do tipo numérico, de tamanho 18, sendo 6 casas decimais. | OPERACIONAL | — |
| PERCALIQEXT2 | NUMBER(12,4) | Percentual de aliquota externa | OPERACIONAL | — |
| PERCALIQEXTGUIA | NUMBER(12,4) | Percentual da alíquota externa para calculo do ST Guia. | OPERACIONAL | — |
| PERCALIQEXTICMANTECIP | NUMBER(12,4) | Aliquota externa para ICMS antecipado. | OPERACIONAL | — |
| PERCALIQINT2 | NUMBER(12,4) | Percentual de aliquota interna | OPERACIONAL | — |
| PERCALIQINTICMANTECIP | NUMBER(12,4) | Aliquota interna para ICMS antecipado. | OPERACIONAL | — |
| PERCBASERED | NUMBER(8,4) | Percentual de base  de redução | OPERACIONAL | — |
| PERCBASEREDADICIONAL | NUMBER(18,6) | Indica o valor de Redução de Base de ICMS Adicional. | OPERACIONAL | — |
| PERCBASEREDST | NUMBER(8,4) | Percentual de base de redução ST | OPERACIONAL | — |
| PERCBASEREDSTFONTE | NUMBER(8,4) | Percentual de base de redução ST fonte | OPERACIONAL | — |
| PERCBON | NUMBER(12,4) | Percentual de bonificação | OPERACIONAL | — |
| PERCBONOUTRAS | NUMBER(12,2) | Percentual de oturas bonificações | OPERACIONAL | — |
| PERCCREDICMPRESUMIDO | NUMBER(8,4) | Percentual de crédito presumido | OPERACIONAL | — |
| PERCDESC | NUMBER(18,6) | Percentual de desconto | OPERACIONAL | — |
| PERCDESCCOFINS | NUMBER(12,4) | Indica o % de desconto COFINS aplicado na venda. | OPERACIONAL | — |
| PERCDESCFIN | NUMBER(12,4) | Percentual de desconto financeiro | OPERACIONAL | — |
| PERCDESCICMSDIF | NUMBER(8,4) | Percentual do desconto de ICMS Difererido. | OPERACIONAL | — |
| PERCDESCPIS | NUMBER(12,4) | Indica o % de desconto PIS aplicado na venda. | OPERACIONAL | — |
| PERCDESPADICIONAL | NUMBER(12,4) | Percentual de despesa adicional | OPERACIONAL | — |
| PERCDESPDENTRONF | NUMBER(12,4) | Indica o percentual outras despesa na NF. | OPERACIONAL | — |
| PERCDESPFIN | NUMBER(12,4) | Percentual de despesa financeira | OPERACIONAL | — |
| PERCDESPFORANF | NUMBER(12,4) | Indica o percentual de despesa fora da nota. | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(8,4) | Percentual de diferença de tributação. | OPERACIONAL | — |
| PERCDIREITOSADUANEIROS | NUMBER(8,4) | Campo para armazenar o percentual dos direitos aduaneiros. | OPERACIONAL | — |
| PERCFRETE | NUMBER(12,4) | Percentual de frete | OPERACIONAL | — |
| PERCFRETEFOB | NUMBER(12,4) | Percentual de frete FOB | OPERACIONAL | — |
| PERCICM | NUMBER(10,2) | Percentual de ICM | OPERACIONAL | — |
| PERCICM2 | NUMBER(10,2) | Percentual de ICM 2 | OPERACIONAL | — |
| PERCICMCP | NUMBER(10,2) | Percentual de ICM Contas a Pagar | OPERACIONAL | — |
| PERCICMOP | NUMBER(10,2) | Percentual de ICMS de uma nota fical para orgão público | OPERACIONAL | — |
| PERCICMORIGINAL | NUMBER(10,2) | Indica o valor total da verba CMV registrado no pedido. \|Campo do tipo numérico, de tamanho 18, com 6 casas decimais. | OPERACIONAL | — |
| PERCICMRED | NUMBER(12,4) | Percentual de ICM Redução | OPERACIONAL | — |
| PERCICMSDIFERIDO | NUMBER(8,4) | Indica o percentual do ICMS diferido. | OPERACIONAL | — |
| PERCICMSFRETEFOBST | NUMBER(12,4) | Percentual de crédito de ICMS sobre o valor Frete FOB, utilizado no calculo do ST | OPERACIONAL | — |
| PERCIISUSPENSO | NUMBER(8,4) | Percenctual de imposto de importação suspenso para cáculo do PIS, COFINS, ICMS e IPI. | OPERACIONAL | — |
| PERCIMPORTACAO | NUMBER(8,2) | Percentual de importação | OPERACIONAL | — |
| PERCIMPOSTOCONSUMO | NUMBER(8,4) | Campo para armazenar o percentual do imposto de consumo. | OPERACIONAL | — |
| PERCIMPOSTOSELO | NUMBER(8,4) | Campo para armazenar o percentual do imposto de selo. | OPERACIONAL | — |
| PERCIMPPRODUTORURAL | NUMBER(12,2) | Indica o percentual do imposto do produtor rural. | OPERACIONAL | — |
| PERCIMPUREZA | NUMBER(6,3) | Percentual de impureza | OPERACIONAL | — |
| PERCINSS | NUMBER(8,4) | Indica o percentual de INSS. | OPERACIONAL | — |
| PERCINTEIRO | NUMBER(6,3) | Percentual de inteiro | OPERACIONAL | — |
| PERCIPI | NUMBER(12,4) | Percentual de IPI | OPERACIONAL | — |
| PERCISS | NUMBER(8,4) | Percentual de ISS | OPERACIONAL | — |
| PERCIVA | NUMBER(12,4) | Percentual de IVA | OPERACIONAL | — |
| PERCIVA2 | NUMBER(12,4) | Percentual de IVA 2 | OPERACIONAL | — |
| PERCIVAICMANTECIP | NUMBER(12,4) | Aliquota de ICMS antecipado. | OPERACIONAL | — |
| PERCIVAMEX | NUMBER(8,4) | Utilizado no cálculo do IVA (México) | OPERACIONAL | — |
| PERCMEXFPGC | NUMBER(10,6) | Percentual FPGC (México) | OPERACIONAL | — |
| PERCMEXIEPS | NUMBER(10,6) | Percentual do IEPS (México) | OPERACIONAL | — |
| PERCMEXIVA | NUMBER(10,6) | Percentual do IVA (México) | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Percentual de COFINS | OPERACIONAL | — |
| PERCOM | NUMBER(8,4) | Percentual de comissão | OPERACIONAL | — |
| PERCOM2 | NUMBER(8,4) | Percentual de comissão 2 | OPERACIONAL | — |
| PERCOM3 | NUMBER(8,4) | Percentual de comissão 3 | OPERACIONAL | — |
| PERCOM4 | NUMBER(8,4) | Percentual de comissão 4 | OPERACIONAL | — |
| PERCOMFILIALBROKER | NUMBER(8,4) | Indica o percentual de comissão para filial broker. | OPERACIONAL | — |
| PERCOMMOT | NUMBER(8,4) | Indica o percentual de comissão para motorista. | OPERACIONAL | — |
| PERCOMSUP | NUMBER(8,4) | Percentual de comissão por supervisor | OPERACIONAL | — |
| PERCOUTRASDESP | NUMBER(12,4) | Percentual de outras despesas | OPERACIONAL | — |
| PERCOUTROSCUSTOS | NUMBER(12,4) | Percentual de outros custos | OPERACIONAL | — |
| PERCQUEBRADO | NUMBER(6,3) | Percentual quebrado | OPERACIONAL | — |
| PERCREDICMS | NUMBER(10,2) | Indica o percentual de crédito ICMS. | OPERACIONAL | — |
| PERCSEGURO | NUMBER(12,4) | Indica o percentual de seguro. | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | Percentual CST | OPERACIONAL | — |
| PERCSUFRAMA | NUMBER(12,4) | Percentual SUFRAMA | OPERACIONAL | — |
| PERCUMIDADE | NUMBER(6,3) | Percentual umidade | OPERACIONAL | — |
| PERCVENDA | NUMBER(5,2) | Indica o percentual negociado na venda. | OPERACIONAL | — |
| PERCVERMELHO | NUMBER(6,3) | Percentual vermelho | OPERACIONAL | — |
| PERCVLBONIFIC | NUMBER(12,4) | Percentual da verba em dinheiro (segue padrão da tabela PCITEM) | OPERACIONAL | — |
| PERDESCCOM | NUMBER(12,4) | Percentual de desconto da comissão | OPERACIONAL | — |
| PERDESCCUSTO | NUMBER(8,4) | Percentual de desconto do custo | OPERACIONAL | — |
| PERDESCFIN | NUMBER(12,4) | Percentual de desconto financeiro | OPERACIONAL | — |
| PERDESCFLEX | NUMBER(18,6) | Percentual de desconto Flex | OPERACIONAL | — |
| PERDESCISENTOICMS | NUMBER(4,2) | Percentual de desconto isento ICMS | OPERACIONAL | — |
| PERFRETECMV | NUMBER(8,4) | Percentual frete CMV | OPERACIONAL | — |
| PERICM | NUMBER(10,2) | % ICMS produto. | OPERACIONAL | — |
| PERICMFRETE | NUMBER(6,2) | Percentual ICM frete | OPERACIONAL | — |
| PERICMGUIAPROPRIA | NUMBER(5,2) | Percentual de ICM quando é guia própria | OPERACIONAL | — |
| PERICMSANTECIPADO | NUMBER(12,4) | Percentual de ICMS antecipado | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Percentual do PIS | OPERACIONAL | — |
| PERREDCOMISS | NUMBER(18,6) | Percentual de redução da comissão | OPERACIONAL | — |
| PERREDCOMISSSUP | NUMBER(18,6) | Percentual de redução comissão por supervisor | OPERACIONAL | — |
| PESOBRUTO | NUMBER(18,6) | Pedo bruto | OPERACIONAL | — |
| PESOLIQ | NUMBER(12,6) | Peso liquido do produto. | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Indica se o PIS/COFINS é retido. | OPERACIONAL | — |
| PLIQPED | NUMBER(18,6) | Preço líquido do pedido | OPERACIONAL | — |
| PRAZOMEDIO | NUMBER(4,0) | Prazo médio | OPERACIONAL | — |
| PRECOPAUTA | NUMBER(18,6) | Indica o Preço de Pauta. | OPERACIONAL | — |
| PRODBONIFICADO | VARCHAR2(1) | Produto bonificado | OPERACIONAL | — |
| PRODDESCRICAOCONTRATO | VARCHAR2(300) | Campo armazena a descrição do produto registrada no contrato. | OPERACIONAL | — |
| PROMOCAOBIRO | VARCHAR2(1) | Promoção BIRO | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Preço tabela | OPERACIONAL | — |
| PTABELA2 | NUMBER(18,6) | Preço tabela 2 | OPERACIONAL | — |
| PUNIT | NUMBER(18,6) | Preço unitario da mercadoria. | OPERACIONAL | — |
| PUNITCONT | NUMBER(18,6) | Preço unitário | OPERACIONAL | — |
| PUNITNF | NUMBER(18,6) | Preço unitário da NF | OPERACIONAL | — |
| PVENDA1 | NUMBER(18,6) | Valor do preço a vista, para realização de cálculo de comissão sobre preço a vista. | OPERACIONAL | — |
| PVENDABASE | NUMBER(18,6) | Preço de venda base | OPERACIONAL | — |
| PVENDAEMB | NUMBER(12,3) | Preço de venda embalagem | OPERACIONAL | — |
| PVENDAEMBALAGEM | NUMBER(18,6) | Preço de venda embalagem | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade faturada da mercadoria. | OPERACIONAL | — |
| QTAVARIA | NUMBER(20,6) | Quantidade avaria | OPERACIONAL | — |
| QTBLOQUEADA | NUMBER(20,6) | Quantidade bloqueada | OPERACIONAL | — |
| QTCONF | NUMBER(20,6) | Indica a quantidade conferida. | OPERACIONAL | — |
| QTCONT | NUMBER(20,6) | Quantidade | OPERACIONAL | — |
| QTCX | NUMBER(14,6) | Quantidade caixa | OPERACIONAL | — |
| QTDEVOL | NUMBER(20,6) | Quantidade devolvido | OPERACIONAL | — |
| QTEMBALAGEM | NUMBER(12,3) | Quantidade embalagem | OPERACIONAL | — |
| QTESTANT | NUMBER(16,3) | Quantidade estoque anterior | OPERACIONAL | — |
| QTESTGERANT | NUMBER(16,3) | Quantidade estoque gerencial anterior | OPERACIONAL | — |
| QTHORAS | NUMBER(6,2) | Quantidade horas | OPERACIONAL | — |
| QTPECAS | NUMBER(14,6) | Quantidade peças | OPERACIONAL | — |
| QTSALDOEST | NUMBER(16,3) | Quantidade saldo estoque | OPERACIONAL | — |
| QTSALDOESTGER | NUMBER(16,3) | Quantidade saldo estoque gerencial | OPERACIONAL | — |
| QTULTENTANT | NUMBER(16,3) | Quantidade ultima entrada anterior | OPERACIONAL | — |
| QTUNIT | NUMBER(6,2) | Menor Qt.Unitária. | OPERACIONAL | — |
| QTUNITCX | NUMBER(8,2) | Quantidade master. | OPERACIONAL | — |
| QTUNITEMB | NUMBER(18,6) | Indica a quantidade uitaria da embalagem. | OPERACIONAL | — |
| QTVENDAEMB | NUMBER(12,3) | Quantidade venda embralagem | OPERACIONAL | — |
| QUALDIVERGENCIA | VARCHAR2(6) | Divergencia do item | OPERACIONAL | — |
| REDBASEALIQEXT | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo da Aliquota Externa ref a substituição Tributária na Entrada. | OPERACIONAL | — |
| REDBASEIVA | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo de Substituição Tributária na Entrada. | OPERACIONAL | — |
| REFCOR | VARCHAR2(20) | Referencia | OPERACIONAL | — |
| ROTINACAD | VARCHAR2(48) | Gravar a rotina que inseriu o registro na PCMOV | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | Rotina de lançamento | OPERACIONAL | — |
| RUA | NUMBER(4,0) | Rua do produto no estoque. | OPERACIONAL | — |
| SEQMOV | NUMBER(18,0) | GRAVAR A SEQUENCIA DA PCMOV | OPERACIONAL | — |
| SIGLAQUALIDADE | VARCHAR2(10) | sigla da qualidade da tinta. | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situação tributária | OPERACIONAL | — |
| ST | NUMBER(18,6) | Valor do ST | OPERACIONAL | — |
| STATUS | VARCHAR2(2) | Classificação ABC do produto. | OPERACIONAL | — |
| STBCR | NUMBER(18,6) | Situação tributária BCR | OPERACIONAL | — |
| STCLIENTEGNRE | NUMBER(18,6) | Situação tributária cliente GNRE | OPERACIONAL | — |
| STSAIDA | NUMBER(18,6) | Base de Substituição Tributária para uso em casos de redução de base de st conforme legislação estadual, como exemplo legislação do estado de Alagoas. | OPERACIONAL | — |
| TIPODESCAPLICADO | VARCHAR2(2) | Tipo de desconto aplicado | OPERACIONAL | — |
| TIPOEMBALAGEMPEDIDO | VARCHAR2(1) | Tipo da embalagem do item | OPERACIONAL | — |
| TIPOFORNEC | VARCHAR2(1) | Indica o tipo do fornecedor. | OPERACIONAL | — |
| TIPOITEM | VARCHAR2(1) | Utilizado no Faturamento (rotina 1400), gravando os seguintes valores: C - Cesta / I - Item da Cesta / N - nda. | OPERACIONAL | — |
| TIPOMERC | VARCHAR2(2) | Tipo da mercadoria. | OPERACIONAL | — |
| TIPOMERCDEPTO | VARCHAR2(2) | Tipo merc. do departamento do produto. | OPERACIONAL | — |
| TIPOSEPARACAO | VARCHAR2(1) | Indica o tipo de separação. | OPERACIONAL | — |
| TIPOTIS | VARCHAR2(1) | Tipo TIS | OPERACIONAL | — |
| TIPOTRIBUTMEDIC | VARCHAR2(2) | Tipo de tributação medicamento | OPERACIONAL | — |
| TRANSACAOTRANSFERIDA | VARCHAR2(1) | Transferência já efetuada. | OPERACIONAL | — |
| TRGPCLOTE | VARCHAR2(1) | Definir se a trigger que atualiza o PCLOTE foi acionada ao inserir o registro no PCMOV. | OPERACIONAL | — |
| TRIBFEDERAL | VARCHAR2(15) | Tributação federal. | OPERACIONAL | — |
| TRUNCARITEM | VARCHAR2(1) | Para correção de diferenças de truncamento/arredondamento no subtotal do item das impressoras fiscais. | OPERACIONAL | — |
| TXVENDA | NUMBER(8,6) | Taxa de venda | OPERACIONAL | — |
| UFFORNEC | VARCHAR2(2) | UF do fornecedor do produto. | OPERACIONAL | — |
| UNIDADE | VARCHAR2(2) | Unidade de medida do produto. | OPERACIONAL | — |
| USADEBCREDRCABRIND | VARCHAR2(1) | Gerar débito ou crédito para o RCA no pedido brinde. | OPERACIONAL | — |
| VALORDIREITOSADUANEIROS | NUMBER(18,6) | Campo para armazenar o valor dos direitos aduaneiros. | OPERACIONAL | — |
| VALORIMPOSTOCONSUMO | NUMBER(18,6) | Campo para armazenar o valor do imposto de consumo. | OPERACIONAL | — |
| VALORIMPOSTOSELO | NUMBER(18,6) | Campo para armazenar o valor do imposto de selo. | OPERACIONAL | — |
| VALORULTENT | NUMBER(18,6) | Valor ultima entrada | OPERACIONAL | — |
| VALORULTENTANT | NUMBER(18,6) | Valor ultima entrada anterior | OPERACIONAL | — |
| VALORULTENTMED | NUMBER(18,6) | Valor ultima entrada medicamento | OPERACIONAL | — |
| VALORULTENTMEDANT | NUMBER(18,6) | Valor ultima entrada medicamento anterior | OPERACIONAL | — |
| VLACRESCIMOPF | NUMBER(18,6) | Valor acrescimo | OPERACIONAL | — |
| VLACRESCRODAPE | NUMBER(18,6) | Valor acrescimo rodape | OPERACIONAL | — |
| VLADICIONALBCST | NUMBER(18,6) | Valor adicional base CST | OPERACIONAL | — |
| VLADUANEIRA | NUMBER(18,6) | Valor Aduaneira | OPERACIONAL | — |
| VLBASEGNRE | NUMBER(20,6) | Valor base GNRE | OPERACIONAL | — |
| VLBASEIPI | NUMBER(18,6) | Valor base IPI | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(20,6) | Indica o valor da base para o PIS/COFINS. | OPERACIONAL | — |
| VLBASESTFORANF | NUMBER(18,6) | Utilizado no Faturamento (rotina 1400), gravando os seguintes valores: C - Cesta / I - Item da Cesta / N - nda. \|Campo caracter de tamanho 1 | OPERACIONAL | — |
| VLBONIFIC | NUMBER(18,6) | Valor Bonificado | OPERACIONAL | — |
| VLBONIFICOUTRAS | NUMBER(18,6) | Valor bonificado outras | OPERACIONAL | — |
| VLCOFINS | NUMBER(24,6) | Indica o valor do COFINS. | OPERACIONAL | — |
| VLCREDCOFINS | NUMBER(18,6) | Valor de crédito COFINS | OPERACIONAL | — |
| VLCREDICMS | NUMBER(18,6) | Valor crédito ICMS | OPERACIONAL | — |
| VLCREDICMSFRETE | NUMBER(18,6) | Valor crédito ICMS frete | OPERACIONAL | — |
| VLCREDPIS | NUMBER(18,6) | Valor credito PIS | OPERACIONAL | — |
| VLCREDPRESUMIDO | NUMBER(18,6) | Indica o valor do credito presumido de ICMS. | OPERACIONAL | — |
| VLDESCCOM | NUMBER(18,6) | Valor desconto de comissão | OPERACIONAL | — |
| VLDESCCUSTOCMV | NUMBER(12,4) | Valor desconto custo CMV | OPERACIONAL | — |
| VLDESCFIN | NUMBER(18,6) | Valor desconto FIN | OPERACIONAL | — |
| VLDESCFLEX | NUMBER(18,6) | Valor desconto Flex | OPERACIONAL | — |
| VLDESCICMISENCAO | NUMBER(18,6) | Valor desconto ICM isenção | OPERACIONAL | — |
| VLDESCICMSDIF | NUMBER(18,6) | Valor do desconto de ICMS Difererido. | OPERACIONAL | — |
| VLDESCONTO | NUMBER(18,6) | Valor de descpmtp | OPERACIONAL | — |
| VLDESCPISSUFRAMA | NUMBER(18,6) | Valor desconto PIS suframa | OPERACIONAL | — |
| VLDESCREDUCAOCOFINS | NUMBER(24,6) | Indica o valor de desconto COFINS aplicado na venda. | OPERACIONAL | — |
| VLDESCREDUCAOPIS | NUMBER(24,6) | Indica o valor de desconto PIS aplicado na venda. | OPERACIONAL | — |
| VLDESCRODAPE | NUMBER(18,6) | Valor desconto rodapé | OPERACIONAL | — |
| VLDESCSUFRAMA | NUMBER(18,6) | Valor desconto SUFRAMA | OPERACIONAL | — |
| VLDESPADICIONAL | NUMBER(18,6) | Valor despesa adicional | OPERACIONAL | — |
| VLDESPDENTRONF | NUMBER(18,6) | Indica o Valor outras despesas na NF. | OPERACIONAL | — |
| VLDESPFORANF | NUMBER(18,6) | Indica o valor da despesa fora da nota. | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Valor da diferença de aliquotas. | OPERACIONAL | — |
| VLDIFPUNITCONT | NUMBER(18,6) | Valor da diferença entre a soma dos itens e total da nota fiscal. | OPERACIONAL | — |
| VLFRETE | NUMBER(18,6) | Valor de frete | OPERACIONAL | — |
| VLFRETE_RATEIO | NUMBER(18,6) | Indica o valor do frete no raterio. | OPERACIONAL | — |
| VLFRETECONHEC | NUMBER(18,6) | Valor do conhecimento de frete | OPERACIONAL | — |
| VLFRETEPORKG | NUMBER(18,6) | Valor do frete por KG | OPERACIONAL | — |
| VLICMSBCR | NUMBER(18,6) | Valor ICMS BCR | OPERACIONAL | — |
| VLICMSDIFERIDO | NUMBER(14,4) | Indica o valor do ICMS diferido. | OPERACIONAL | — |
| VLIMPORTACAO | NUMBER(18,6) | Valor importação | OPERACIONAL | — |
| VLINDENIZ | NUMBER(18,6) | Valor indenização | OPERACIONAL | — |
| VLINSS | NUMBER(18,6) | Indica o valor do INSS. | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Valor IPI | OPERACIONAL | — |
| VLIPIPORKG | NUMBER(18,6) | Indica valor do IPI por KG. | OPERACIONAL | — |
| VLISS | NUMBER(18,6) | Valor ISS | OPERACIONAL | — |
| VLIVAMEX | NUMBER(18,6) | Utilizado no cálculo do IVA (México) | OPERACIONAL | — |
| VLMEXFPGC | NUMBER(10,6) | Valor do FPGS (México) | OPERACIONAL | — |
| VLMEXIEPS | NUMBER(10,6) | Valor do IEPS (México) | OPERACIONAL | — |
| VLMEXIVA | NUMBER(10,6) | Valor do IVA (México) | OPERACIONAL | — |
| VLOUTRAS_RATEIO | NUMBER(18,6) | Indica o valor de outras despesas no rateio. | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(18,6) | Valor outras despesas | OPERACIONAL | — |
| VLOUTRASDESPIMP | NUMBER(18,6) | Valor outras despesas PMP | OPERACIONAL | — |
| VLOUTROS | NUMBER(18,6) | Valor outros | OPERACIONAL | — |
| VLPAUTA2 | NUMBER(12,4) | Valor pauta 2 | OPERACIONAL | — |
| VLPAUTAICMS | NUMBER(18,6) | Indica o valor de pauta ICMS. | OPERACIONAL | — |
| VLPAUTAICMSANTEC | NUMBER(18,6) | Vl.Pauta para ICMS antecipado. | OPERACIONAL | — |
| VLPERCBON | NUMBER(18,6) | Valor da verba em mercadoria (segue padrão da tabela PCITEM) | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Valor do PIS. | OPERACIONAL | — |
| VLREDCOMISS | NUMBER(18,6) | Valor redução comissão supervisor | OPERACIONAL | — |
| VLREDCOMISSSUP | NUMBER(18,6) | Valor redução comissão supervisor | OPERACIONAL | — |
| VLREPASSE | NUMBER(18,6) | Valor repasse | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Indica o valor do seguro. | OPERACIONAL | — |
| VLSISCOMEX | NUMBER(18,6) | Valor SIS COMEX | OPERACIONAL | — |
| VLSUFRAMA | NUMBER(18,6) | Valor SUFRAMA | OPERACIONAL | — |
| VLULTENTCONTSEMST | NUMBER(18,6) | Valor da última entrada contábil. | OPERACIONAL | — |
| VLULTENTCONTSEMSTANT | NUMBER(18,6) | Valor da última entrada contábil anterior. | OPERACIONAL | — |
| VLVERBACMV | NUMBER(18,6) | Valor verba CMV | OPERACIONAL | — |
| VLVERBACMVCLI | NUMBER(18,6) | Indica o valor total da verba CMV registrado no pedido. | OPERACIONAL | — |
| VOLUME | NUMBER(20,8) | Indica o volume do produto. | OPERACIONAL | — |
| VOLUMEDESEJADO | NUMBER(12,4) | volume de tinta vendido. | OPERACIONAL | — |
| DATACONSOLIDACAOPREFAT | DATE | Data Consolidação Pré Faturamento | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código do Depósito da Filial de Venda | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Código da Promoção Medicamento | OPERACIONAL | — |
| CODMARCA | NUMBER(8,0) | Código da marca do produto que está cadastrado no cadastro de produto | OPERACIONAL | — |
| ALIQCBS | NUMBER(10,4) | Alíquota CBS | OPERACIONAL | — |
| VLCBS | NUMBER(23,10) | Valor da CBS | OPERACIONAL | — |
| VLIBS | NUMBER(23,10) | Valor do IBS calculado. | OPERACIONAL | — |
| CODIGOTRIBUTACAOIS | NUMBER(10,0) | Código da figura tributária na Rotina 4000 | OPERACIONAL | — |
| CSTIS | VARCHAR2(3) | Código de Situação Tributária do Imposto Seletivo E | OPERACIONAL | — |
| CCLASSTRIBIS | VARCHAR2(6) | Código de Classificação Tributária do Imposto Seletivo | OPERACIONAL | — |
| ALIQIS | NUMBER(10,4) | Alíquota do Imposto Seletivo | OPERACIONAL | — |
| VLIS | NUMBER(23,10) | Valor do Imposto Seletivo | OPERACIONAL | — |
| ALIQESPECIFICAIS | NUMBER(10,4) | Alíquota específica por unidade de medida apropriada | OPERACIONAL | — |
| VLBASEIS | NUMBER(23,10) | Valor da Base de Cálculo do Imposto Seletivo | OPERACIONAL | — |
| SOMATOTALNF_IBS | VARCHAR2(1) | Define se o valor do IBS irá somar no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| SOMATOTALNF_CBS | VARCHAR2(1) | Define se o valor do CBS irá somar no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| SOMATOTALNF_IS | VARCHAR2(1) | Define se irá somar o valor do IS no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| DFEREF_CHAVEACESSO | VARCHAR2(45) | Chave de acesso do DF-e referenciado | OPERACIONAL | — |
| DFEREF_NITEM | NUMBER(3,0) | Número do item do documento referenciado | OPERACIONAL | — |
| CODIGOTRIBUTACAOCBSIBS | NUMBER(10,0) | Código da figura tributária na Rotina 4000 | OPERACIONAL | — |
| CSTIBSCBS | VARCHAR2(3) | CST de IBS e CBS | OPERACIONAL | — |
| CCLASSTRIBIBSCBS | VARCHAR2(6) | CClassTrib IBS e CBS | OPERACIONAL | — |
| VLBASEIBSCBS | NUMBER(23,10) | Base de cálculo para IBS CBS | OPERACIONAL | — |
| VLTOTALITEMNFE | NUMBER(18,6) | Valor Total do Item da NF-e | OPERACIONAL | — |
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
| PALIQEFETREGCBS | NUMBER(7,4) | Valor da alíquota da CBS | OPERACIONAL | — |
| VTRIBREGCBS | NUMBER(23,10) | Valor do Tributo da CBS | OPERACIONAL | — |
| PIBSUFCOMPRAGOV | NUMBER(7,4) | Alíquota do IBS de competência do Estado para compra governamental | OPERACIONAL | — |
| VIBSUFCOMPRAGOV | NUMBER(23,10) | Valor do Tributo do IBS da UF calculado  para compra governamental | OPERACIONAL | — |
| PIBSMUNCOMPRAGOV | NUMBER(7,4) | Alíquota do IBS de competência do Município para compra governamental | OPERACIONAL | — |
| VIBSMUNCOMPRAGOV | NUMBER(23,10) | Valor do Tributo do IBS do Município calculado para compra governamental | OPERACIONAL | — |
| PCBGCOMPRAGOV | NUMBER(7,4) | Alíquota da CBS para compra governamental | OPERACIONAL | — |
| VCBSCOMPRAGOV | NUMBER(23,10) | Valor do Tributo da CBS calculado para compra governamental | OPERACIONAL | — |
| VITEM | NUMBER(22,10) | Valor do item | OPERACIONAL | — |
| SOMATOTALNF_CBSIBS | VARCHAR2(1) | Define se o valor do CBSIBS irá somar no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| PERCREDBASEIS | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| CPFRESPTECNICOAGRICOLA | VARCHAR2(14) | CPF Responsável Técnico Agrícola | OPERACIONAL | — |
| NUMRECEITUARIOAGRICOLA | VARCHAR2(30) | Nº Receituário Agrícola | OPERACIONAL | — |
| VCBSESTCRED | NUMBER(15,2) | Valor CBS Estorno de Crédito | OPERACIONAL | — |
| VIBSESTCRED | NUMBER(15,2) | Valor IBS Estorno de Crédito | OPERACIONAL | — |
| VDEVTRIBIBSMUN | NUMBER(23,10) | Valor do tributo devolvido referente ao IBS Mun | OPERACIONAL | — |
| VDEVTRIBIBSUF | NUMBER(23,10) | Valor do tributo devolvido referente ao IBS UF | OPERACIONAL | — |
| VDEVTRIBCBS | NUMBER(23,10) | Valor do tributo devolvido referente ao CBS | OPERACIONAL | — |
| PERIBSCREDPRES | NUMBER(7,4) | Percentual do Crédito Presumido | OPERACIONAL | — |
| VIBSCREDPRES | NUMBER(23,10) | Valor do Crédito Presumido referente ao IBS | OPERACIONAL | — |
| PERCBSCREDPRES | NUMBER(7,4) | Percentual do Crédito Presumido | OPERACIONAL | — |
| VCBSCREDPRES | NUMBER(23,10) | Valor do Crédito Presumido referente ao CBS | OPERACIONAL | — |
| CCREDPRESIBS | NUMBER(2,0) | Código de classificação do crédito presumido IBS | OPERACIONAL | — |
| CCREDPRESCBS | NUMBER(2,0) | Código de classificação do crédito presumido CBS | OPERACIONAL | — |
| VIBSCREDPRESCONDSUS | NUMBER(23,10) | Valor do crédito presumido em condição suspensiva IBS | OPERACIONAL | — |
| VCBSCREDPRESCONDSUS | NUMBER(23,10) | Valor do crédito presumido em condição suspensiva CBS | OPERACIONAL | — |
| CCREDPRES | NUMBER(2,0) | Código de classificação do crédito presumido IBS/CBS | OPERACIONAL | — |
| VBCCREDPRES | NUMBER(23,10) | Base de calculo do crédito presumido IBS/CBS | OPERACIONAL | — |
| PALIQEFETREGCBSZFM | NUMBER(7,4) | Alíquota Efetiva de Referência da CBS | OPERACIONAL | — |
| VTRIBREGCBSZFM | NUMBER(23,10) | Valor do Tributo Regular da CBS | OPERACIONAL | — |
| RETORNO_SERVICO_CBS | CLOB | Retorno completo do serviço Fiscal referente à CBS, armazenado em formato JSON (CLOB) | OPERACIONAL | — |
| RETORNO_SERVICO_IBS | CLOB | Retorno completo do serviço Fiscal referente ao IBS, armazenado em formato JSON (CLOB) | OPERACIONAL | — |
| RETORNO_SERVICO_IS | CLOB | Retorno completo do serviço Fiscal referente ao IS, armazenado em formato JSON (CLOB) | OPERACIONAL | — |
| CATIVSN | VARCHAR2(2) | Código de atividade do Simples Nacional para apuração do IBS/CBS (NT 2026.005) | OPERACIONAL | — |
| PIBSSN | NUMBER(7,4) | Alíquota efetiva do IBS para os Optantes do Simples Nacional (NT 2026.005) | OPERACIONAL | — |
| VIBSSN | NUMBER(13,2) | Valor do IBS para os Optantes do Simples Nacional (NT 2026.005) | OPERACIONAL | — |
| PCBSSN | NUMBER(7,4) | Alíquota efetiva da CBS para os Optantes do Simples Nacional (NT 2026.005) | OPERACIONAL | — |
| VCBSSN | NUMBER(13,2) | Valor da CBS para os Optantes do Simples Nacional (NT 2026.005) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
