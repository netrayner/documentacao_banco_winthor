# 📊 Tabela: PCEMBALAGEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAUXILIAR | NUMBER(20,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(12) | Sem descrição | OPERACIONAL | — |
| UNIDADE | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| QTUNIT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PTABELA | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PVENDA | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| DTULTALTPTABELA | DATE | Sem descrição | OPERACIONAL | — |
| DTULTALTPVENDA | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCALTPTABELA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCALTPVENDA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| QTMAXVENDA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| MARGEM_ESP | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| MARGEM | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| DTULTALTCOM | DATE | Sem descrição | OPERACIONAL | — |
| EXPORTACAMPO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PRAZOVAL | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| POFERTA | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| DTOFERTAINI | DATE | Sem descrição | OPERACIONAL | — |
| DTOFERTAFIM | DATE | Sem descrição | OPERACIONAL | — |
| PRECOANTERIOR | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| EXCLUIDO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERMITEMULTIPLICACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| USABALANCATOLEDO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TIPOEMBALAGEM | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTEMISSAOETIQ | DATE | Sem descrição | OPERACIONAL | — |
| QTMINGONDOLA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QTMAXGONDOLA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NUMSEQATU | NUMBER | Sem descrição | OPERACIONAL | — |
| FATORPRECO | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| QTMINATACADOF | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| PTABELAATAC | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PVENDAATAC | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PRECOANTERIORATAC | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| QTMINIMAATACADO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTMINIMAATACADOF | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| ENVIAFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| MARGEMATAC_ESP | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| DTULTALTPTABELAATAC | DATE | Sem descrição | OPERACIONAL | — |
| DTULTALTPVENDAATAC | DATE | Sem descrição | OPERACIONAL | — |
| MARGEMATAC | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| MARGEMIDEALATAC | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| DTOFERTAATACINI | DATE | Sem descrição | OPERACIONAL | — |
| DTOFERTAATACFIM | DATE | Sem descrição | OPERACIONAL | — |
| POFERTAATAC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PESOBRUTO | NUMBER(20,8) | Indica o Peso Bruto da embalagem. | OPERACIONAL | — |
| PESOLIQ | NUMBER(20,8) | Indica o Peso Líquido da embalagem. | OPERACIONAL | — |
| ENVIABALANCA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| QTMULTIPLA | NUMBER(6,0) | Indica a quantidade múltipla embalagem. | OPERACIONAL | — |
| PERMITEVENDAATACADO | VARCHAR2(1) | Indica restrição de venda por embalagem para o Atacado. | OPERACIONAL | — |
| DESCRICAOECF | VARCHAR2(40) | Indica a descrição do ECF. | OPERACIONAL | — |
| ACEITAPRECOREPLICADO | VARCHAR2(1) | Indica se a embalagem deve ou não replicação de preço. | OPERACIONAL | — |
| LAYOUTETIQUETA | VARCHAR2(40) | Definição de layout para embalagem. | OPERACIONAL | — |
| PERVARIACAOPTABELA | NUMBER(20,8) | Indica o percentual de variação de preço. | OPERACIONAL | — |
| DTEMISSAOETIQPOFERTAS | DATE | Indica a data de emissão da etiqueta de oferta. | OPERACIONAL | — |
| DTULTALTERSRVPRC | DATE | Indica a data da ultima alteração nesta tabela. | OPERACIONAL | — |
| FATORCONVERSAO | NUMBER(20,8) | Indica o fator de conversão para o da unidade da embalagem. | OPERACIONAL | — |
| UNMEDIDA | VARCHAR2(4) | Indica a unidade de medida utilizada para a embalagem. | OPERACIONAL | — |
| CODFUNCALTPTABELAATAC | NUMBER(8,0) | Código Funcionário que alterou o preço de tabela atacado. | OPERACIONAL | — |
| CODFUNCALTPVENDAATAC | NUMBER(8,0) | Código Funcionário que alterou o preço de venda atacado. | OPERACIONAL | — |
| CODFUNCALTPOFERTA | NUMBER(8,0) | Código Funcionário que alterou o preço de oferta. | OPERACIONAL | — |
| CODFUNCALTPOFERTAATAC | NUMBER(8,0) | Código Funcionário que alterou o preço de oferta atacado. | OPERACIONAL | — |
| PERDESCCARTAOFIDELIDADE | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(255) | Código MD-5 | OPERACIONAL | — |
| CONTROLEVASILHAME | VARCHAR2(1) | Controle Vasilhame | OPERACIONAL | — |
| CODFUNCINATIVO | NUMBER(8,0) | Funcionário desativação embalagem | OPERACIONAL | — |
| DTINATIVO | DATE | Data desativação embalagem | OPERACIONAL | — |
| MOTIVOOFERTA | VARCHAR2(60) | Motivo da oferta | OPERACIONAL | — |
| DTULTALT | DATE | Data  e hora de última alteração no registro | OPERACIONAL | — |
| USARESTAURANTE | VARCHAR2(1) | Usa embalagem em restaurante | OPERACIONAL | — |
| IMPDATAEMBALAGEMBALANCA | VARCHAR2(1) | Exporta data da embalagem para balanças | OPERACIONAL | — |
| ENVIAINFNUTRI | VARCHAR2(1) | Exportar as informações nutricionais da embalagem para balança | OPERACIONAL | — |
| PTABELAWEB | NUMBER(8,2) | Preço futuro que será aplicado ao produto disponibilizado na web | OPERACIONAL | — |
| PVENDAWEB | NUMBER(8,2) | Preço de venda que será aplicado ao produto disponibilizado na web | OPERACIONAL | — |
| POFERTAWEB | NUMBER(8,2) | Preço de oferta que será aplicado ao produto disponibilizado na web | OPERACIONAL | — |
| DTOFERTAWEBINI | DATE | Data do inicio do período de vigência do preço de oferta do produto disponibilizado na web | OPERACIONAL | — |
| DTOFERTAWEBFIM | DATE | Data do fim do período de vigência da oferta do produto disponibilizado na web | OPERACIONAL | — |
| SITUACAOWEB | VARCHAR2(1) | Situação do Produto | OPERACIONAL | — |
| DESCRICAOWEB | VARCHAR2(100) | Descrição do Produto na WEB | OPERACIONAL | — |
| QTDIAS | NUMBER(3,0) | Qt. Dias para estoque segurança | OPERACIONAL | — |
| QTFIXAMULTIPLICCHECKOUT | NUMBER(9,3) | Quantidade fixa para multiplicação no checkout | OPERACIONAL | — |
| DTULTALTPTABELAWEB | DATE | Data da última alteração do preço de tabela para web | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código da cobrança | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| QTEMISSAOETIQ | NUMBER(8,0) | Quantidade de etiquetas a emitir desta embalagem | OPERACIONAL | — |
| CODINFEXTRABAL | NUMBER(6,0) | Informação extra usada para vincular uma receita ao exportar a embalagem para a balança. | OPERACIONAL | — |
| TARAF | NUMBER(7,3) | Tara da balança | OPERACIONAL | — |
| PERMITEVENDACOMINTERNO | VARCHAR2(1) | Permite venda com código interno - PDV. | OPERACIONAL | — |
| INDICPESAGEMOBRIGATORIA | VARCHAR2(1) | Indica se a pesagem e obrigatória - PDV | OPERACIONAL | — |
| INDICPERMITEPORPREVENDA | VARCHAR2(1) | Indica se o produto só pode ser vendido dentro de uma pré venda. | OPERACIONAL | — |
| INDICPERMITEDIGITACAOPRECO | VARCHAR2(1) | Permite digitação de preço. | OPERACIONAL | — |
| INDICPERMITEDIGITACAODESCONTO | VARCHAR2(1) | Permite digitação de desconto. | OPERACIONAL | — |
| INDICGERARCODPESOVAR | VARCHAR2(1) | Permite gerar código peso variável. | OPERACIONAL | — |
| INDICALERTAQUANTIDADE | VARCHAR2(1) | Indica se o sistema deve apresentar o alerta de quantidade para operador. | OPERACIONAL | — |
| INDICPRODUCAOPROPRIA | VARCHAR2(1) | Indica a produção própria. | OPERACIONAL | — |
| CODDIGITAQTDE | VARCHAR2(1) | Permite digitação da quantidade. | OPERACIONAL | — |
| PTABELAANT | NUMBER(12,3) | Preço futuro anterior | OPERACIONAL | — |
| PTABELAATACANT | NUMBER(12,3) | Preço futuro atacado anterior | OPERACIONAL | — |
| PVENDAWEBANT | NUMBER(18,6) | Preço venda web anterior da embalagem. | OPERACIONAL | — |
| PTABELAWEBANT | NUMBER(18,6) | Preço futuro web anterior. | OPERACIONAL | — |
| PCOMINT1 | NUMBER(6,2) | Taxa de comissão para vendedor interno. | OPERACIONAL | — |
| PCOMEXT1 | NUMBER(6,2) | Taxa de comissão para vendedor externo. | OPERACIONAL | — |
| PCOMREP1 | NUMBER(6,2) | Taxa de comissão para representante. | OPERACIONAL | — |
| BEBALCOOLICA | VARCHAR2(1) | Definição de Item como bebida alcoolica ou não. | OPERACIONAL | — |
| DTAPLICPRECOVAREJO | DATE | Data de agendamento de preço futuro varejo. | OPERACIONAL | — |
| DTAPLICPRECOATAC | DATE | Data de agendamento de preço futuro atacado. | OPERACIONAL | — |
| INDCVENDECODINTERNO | VARCHAR2(1) | Permite vender com código interno. | OPERACIONAL | — |
| SOCIOTORCEDOR | VARCHAR2(1) | Embalagem sócio torcedor | OPERACIONAL | — |
| DESTINOOFERTAVAREJO | VARCHAR2(2) | Define para onde será aplicado o preço de oferta de varejo | OPERACIONAL | — |
| DESTINOOFERTAATAC | VARCHAR2(2) | Define para onde será aplicado o preço de oferta de atacado | OPERACIONAL | — |
| GIROMES | NUMBER(16,3) | Giro mês da embalagem | OPERACIONAL | — |
| GIROMEDIODIA | NUMBER(16,3) | Giro médio dia da embalagem | OPERACIONAL | — |
| DTULTALTGIRO | DATE | Data da última alteração de giro | OPERACIONAL | — |
| ENVIATELEMARKETING | VARCHAR2(1) | Envia telemarketing | OPERACIONAL | — |
| ENVIAFRENTECAIXA | VARCHAR2(1) | Envia frente de caixa | OPERACIONAL | — |
| IMPRIMERESTAURANTE | VARCHAR2(1) | Imprime restaurante | OPERACIONAL | — |
| ALTURA | NUMBER(20,8) | Altura da embalagem | OPERACIONAL | — |
| LARGURA | NUMBER(20,8) | Largura da embalagem | OPERACIONAL | — |
| COMPRIMENTO | NUMBER(20,8) | Comprimento da embalagem | OPERACIONAL | — |
| VOLUME | NUMBER(20,8) | Volume da embalagem | OPERACIONAL | — |
| OBRIGALEITURACODBARRA | VARCHAR2(1) | Obriga leitura de código de barras da embalagem | OPERACIONAL | — |
| IMPRESSAORESTAURANTE | VARCHAR2(1) | Permite impressão restaurante. | OPERACIONAL | — |
| PRODUTOCOZINHA | VARCHAR2(1) | Informa se é producao de cozinha. | OPERACIONAL | — |
| TEMPOPREPARO | NUMBER(5,0) | Tempo de Preparo no caso de produto de cozinha. | OPERACIONAL | — |
| TEMPOALERTA | NUMBER(5,0) | Tempo de alerta para o preparo no caso de produto de cozinha. | OPERACIONAL | — |
| PERMITEIMPRESSAOETIQUETA | VARCHAR2(1) | Flag para indicar se embalagem permite impressão de Etiqueta | OPERACIONAL | — |
| USAECOMMERCEUNILEVER | VARCHAR2(1) | Valida se a embalagem será enviada ou não para o e-commerce da Unilever | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| USAETIQUETAANTIFURTO | VARCHAR2(1) | INDICA SE PRODUTO POSSUI ETIQUETA ANTI-FURTO | OPERACIONAL | — |
| ACEITAMARGEMREPLICADA | CHAR(1) | Define se aceita ou não replicação de margem | OPERACIONAL | — |
| ENVIAPENTREGA | CHAR(1) | Valor para definir se o produto é ou não a pronta entrega | OPERACIONAL | — |
| INFOPRODWEB | CLOB | Informações do Produto WEB | OPERACIONAL | — |
| IDCIASHOP | NUMBER(10,0) | Indentificador do embalagem vindo do ciashop | OPERACIONAL | — |
| PRODSEMCODBARRAS | CHAR(1) | Define se o produto tem ou não código de barras para listagem de embalagens no Caixa | OPERACIONAL | — |
| PERMITEVENDACRTALIMENTACAO | VARCHAR2(1) | Define se permite ou não vender o produto utilizando cartão alimentação | OPERACIONAL | — |
| QTDVIASIMPRESSAOCOZINHA | NUMBER(8,0) | Quantidade de vias de impressão para embalagens que utilizam a opção "Produto Cozinha" | OPERACIONAL | — |
| JUSTIFICATIVAPRECO | VARCHAR2(50) | JUSTIFICATIVA DE ALTERACAO DE PRECO | OPERACIONAL | — |
| CODFRACIONADOR | VARCHAR2(4) | Código do Fracionador | OPERACIONAL | — |
| CODAUXILIARANTERIOR | NUMBER(20,0) | Código auxiliar que possuía antes de ser editado. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| ENVIAECOMMERCE | VARCHAR2(1) | E enviado para o e commerce | OPERACIONAL | — |
| ATIVOECOMMERCE | VARCHAR2(1) | Está ativo para o e-commerce | OPERACIONAL | — |
| CODFILIALINTEGRACAO | NUMBER(3,0) | Código da filial de integração | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |
| DTCADASTRO | TIMESTAMP(6) | Data de cadastro | OPERACIONAL | — |
| DTULALTERINTEGRA | TIMESTAMP(6) | Data alteração | OPERACIONAL | — |
| CHECAPESOETIQUETA | VARCHAR2(1) | Indica se a embalagem deve realizar checagem de peso e etiqueta durante os processos operacionais | OPERACIONAL | — |
| FORMULA_BASE_CBSIBS | CLOB | Formula da Base de Cálculo do CBS e IBS | OPERACIONAL | — |
| FORMULA_BASE_IS | CLOB | Formula da Base de Cálculo do IS | OPERACIONAL | — |
| VLCBS | NUMBER(23,10) | Valor do imposto CBS | OPERACIONAL | — |
| VLIBS | NUMBER(23,10) | Valor do imposto IBS | OPERACIONAL | — |
| VLIS | NUMBER(23,10) | Valor do imposto IS | OPERACIONAL | — |
| FORMULA_BASE_CBSIBS_TAB | CLOB | Formula da Base de Cálculo do CBS e IBS pela Tabela | OPERACIONAL | — |
| FORMULA_BASE_IS_TAB | CLOB | Formula da Base de Cálculo do IS pela Tabela | OPERACIONAL | — |
| ALIQCBSTAB | NUMBER(18,6) | Alíquota do CBS | OPERACIONAL | — |
| ALIQIBSTAB | NUMBER(18,6) | Alíquota do IBS | OPERACIONAL | — |
| ALIQISTAB | NUMBER(18,6) | Alíquota do IS | OPERACIONAL | — |
| PVENDAATAC1 | NUMBER(12,3) | Descricao coluna PVENDAATAC1 | OPERACIONAL | — |
| PVENDA1 | NUMBER(12,3) | Descricao coluna PVENDA1 | OPERACIONAL | — |
| ALIQCBS | NUMBER(18,6) | Alíquota do CBS | OPERACIONAL | — |
| ALIQIBS | NUMBER(18,6) | Alíquota do IBS | OPERACIONAL | — |
| ALIQIS | NUMBER(18,6) | Alíquota do IS | OPERACIONAL | — |
| VLCBSTAB | NUMBER(23,10) | Valor de tabela do imposto CBS | OPERACIONAL | — |
| VLIBSTAB | NUMBER(23,10) | Valor de tabela do imposto IBS | OPERACIONAL | — |
| VLISTAB | NUMBER(23,10) | Valor de tabela do imposto IS | OPERACIONAL | — |
| PTABELA1 | NUMBER(12,3) | PTabela mais impostos | OPERACIONAL | — |
| PTABELAATAC1 | NUMBER(12,3) | PTabelaAtac mais impostos | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
