# 📊 Tabela: PCDESCONTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDESCONTO | NUMBER(8,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Cliente | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Departamento | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Seção | OPERACIONAL | — |
| CODCATEGORIA | NUMBER(6,0) | Categoria | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Produto | OPERACIONAL | — |
| PERCDESC | NUMBER(10,4) | % de desconto comercial | OPERACIONAL | — |
| DTINICIO | DATE | Data de início | OPERACIONAL | — |
| DTFIM | DATE | Data de fim | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | RCA | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Plano de pagamento | OPERACIONAL | — |
| BASECREDDEBRCA | VARCHAR2(1) | Altera base para cálculo de débito/crédito de RCA | OPERACIONAL | — |
| UTILIZADESCREDE | VARCHAR2(1) | Utiliza desconto na rede de clientes | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Fornecedor | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Supervisor | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Região | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Funcionário que cadastrou | OPERACIONAL | — |
| DATALANC | DATE | Data de cadastro | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Funcionário da última alteração | OPERACIONAL | — |
| DATAULTALTER | DATE | Data da última alteração | OPERACIONAL | — |
| UF | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODATIV | NUMBER(6,0) | Ramo de atividade | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Origem do pedido | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Praça | OPERACIONAL | — |
| CODPRODPRINC | NUMBER(6,0) | Produto principal | OPERACIONAL | — |
| NUMORCA | NUMBER(10,0) | Indica política de desconto somente para certo orçamento. | OPERACIONAL | — |
| CLASSEVENDA | VARCHAR2(1) | Classe de venda | OPERACIONAL | — |
| APLICADESCONTO | VARCHAR2(1) | Indica se é aplicado o desconto. Opções: S (Sim) e N (Não) | OPERACIONAL | — |
| TIPOCARGA | VARCHAR2(1) | Indica a restrição de desconto por Tipo de Entrega de Pedidos Call Center. | OPERACIONAL | — |
| CREDITASOBREPOLITICA | VARCHAR2(1) | Indica se credita RCA na venda com preço maior que política de desconto que altera base de cálculo de débito/crédito. | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Indica se a política cadastrada utilizará desconto [C - Comercial] ou [F - Financeiro]. | OPERACIONAL | — |
| PERCDESCFIN | NUMBER(10,4) | Indica o percentual de desconto a ser aplicado caso o tipo da política seja [F - Financeiro]. | OPERACIONAL | — |
| ALTERAPTABELA | VARCHAR2(1) | "Alterar preço de tabela ?": Indica se o preço de tabela também será alterado. | OPERACIONAL | — |
| TIPOAPLICDESCONTOCB | VARCHAR2(1) | "Tipo de aplicação de desconto sobre Cesta Básica/Kit": Indica se este desconto se aplica a itens vendidos em cesta básica/kit. | OPERACIONAL | — |
| CODPRODCB | NUMBER(6,0) | "Cesta Básica": Código de produto cesta básica na qual determinado produto, que é item da cesta, terá desconto. | OPERACIONAL | — |
| PERCCOMPROFISSIONALMINIMO | NUMBER(8,4) | Valor minino de percentual de comissão de profissional permitido para o orçamento. | OPERACIONAL | — |
| PERCDESCFORNEC | NUMBER(10,4) | Indica o percentual de desconto concedido ao fornecedor. | OPERACIONAL | — |
| PRIORITARIA | VARCHAR2(1) | Indica se esta campanha é exclusiva e prioritária. Caso exista mais de uma prioritária será utilizada a que tiver o maior percentual de desconto. | OPERACIONAL | — |
| QUESTIONAUSOPRIORITARIA | VARCHAR2(1) | Indica se será questionado o uso da política exclusiva e prioritária na inclusão do pedido de venda. | OPERACIONAL | — |
| AREAATUACAO | VARCHAR2(1) | Indica a área de atuação do RCA. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |
| QTDEMAXIMAPOLITICA | NUMBER(10,4) | Indica a quantidade máxima da política. | OPERACIONAL | — |
| QTDEMAXIMAPEDIDO | NUMBER(10,4) | Indica a quantidade máxima do pedido. | OPERACIONAL | — |
| CODGRUPO | NUMBER(10,0) | Indica o código do grupo de desconto. | OPERACIONAL | — |
| APENASPLPAGMAX | VARCHAR2(1) | Desconto somente para o plano de pagamento. | OPERACIONAL | — |
| PERCOMMINT | NUMBER(10,4) | % Comissao vendedor interno. | OPERACIONAL | — |
| PERCOMREP | NUMBER(10,4) | % Comissao representante. | OPERACIONAL | — |
| PERCOMEXT | NUMBER(10,4) | % Comissao vendedor externo. | OPERACIONAL | — |
| APLICADESCSIMPLESNACIONAL | VARCHAR2(1) | Aplica Desconto simples nacional. | OPERACIONAL | — |
| OBSDESCONTO | VARCHAR2(200) | Observações de desconto | OPERACIONAL | — |
| CODMARCA | NUMBER(8,0) | Código da Marca | OPERACIONAL | — |
| CODREDE | NUMBER(4,0) | Código da Rede | OPERACIONAL | — |
| TIPOFV | VARCHAR2(2) | Tipo Força de Venda | OPERACIONAL | — |
| CODCONDICAOVENDA | NUMBER(6,0) | Condição de venda | OPERACIONAL | — |
| PRIORITARIAGERAL | VARCHAR2(1) | Forçar Aplicação desta Política sobre as Demais. | OPERACIONAL | — |
| CONSIDERACALCGIROMEDIC | VARCHAR2(1) | Considera politica no calculo do giro (medicamentos) | OPERACIONAL | — |
| TIPOFJ | VARCHAR2(1) | Clientes (Pessoa Física, Pessoa Jurídica, Ambas) | OPERACIONAL | — |
| NUMROLO | VARCHAR2(10) | Número do Rolo | OPERACIONAL | — |
| CODIDENTIFICADOR | NUMBER(10,0) | Código identificador de politicas | OPERACIONAL | — |
| CONCEDERMAIORCOMISSREG | VARCHAR2(1) | Determina se será utilizado a maior comissão por regiâo | OPERACIONAL | — |
| PRECOFIXO | NUMBER(10,4) | PREÇO DESCONTO | OPERACIONAL | — |
| CODCLICONV | NUMBER(8,0) | CÓDIGO DO CLIENTE CONVENIADO | OPERACIONAL | — |
| QTDEMINDESCONTO | NUMBER(8,0) | QUANTIDADE MINÍMA PARA SER CONCEDIDO O DESCONTO | OPERACIONAL | — |
| SUBCATEGORIA | NUMBER(8,0) | SUBCATEGORIA DO PRODUTO | OPERACIONAL | — |
| FISCALCAIXA | VARCHAR2(1) | Se o desconto é somente para o fiscal de caixa | OPERACIONAL | — |
| CODLINHAPROD | NUMBER(6,0) | Código da Linha de Produto | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Código da Promoção | OPERACIONAL | — |
| SYNCFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCDESCMAX | NUMBER(10,4) | Percentual máximo de desconto no preço à vista | OPERACIONAL | — |
| QTINI | NUMBER(10,4) | Quantidade inicial para desconto | OPERACIONAL | — |
| QTFIM | NUMBER(10,4) | Quantidade final para desconto | OPERACIONAL | — |
| CODGRUPOREST | NUMBER(6,0) | Código do grupo de restrição | OPERACIONAL | — |
| TIPOGRUPOREST | VARCHAR2(2) | Tipo do grupo de restrição | OPERACIONAL | — |
| PRAZOMAXIMOVENDA | NUMBER(4,0) | PRAZO MÁXIMO DE VENDA | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | CÓDIGO DO FUNCIONÁRIO | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | CÓDIGO COBRANÇA | OPERACIONAL | — |
| VLRMINIMO | NUMBER(18,6) | Valor mínimo para desconto | OPERACIONAL | — |
| VLRMAXIMO | NUMBER(18,6) | Valor máximo para desconto | OPERACIONAL | — |
| TIPODESCONTO | VARCHAR2(1) | Tipo Desconto | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código da embalagem | OPERACIONAL | — |
| CLASSEPROD | VARCHAR2(1) | Classe de Produto | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | número do lote | OPERACIONAL | — |
| CODDESCONTOID | NUMBER(16,0) | Código de identificação que vincula todas as politicas de descontos criadas a partir da mesma inclusão. | OPERACIONAL | — |
| QTDAPLICACOESDESC | NUMBER(10,4) | Quandidade maxima de itens que podem ser vendidos para esse politica de desconto | OPERACIONAL | — |
| QTMINESTPARADESC | NUMBER(10,4) | Quantidade mínima de estoque para conceder desconto | OPERACIONAL | — |
| DTFIMPREV | DATE | Data Fim prevista | OPERACIONAL | — |
| DTINICIOPREV | DATE | Data Inicio prevista | OPERACIONAL | — |
| DTENVIOFLUIG | DATE | Data de envio da solicitação ao Fluig para aprovação | OPERACIONAL | — |
| NUMSOLICITACAOFLUIG | NUMBER(10,0) | Número da solicitação de aprovação do fliug | OPERACIONAL | — |
| TIPOCONTACORRENTE | VARCHAR2(1) | Tipo de conta corrente movimentada: RCA, Supervisor ou Gerente | OPERACIONAL | — |
| PERDESCFORNEC | NUMBER(10,4) | Usado no PCVAR561, percentual de desconto fornecedor. | OPERACIONAL | — |
| TIPOENTREGA | VARCHAR2(2) | tipo de entrega | OPERACIONAL | — |
| PERCFORNEC | NUMBER(10,4) | Percentual custeado pelo fornecedor | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(100) | Indica a descrição da metodologia da campanha de desconto | OPERACIONAL | — |
| NUMVERBA | NUMBER(8,0) | Nr. da verba atribuída a campanha. | OPERACIONAL | — |
| PERCCUSTFORNEC | NUMBER(12,4) | Percentual custeado pelo fornecedor. | OPERACIONAL | — |
| CODESCALONAMENTO | NUMBER(20,0) | Sem descrição | OPERACIONAL | — |
| TK_CODPROMOCAO | NUMBER(20,0) | Sem descrição | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| COMISSAOPRIORITARIA | VARCHAR2(1) | Considera o percentual de desconto encontrado após aplicada a política de desconto na validação da Comissão, para que a comissão da Política seja acatada. | OPERACIONAL | — |
| CODDESCRICAO | NUMBER(6,0) | Código da descrição PCDESCRDESCONTO | OPERACIONAL | — |
| REGRAALTERARDESCONTO | VARCHAR2(1) | Regra de Alteração do Desconto/Preço | OPERACIONAL | — |
| CODFILIALINTEGRACAO | NUMBER(3,0) | Código da Filial de Integração | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data alteração | OPERACIONAL | — |
| TIPOPOLITICAPROMOCAOMED | VARCHAR2(1) | Tipo Política Promoção | OPERACIONAL | — |
| INICIOINTERVALOPROMOCAOMED | NUMBER(10,4) | Início Intervalo Promoção | OPERACIONAL | — |
| FIMINTERVALOPROMOCAOMED | NUMBER(10,4) | Fim Intervalo Promoção | OPERACIONAL | — |
| PRECOFIXOPROMOCAOMED | NUMBER(18,6) | Preço Fixo Promoção | OPERACIONAL | — |
| PARTICIPACOMISSGARANTIDA | VARCHAR2(1) | Participa Comissão Garantida | OPERACIONAL | — |
| PROMOCAOMEDOBRIGATORIO | VARCHAR2(1) | Promoção med Obrigatório | OPERACIONAL | — |
| PERCDESCBASERCA | NUMBER(10,4) | Percentual Desconto Base RCA | OPERACIONAL | — |
| PERCBONIFICMERC | NUMBER(10,4) | Percentual Bonificação | OPERACIONAL | — |
| PERCMARKUPMED | NUMBER(10,4) | Percentual Markup | OPERACIONAL | — |
| PERMITIRAUMENTARQTDEKITMED | VARCHAR2(1) | Permitir Aumentar Qt de Kit | OPERACIONAL | — |
| VALORCOTAMED | NUMBER(18,2) | Valor Cota | OPERACIONAL | — |
| CODIGOINTEGRACAOWMS | VARCHAR2(20) | Código Integração WMS | OPERACIONAL | — |
| VLDESCCMVPROMOCAOMED | NUMBER(18,6) | Valor desconto CMV Promoção | OPERACIONAL | — |
| QTCOMBOMED | NUMBER(10,4) | Quantidade no combo para promoções | OPERACIONAL | — |
| IGNORARMARGEMMINIMAPLANOPGTO | VARCHAR2(1) | Ignorar margem mínima do plano de pagamento | OPERACIONAL | — |
| QTMINIMAMED | NUMBER(10,4) | Quantidade mínima do medicamento | OPERACIONAL | — |
| GRUPO_VALIDACAO | VARCHAR2(1000) | Grupo atendido na validação | OPERACIONAL | — |
| OBRIGATORIOPARCIALMED | VARCHAR2(1) | Obrigatório Parcial | OPERACIONAL | — |
| QTMINMIXFORNECEDORMED | NUMBER(10,4) | Quantidade Minima de Mix do Fornecedor | OPERACIONAL | — |
| CODFILTROAVANCADO | NUMBER(10,0) | Código do Filtro Avançado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
