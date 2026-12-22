# 📊 Tabela: PCPRODFILIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(10,0) | Código do Produto. | CHAVE PRIMÁRIA (PK) | [PCPRODUT](../core/PCPRODUT.md) |
| CODFILIAL | VARCHAR2(2) | Código da Filial. | CHAVE PRIMÁRIA (PK) | — |
| CODCOMPRADOR | NUMBER(8,0) | Código do Comprador responsável pelo produto na filial. | OPERACIONAL | — |
| PROIBIDAVENDA | VARCHAR2(1) | Indica se o produto está com venda proibida na filial. | OPERACIONAL | — |
| FORALINHA | VARCHAR2(1) | Indica se o produto está fora de linha na filial. | OPERACIONAL | — |
| REVENDA | VARCHAR2(1) | Indica se o produto é para revenda na filial. | OPERACIONAL | — |
| ESTOQUEIDEAL | NUMBER(4,0) | Valor do Estoque Ideal do produto na filial. | OPERACIONAL | — |
| MULTIPLO | NUMBER(18,6) | . | OPERACIONAL | — |
| CHECARMULTIPLOVENDABNF | VARCHAR2(1) | Verificar Multiplo na Venda. | OPERACIONAL | — |
| ACEITAVENDAFRACAO | VARCHAR2(1) | Aceita venda fracionada. | OPERACIONAL | — |
| QTMINAUTOSERV | NUMBER(22,8) | Qtde mínima Auto-Serviço. | OPERACIONAL | — |
| QTMINIMAATACADO | NUMBER(18,6) | Qtde mínima Atacado. | OPERACIONAL | — |
| QTMINIMAATACADOF | NUMBER(22,8) | Qtde mínima Atacado futuro. | OPERACIONAL | — |
| CODDISPESTRUTURA | NUMBER(3,0) | Código dispositivo estrutura. | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Indica o produto ativo na filial. | OPERACIONAL | — |
| UTILIZAQTDESUPMULTIPLA | VARCHAR2(1) | Indica se utiliza integracao WMS?. | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Indica o Pis/Cofins Retido | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Indica o % do Pis. | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Indica o % de Cofins. | OPERACIONAL | — |
| CALCCREDIPI | VARCHAR2(1) | Informa se o produto fará parte do cálculo do valor de IPI. | OPERACIONAL | — |
| CLASSEVENDA | VARCHAR2(1) | Informa a classificação de acordo com o volume de venda (A, B, C) etc. | OPERACIONAL | — |
| CLASSE | VARCHAR2(1) | Classe do produto. | OPERACIONAL | — |
| CLASSEESTOQUE | VARCHAR2(1) | Classe Estoque. | OPERACIONAL | — |
| PERDESCRETENCAO | NUMBER(8,4) | Indica o percentual de desconto retenção. | OPERACIONAL | — |
| CONSIDERASTNFCUSTO | VARCHAR2(1) | Indica se considera ST no custo do produto. | OPERACIONAL | — |
| ABASTEPALETE | VARCHAR2(1) | Abastece palete | OPERACIONAL | — |
| ABASTEPALETECX | VARCHAR2(1) | Abastepaletecx | OPERACIONAL | — |
| CODCARACPROD | NUMBER(6,0) | Descricao coluna CODCARACPROD | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Codfuncultalter | OPERACIONAL | — |
| CODROTINAULTALTER | NUMBER(4,0) | Codrotinaultalter | OPERACIONAL | — |
| CODTIPOESTRUTURAPUL | NUMBER(3,0) | Codtipoestruturapul | OPERACIONAL | — |
| FRACIONADO | VARCHAR2(1) | Fracionado | OPERACIONAL | — |
| LASTROPAL | NUMBER(10,4) | Lastropal | OPERACIONAL | — |
| NIVELMAXIMOARM | NUMBER(4,0) | Nivelmaximoarm | OPERACIONAL | — |
| NIVELMINIMOARM | NUMBER(4,0) | Nivelminimoarm | OPERACIONAL | — |
| NORMAPALETE | VARCHAR2(1) | Normapalete | OPERACIONAL | — |
| PCKROTATIVO | VARCHAR2(1) | Pckrotativo | OPERACIONAL | — |
| PERCTOLERANCIAVAL | NUMBER(6,3) | Perctoleranciaval | OPERACIONAL | — |
| PESOPALETE | NUMBER(10,6) | Pesopalete | OPERACIONAL | — |
| PRAZOVAL | NUMBER(4,0) | Prazoval | OPERACIONAL | — |
| QTPULMAOREGULADOR | NUMBER(4,0) | Qtpulmaoregulador | OPERACIONAL | — |
| RESTRICAOBLOCADO | NUMBER(3,0) | Restricaoblocado | OPERACIONAL | — |
| TIPOCARGA | NUMBER(4,0) | Tipocarga | OPERACIONAL | — |
| TIPOPALPUL | NUMBER(2,0) | Tipopalpul | OPERACIONAL | — |
| TIPOPROD | NUMBER(2,0) | Tipo do Produto — Determina o tipo de produto e que pode ser usado na ordenação da separação, mapa impresso ou rádio frequência. | OPERACIONAL | — |
| USAPULMAOREGULADOR | VARCHAR2(1) | Usapulmaoregulador | OPERACIONAL | — |
| QTTOTPAL | NUMBER(8,2) | Qttotpal | OPERACIONAL | — |
| ALTURAPAL | NUMBER(10,4) | Alturapal | OPERACIONAL | — |
| ESTOQUEPORSERIE | VARCHAR2(1) | Indica o estoque do produto por série. | OPERACIONAL | — |
| USANUMEROSERIE | VARCHAR2(1) | Utilizado para informar se irá controlar número de série na expedição. | OPERACIONAL | — |
| PERCTOLERANCIACORTE | NUMBER(3,0) | Indica o percentual de tolerância de corte. | OPERACIONAL | — |
| GERAICMSLIVROFISCAL | VARCHAR2(1) | Gera ICMS livro fiscal | OPERACIONAL | — |
| GERAICMSLIVROFISCALENT | VARCHAR2(1) | Gera ICMS livro fiscal entrada | OPERACIONAL | — |
| GERAICMSLIVROFISCALDEVFORNEC | VARCHAR2(1) | Gera livro fiscal de devolução a fornecedor. | OPERACIONAL | — |
| PCOMREP1 | NUMBER(6,2) | Indica o percentual de comissão representante. | OPERACIONAL | — |
| PCOMINT1 | NUMBER(6,2) | Indica o percentual de comissão interno. | OPERACIONAL | — |
| PCOMEXT1 | NUMBER(6,2) | Indica o percentual de comissão externo. | OPERACIONAL | — |
| NOVACAIXAFLOWRACK | VARCHAR2(1) | Indica a geração ou não de nova caixa. | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Indica o código da situação tributária refêrente ao PIS/COFINS. | OPERACIONAL | — |
| CONTROLEDEVALIDADE | VARCHAR2(1) | Indica se controla validade do produto. | OPERACIONAL | — |
| CODFIGURA | NUMBER(8,0) | Código da figura tributária. | OPERACIONAL | — |
| PERCALIQVIGINT | NUMBER(18,6) | Alíquota de ICMS para operações internas. | OPERACIONAL | — |
| PERCTOLERANCIADEPURATRANSF | NUMBER(6,3) | CAMPO PARA PODER CONTEMPLAR CÁLCULOS DE PESO VARIÁVEL | OPERACIONAL | — |
| VLPAUTAPISCOFINS | NUMBER(18,6) | Valor pauta PIS/COFINS | OPERACIONAL | — |
| USAPISCOFINSLIT | VARCHAR2(1) | Usa PIS/COFINS por litragem | OPERACIONAL | — |
| BASEPISCOFINSLIT | NUMBER(18,6) | Base PIS/COFINS por litragem | OPERACIONAL | — |
| VLPISLIT | NUMBER(18,6) | Valor PIS por litragem | OPERACIONAL | — |
| VLCOFINSLIT | NUMBER(18,6) | Valor COFINS por litragem | OPERACIONAL | — |
| QTMAXPEDVENDA | NUMBER(18,6) | Quantidade máxima pedido venda | OPERACIONAL | — |
| CODSITTRIBPISCOFINSDEV | NUMBER(3,0) | Código Situação Tributaria PIS/COFINS devolução | OPERACIONAL | — |
| PERCALTERCUSTOENT | NUMBER(6,2) | % Acrecimo preço custo | OPERACIONAL | — |
| CODEXCECAOPISCOFINS | NUMBER(6,0) | Código da exceção PIS/COFINS | CHAVE ESTRANGEIRA (FK) | [PCEXPISCOFINS](../fiscal/PCEXPISCOFINS.md) |
| TIPOVARIACAO | VARCHAR2(1) | Informa se o produto é hibrido, ou seja, utiliza o processo peso variável apenas para quantidade fracionada | OPERACIONAL | — |
| ATUALIZAFILIALGESTAOWMS | VARCHAR2(1) | Informa se o produto deve  ter a filial gestão atualizada no inventário. | OPERACIONAL | — |
| FILIALGESTAOWMS | VARCHAR2(2) | Filial gestão que será atualizada no inventário. | OPERACIONAL | — |
| DIGITARQTMASTER | VARCHAR2(1) | Conversor para Unidade de Venda CX para UN | OPERACIONAL | — |
| PERCMAXVARPVENDA | NUMBER(8,4) | Percentual máximo de variação do preço de compra | OPERACIONAL | — |
| TIPOARREDUNIDMASTER | VARCHAR2(1) | Arredondamento, Unidade Master | OPERACIONAL | — |
| ESTOQUEMIN | NUMBER(16,3) | Quantidade Estoque Mínimo — Quantidade mínima de estoque para fazer reposição de estoque nas lojas | OPERACIONAL | — |
| TIPOESTOQUEMINIMO | VARCHAR2(1) | Tipo Estoque Mínimo — Tipo de calculo do estoque mínimo para fazer reposição de estoque nas lojas | OPERACIONAL | — |
| TIPOESTOQUEMAXIMO | VARCHAR2(1) | Tipo Estoque Máximo — Tipo de calculo do estoque mínimo para fazer reposição de estoque nas lojas | OPERACIONAL | — |
| SUBCLASSE | VARCHAR2(2) | Sub-Classe — Sub-Classe do Produto. Será calculada pela rotina 506 de acordo com os parâmetros informados no cadastro da filial. | OPERACIONAL | — |
| PERCARREDONDA | NUMBER(5,2) | % Arredondamento Reposição — Percentual que define cálculo de arredondamento para reposição do estoque de lojas. | OPERACIONAL | — |
| TIPOSUGESTAO | VARCHAR2(1) | Tipo Sugestão — Tipo que define como será o cálculo da sugestão de reposição para o produto | OPERACIONAL | — |
| ESTOQUEMAX | NUMBER(16,3) | Quantidade Estoque Máxima — Quantidade máxima de estoque para fazer reposição de estoque nas lojas | OPERACIONAL | — |
| USARQTOSUN | VARCHAR2(2) | Usar Qtd. da Os em Unidade | OPERACIONAL | — |
| CODAUXILIARFAV | VARCHAR2(250) | Código Auxiliar Favorito | OPERACIONAL | — |
| EMITIRETQENT | CHAR(1) | Emitir Etiqueta na Entrada | OPERACIONAL | — |
| PERCDESC1 | NUMBER(12,4) | 1º Desconto progressivo | OPERACIONAL | — |
| PERCDESC2 | NUMBER(12,4) | 2º Desconto progressivo | OPERACIONAL | — |
| PERCDESC3 | NUMBER(12,4) | 3º Desconto progressivo | OPERACIONAL | — |
| PERCDESC4 | NUMBER(12,4) | 4º Desconto progressivo | OPERACIONAL | — |
| PERCDESC5 | NUMBER(12,4) | 5º Desconto progressivo | OPERACIONAL | — |
| PERCDESC6 | NUMBER(12,4) | 6º Desconto progressivo | OPERACIONAL | — |
| PERCDESC7 | NUMBER(12,4) | 7º Desconto progressivo | OPERACIONAL | — |
| PERCDESC8 | NUMBER(12,4) | 8º Desconto progressivo | OPERACIONAL | — |
| PERCDESC9 | NUMBER(12,4) | 9º Desconto progressivo | OPERACIONAL | — |
| PERCDESC10 | NUMBER(12,4) | 10º Desconto progressivo | OPERACIONAL | — |
| PERCDESC | NUMBER(12,4) | Desconto pregressivo | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Custo reposição | OPERACIONAL | — |
| PERCACRES | NUMBER(12,6) | Percentual de acrescimo | OPERACIONAL | — |
| PTABELAFORNEC | NUMBER(12,6) | Preço fornecedor | OPERACIONAL | — |
| PERCREDPMC | NUMBER(12,4) | Percentual de redução do PMC | OPERACIONAL | — |
| CODUSUULTALTCOM | NUMBER(8,0) | Usuário altera | OPERACIONAL | — |
| ENVIARFORCAVENDAS | VARCHAR2(1) | Enviar para Força de Vendas | OPERACIONAL | — |
| QTMINSUGCOMPRA | NUMBER(22,8) | Quantidade mínima de compra embalagem do fornecedor. — Qtde Mínima para compra | OPERACIONAL | — |
| USAPMCBASEST | VARCHAR2(1) | Indica se usa PMC na base do ST | OPERACIONAL | — |
| GERABASEPISCOFINSSEMALIQ | VARCHAR2(1) | Defina se deve gerar base de PIS/CONFINS mesmo quando não for informado aliquotas de PIS/CONFINS | OPERACIONAL | — |
| PERCDESC1TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC2TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC3TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC4TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC5TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC6TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC7TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC8TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC9TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC10TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| DTVIGENCIAPOLITICA | DATE | Data de virgência da política comercial | OPERACIONAL | — |
| CUSTOREPANT | NUMBER(18,6) | Preço de compra anterior | OPERACIONAL | — |
| CUSTOREPTAB | NUMBER(18,6) | Preço de compra futuro | OPERACIONAL | — |
| DTULTATUPCOMPRA | DATE | Data da última atualização do preço de compra | OPERACIONAL | — |
| MULTIPLOCOMPRAS | NUMBER(18,6) | Essa informação será utilizada nos botões aumentar e diminuir a quantidade pedida para compra do produto na rotina de pedido de compra de auto-peças. | OPERACIONAL | — |
| CODUSUULTALTCOMTAB | NUMBER(8,0) | Código do último usuário que fez ateração comercial no produto. | OPERACIONAL | — |
| CODROTINAULTALTCOM | NUMBER(8,0) | Código da última rotina que fez ateração comercial no produto. | OPERACIONAL | — |
| CODROTINAULTALTCOMTAB | NUMBER(8,0) | código da última rotina que fez ateração comercial no produto tab. | OPERACIONAL | — |
| DTULTALTCOM | DATE | Data da últuma alteração comercial. | OPERACIONAL | — |
| CONSIDERASTGUIACUSTO | VARCHAR2(1) | Considera ST Guia no Custo. | OPERACIONAL | — |
| CONSIDERASTNFCUSTOCONT | VARCHAR2(1) | Considera ST NF no Custo Contábil. | OPERACIONAL | — |
| CONSIDERASTGUIACUSTOCONT | VARCHAR2(1) | Considera ST Guia no Custo Contábil. | OPERACIONAL | — |
| ORIGMERCTRIB | VARCHAR2(1) | Código de origem da mercadoria na situação tributária | OPERACIONAL | — |
| REGIMEESPECIAL | VARCHAR2(1) | Regime especial | OPERACIONAL | — |
| CODTRIBSEFAZ | VARCHAR2(5) | Código de Tributação da Sefaz. | OPERACIONAL | — |
| CONTROLARFCI | VARCHAR2(1) | CONTROLARFCI. | OPERACIONAL | — |
| VALIDACAPACIDADEPICKING | VARCHAR2(1) | Validar capacidade do picking ao gerar abast | OPERACIONAL | — |
| ICMSDIFERIDO | VARCHAR2(1) | Indica se o produto possui ICMS Diferido | OPERACIONAL | — |
| SUJDESONERACAO | VARCHAR2(1) | Este parâmetro ira dizer se o produto esta ou não sujeito a desoneração | OPERACIONAL | — |
| CNAEDESONERACAO | VARCHAR2(60) | Código CNAE sera utilizado no recálculo desoneração na rotina 1000 | OPERACIONAL | — |
| PERCDESONERACAO | NUMBER(10,2) | Percentual de desoneração será utilizado no recálculo de desoneração na rotina 1000 | OPERACIONAL | — |
| PROTOCOLOICMS1785 | VARCHAR2(1) | Regulamento de ICMS do Estado de São Paulo a ser utilizado nas transferência via 1124. | OPERACIONAL | — |
| DTINICODPRODANTUTICAD | DATE | Data início código produto antes utilizar cadastro produto Winthor | OPERACIONAL | — |
| DTPRIMOVNOVCODPROD | DATE | Data primeira Movimentação novo código produto Winthor | OPERACIONAL | — |
| CODPRODANTUTICAD | VARCHAR2(20) | Código produto antes utilizar cadastro produto Winthor | OPERACIONAL | — |
| DSCPRODANTUTICAD | VARCHAR2(60) | Descrição produto antes utilizar cadastro produto Winthor | OPERACIONAL | — |
| DTFINUTICODPRODANTUTICAD | DATE | Data final utilização código produto antes utilizar cadastro produto Winthor | OPERACIONAL | — |
| NUMEROSSERIECONTROLADOS | NUMBER(10,0) | Quantidade de Número de serie vinculados | OPERACIONAL | — |
| CONTROLANUMSERIE | VARCHAR2(1) | Indica que o produtco controla número de série. | OPERACIONAL | — |
| TIPOESTAGENDA | VARCHAR2(2) | Tipo limite agendamento de entrega | OPERACIONAL | — |
| PERCBON | NUMBER(14,4) | % Bonificação Mercadoria | OPERACIONAL | — |
| VLBONIFIC | NUMBER(18,6) | Valor Bonificação em Dinheiro | OPERACIONAL | — |
| PERCBONIFIC | NUMBER(18,6) | % Bonificação Dinheiro | OPERACIONAL | — |
| VERBADINPORPERC | VARCHAR2(1) | Calcular verba dinheiro por percentual | OPERACIONAL | — |
| PERCBONOUTRAS | NUMBER(18,6) | % Bonificação Outras Verbas | OPERACIONAL | — |
| PERCBONTAB | NUMBER(14,4) | % Bonificação Mercadoria Futuro | OPERACIONAL | — |
| VLBONIFICTAB | NUMBER(18,6) | Valor Bonificação em Dinheiro Futuro | OPERACIONAL | — |
| PERCBONIFICTAB | NUMBER(18,6) | % Bonificação Dinheiro Futuro | OPERACIONAL | — |
| PERCBONOUTRASTAB | NUMBER(18,6) | % Bonificação Outras Verbas Futuro | OPERACIONAL | — |
| PRECOUTILIZADONFE | VARCHAR2(2) | Preço a utilizar na NF-e | OPERACIONAL | — |
| PERCALIQVIGEXT | NUMBER(18,6) | Alíquota de ICMS para operações externas. | OPERACIONAL | — |
| CALCULAIPI | VARCHAR2(1) | Define se irá calcular IPI para o produto na filial | OPERACIONAL | — |
| PERCCARGEFETIV | NUMBER(6,2) | %  Carga Efetiva | OPERACIONAL | — |
| CFOPORIG | NUMBER(8,0) | Cód. Fiscal original da nota | OPERACIONAL | — |
| MODBCST | NUMBER(1,0) | Modalidade da base st nota fiscal | OPERACIONAL | — |
| MODBCSTGUIA | NUMBER(1,0) | Modalidade da base st guia | OPERACIONAL | — |
| PRECOMAXCONSUM | NUMBER(18,6) | Preço máximo consumidor | OPERACIONAL | — |
| CODFILIALRETIRABRINDE | VARCHAR2(2) | Filial retira para itens de BRINDE. | OPERACIONAL | — |
| PERCARGAEFETIVA | NUMBER(18,6) | Percentual de Carga Efetiva | OPERACIONAL | — |
| PERCMARGEMMIN | NUMBER(18,2) | Margem de lucratividade mínima | OPERACIONAL | — |
| SEPARARPORET | CHAR(1) | Produto separa por Equipamento Transitável | OPERACIONAL | — |
| DESCONSIDERARCEST | VARCHAR2(1) | Desconsiderar CEST — Opção para não enviar o CEST nos casos em que o produto não se enquadrar nas situações descritas na legislação Estadual | OPERACIONAL | — |
| CODLOCALARMAZENAGEM | NUMBER(10,0) | Codigo do Local de armazenagem | OPERACIONAL | — |
| GERARPCHISTEST | VARCHAR2(1) | Verificar se o produto irá gerar PCHISTEST | OPERACIONAL | — |
| CONFPEDPDV | VARCHAR2(1) | CONFERIR PRODUTO NA IMPORTAÇÃO PEDIDO PDV | OPERACIONAL | — |
| CNPJFABRICANTE | VARCHAR2(18) | Informar o CNPJ do Fabricante da mercadoria | OPERACIONAL | — |
| INDESCALARELEVANTE | VARCHAR2(1) | Indicador de Produção em escala relevante (S/N) S- Produzido em escala relevante, N- Produzido em escala não relevante | OPERACIONAL | — |
| FABRICANTE | VARCHAR2(60) | Informar o Nome do Fabricante da mercadoria | OPERACIONAL | — |
| USAFORMULACAO | CHAR(1) | Produto utiliza formulação | OPERACIONAL | — |
| PERMITIRBROKERTV5 | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERACRESBASEIPI | NUMBER(18,6) | Percentual que será acrescido na base de calculo da IPI nas operações de transferência (316 TV10/ 1124). | OPERACIONAL | — |
| QTMINGONDOLA | NUMBER(6,0) | Qtde minima para abastecimento da gondola | OPERACIONAL | — |
| QTMAXGONDOLA | NUMBER(6,0) | Qtde máxima para abastecimento da gondola | OPERACIONAL | — |
| CODCADPRIORIDADE | NUMBER(10,0) | Código do cadastro do grupo de prioridade(rotina 4009) | OPERACIONAL | — |
| EXPEDECAIXAFECHADA | CHAR(1) | Define se o produto expede caixa fechada | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Código da filial retira | OPERACIONAL | — |
| PESOBRUTOMASTER | NUMBER(10,3) | Peso bruto da embalagem master | OPERACIONAL | — |
| PESOPECA | NUMBER(20,8) | peso bruto da peça | OPERACIONAL | — |
| CONSIDERACREDSTFCPBCRCUSTOCONT | VARCHAR2(1) | Considera Crédito ST e FCP BCR custo contábil | OPERACIONAL | — |
| CONSIDERACREDSTFCPBCRCUSTOGER | VARCHAR2(1) | Considera Crédito ST e FCP BCR custo gerencial | OPERACIONAL | — |
| CONSIDERACREDICMSBCRCUSTOCONT | VARCHAR2(1) | Considera Crédito ICMS BCR custo contábil | OPERACIONAL | — |
| CONSIDERACREDICMSBCRCUSTOGER | VARCHAR2(1) | Considera Crédito ICMS BCR custo gerencial | OPERACIONAL | — |
| PERMITECREDITOPRESUMIDO | CHAR(1) | Identifica os produtos que podem calcular o crédito presumido. | OPERACIONAL | — |
| CLASSEVENDAQT | VARCHAR2(1) | Classe de Venda em Qtde. | OPERACIONAL | — |
| ESTOQUEPORDTVALIDADEPK | CHAR(1) | Permitir controlar validades no picking | OPERACIONAL | — |
| USAIDENTIFICADORUNICO | VARCHAR2(2) | Identificador único | OPERACIONAL | — |
| ENVIAPRODUTOECOMMERCE | VARCHAR2(1) | Campo para informar se será o produtos  será enviado para o ecommerce, uso exclusido para operações WEB. | OPERACIONAL | — |
| CHAVENATURAL | VARCHAR2(44) | Chave Natural | OPERACIONAL | — |
| PMPFMEDICAMENTO | NUMBER(18,6) | PMPF do Medicamento | OPERACIONAL | — |
| PRECOFABRICA | NUMBER(18,6) | Preço Fábrica do Medicamento | OPERACIONAL | — |
| USAPMPFBASEST | VARCHAR2(1) | Usa Preço Máximo Pessoa Física como Base de ST | OPERACIONAL | — |
| USAPFABBASEST | VARCHAR2(1) | Usa Preço de Fábrica como Base de ST | OPERACIONAL | — |
| PERCREDPMPF | NUMBER(12,4) | Alíquota de redução do Preço Máximo Pessoa Física | OPERACIONAL | — |
| PERCREDPFAB | NUMBER(12,4) | Alíquota de redução do Preço de Fábrica | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| CODGRUPOSEQNFE | NUMBER(10,0) | Grupo de Produto por Série | OPERACIONAL | — |
| INFTECNICA | VARCHAR2(500) | A mensagem inserida nesse campo será gerada no xml/danfe na tag infADprod para atender legislação. | OPERACIONAL | — |
| CALCULAPISCOFINSCOMIPI | VARCHAR2(1) | Considera IPI para cálculo PIS/COFINS | OPERACIONAL | — |
| PERCFCP | NUMBER(12,4) | ALIQUOTA FUNDO DE COMBATE A POBREZA | OPERACIONAL | — |
| SUJFCP | VARCHAR2(1) | Produto sujeito ao Fundo de Combate à Pobreza | OPERACIONAL | — |
| CODFILIALINTEGRACAO | NUMBER(3,0) | Código da Filial de Integração | OPERACIONAL | — |
| USASISTEMATICAPE | VARCHAR2(1) | Produto utiliza Sistemática Pernambucana | OPERACIONAL | — |
| CONSIMPSUSPOUTDESP | VARCHAR2(1) | Considerar impostos suspensos como outras despesas | OPERACIONAL | — |
| SOMACREDCUSTOICMSVLUTENT | VARCHAR2(1) | Somar CredCusto ICMS ao vlultent em nota de importação 3010 | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |
| QTMULTIPLA | NUMBER(18,6) | Quantidade múltipla do atacado | OPERACIONAL | — |
| CUSTOREPANT2 | NUMBER(18,6) | Preço Tabela anterior 2 | OPERACIONAL | — |
| CUSTOREPANT3 | NUMBER(18,6) | Preço tabela anterior 3 | OPERACIONAL | — |
| REGIMEESPECIALBA | VARCHAR2(1) | Regime Especial BA | OPERACIONAL | — |
| REGIMEESPECIALPBMED | VARCHAR2(1) | Regime Especial PB Med | OPERACIONAL | — |
| USAPMPFBASESTMG | VARCHAR2(1) | USA PMPF BASE ST MG | OPERACIONAL | — |
| CODFIGURAFEEF | NUMBER(8,0) | Cód. Figura Feef | OPERACIONAL | — |
| MVAADRCST | NUMBER(12,4) | MVA usada no cálculo do ICMS ST a recuperar/ressarcir em saídas internas p/ contribuintes do Simples (Manual ADRCST — Rotina 4011) | OPERACIONAL | — |
| PERCICMBKPDIFPR | NUMBER(22,4) | Aliquota de ICMS para destaque no XML Diferimento Paraná | OPERACIONAL | — |
| UTILIZAPMPFSTMG | VARCHAR2(1) | Usa PMPF ST MG | OPERACIONAL | — |
| CODROTA | NUMBER(10,0) | Código da rota de abastecimento de compra PCROTACOMPRAC.CODROTA | CHAVE ESTRANGEIRA (FK) | [PCROTACOMPRAC](../compras/PCROTACOMPRAC.md) |

---
*Documentação gerada automaticamente.*
