# 📊 Tabela: PCDESCONTOCONF

### Estrutura de Colunas e Restrições

        Tabela                        Coluna Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDESCONTOCONF                    USA_CODCLI  VARCHAR2(1)               Define se irá usar o Código do Cliente            OPERACIONAL                        —
PCDESCONTOCONF                   USA_CODEPTO  VARCHAR2(1)          Define se irá usar o Código do Departamento            OPERACIONAL                        —
PCDESCONTOCONF                    USA_CODSEC  VARCHAR2(1)                Define ser irá usar o Código da Seção            OPERACIONAL                        —
PCDESCONTOCONF              USA_CODCATEGORIA  VARCHAR2(1)            Define se irá usar o Código da Categoria             OPERACIONAL                        —
PCDESCONTOCONF                   USA_CODPROD  VARCHAR2(1)              Define ser irá usar o Código do Produto            OPERACIONAL                        —
PCDESCONTOCONF                   USA_CODUSUR  VARCHAR2(1)                             Define se irá usar o RCA            OPERACIONAL                        —
PCDESCONTOCONF                  USA_CODPLPAG  VARCHAR2(1)    Define se irá usar o Código do Plano de Pagamento            OPERACIONAL                        —
PCDESCONTOCONF                 USA_CODFORNEC  VARCHAR2(1)            Define se irá usar o Código do Fornecedor            OPERACIONAL                        —
PCDESCONTOCONF             USA_CODSUPERVISOR  VARCHAR2(1)            Define se irá usar o Código do Supervisor            OPERACIONAL                        —
PCDESCONTOCONF                 USA_NUMREGIAO  VARCHAR2(1)                Define se irá usar o Código da Região            OPERACIONAL                        —
PCDESCONTOCONF                   USA_CODATIV  VARCHAR2(1)     Define se irá usar o Código do Ramo de Atividade            OPERACIONAL                        —
PCDESCONTOCONF                 USA_ORIGEMPED  VARCHAR2(1)                Define se irá usar a Origem do Pedido            OPERACIONAL                        —
PCDESCONTOCONF                  USA_CODPRACA  VARCHAR2(1)                 Define se irá usar o Código da Praça            OPERACIONAL                        —
PCDESCONTOCONF              USA_CODPRODPRINC  VARCHAR2(1)     Define se irá usar o Código do Produto Principal            OPERACIONAL                        —
PCDESCONTOCONF               USA_CLASSEVENDA  VARCHAR2(1)                 Define se irá usar a Classe de Venda            OPERACIONAL                        —
PCDESCONTOCONF                 USA_TIPOCARGA  VARCHAR2(1)     Define se irá usar o Tipo de Entrega Call Center            OPERACIONAL                        —
PCDESCONTOCONF                 USA_CODPRODCB  VARCHAR2(1)  Define se irá usar o Código do Produto Cesta Básica            OPERACIONAL                        —
PCDESCONTOCONF               USA_AREAATUACAO  VARCHAR2(1)           Define se irá usar a Área de Atuação (RCA)            OPERACIONAL                        —
PCDESCONTOCONF                 USA_CODFILIAL  VARCHAR2(1)                Define se irá usar o Código da Filial            OPERACIONAL                        —
PCDESCONTOCONF              USA_CODGRUPOPROD  VARCHAR2(1)     Define se irá usar o Código do Grupo de Produtos            OPERACIONAL                        —
PCDESCONTOCONF                  USA_CODMARCA  VARCHAR2(1)                 Define se irá usar o Código da Marca            OPERACIONAL                        —
PCDESCONTOCONF                   USA_CODREDE  VARCHAR2(1)      Define se irá usar o Código de Rede de Clientes            OPERACIONAL                        —
PCDESCONTOCONF          USA_CODCONDICAOVENDA  VARCHAR2(1)     Define se irá usar o Código da Condição de Venda            OPERACIONAL                        —
PCDESCONTOCONF                    USA_TIPOFJ  VARCHAR2(1)                Define se irá usar o Tipo de Clientes            OPERACIONAL                        —
PCDESCONTOCONF              USA_SUBCATEGORIA  VARCHAR2(1)         Define se irá usar o Código da Sub Categoria            OPERACIONAL                        —
PCDESCONTOCONF                  USA_QTINIFIM  VARCHAR2(1)         Define se irá usar o Intervalo de Quantidade            OPERACIONAL                        —
PCDESCONTOCONF              USA_CODGRUPOREST  VARCHAR2(1)    Define se irá usar o Código do Grupo de Restrição            OPERACIONAL                        —
PCDESCONTOCONF             USA_TIPOGRUPOREST  VARCHAR2(1)      Define se irá usar o Tipo de Grupo de Restrição            OPERACIONAL                        —
PCDESCONTOCONF           USA_VLRMINIMOMAXIMO  VARCHAR2(1)                  Define se irá usar a Faixa de Valor            OPERACIONAL                        —
PCDESCONTOCONF               USA_CODAUXILIAR  VARCHAR2(1)             Define se irá usar o Código da Embalagem            OPERACIONAL                        —
PCDESCONTOCONF                USA_CLASSEPROD  VARCHAR2(1)             Define se irá usar a Classe dos Produtos            OPERACIONAL                        —
PCDESCONTOCONF               USA_TIPOENTREGA  VARCHAR2(1)                 Define se irá usar o Tipo de Entrega            OPERACIONAL                        —
PCDESCONTOCONF USA_APLICADESCSIMPLESNACIONAL  VARCHAR2(1)    Define se irá usar o Desconto P/ Clientes Simples            OPERACIONAL                        —
PCDESCONTOCONF       USA_TIPOAPLICDESCONTOCB  VARCHAR2(1)      Define se irá usar o Tipo Aplicação de Desconto            OPERACIONAL                        —
PCDESCONTOCONF                    OBR_CODCLI  VARCHAR2(1) Define se é Obrigatório Informar o Código do Cliente            OPERACIONAL                        —
PCDESCONTOCONF                   OBR_CODPROD  VARCHAR2(1) Define se é obrigatório informar o Código do Produto            OPERACIONAL                        —
PCDESCONTOCONF                 OBR_CODFILIAL  VARCHAR2(1)   Define se é obrigatório informa o Código da Filial            OPERACIONAL                        —
PCDESCONTOCONF         USA_QTDAPLICACOESDESC  VARCHAR2(1)       Define se irá usar a Qtde. Máxima por Política            OPERACIONAL                        —
PCDESCONTOCONF          USA_QTMINESTPARADESC  VARCHAR2(1)          Define se irá usar a Qtde Mínima de Estoque            OPERACIONAL                        —
PCDESCONTOCONF                   USA_NUMORCA  VARCHAR2(1)                Define se irá usar o Número Orçamento            OPERACIONAL                        —
PCDESCONTOCONF                     OBR_GRUPO  VARCHAR2(1)           Define se irá utilizar validação por grupo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*