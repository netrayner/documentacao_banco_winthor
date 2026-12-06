# 📊 Tabela: PCRECEITAPRODUCAO

### Estrutura de Colunas e Restrições

           Tabela               Coluna  Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRECEITAPRODUCAO            CODFILIAL   VARCHAR2(2)                             Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCRECEITAPRODUCAO              CODPROD   NUMBER(6,0)                  Código do produto produzido    CHAVE PRIMÁRIA (PK)                        —
PCRECEITAPRODUCAO     PRODUZIDOUNIDADE  NUMBER(22,6)                          Unidade da produção            OPERACIONAL                        —
PCRECEITAPRODUCAO          PRODUZIDOKG  NUMBER(22,6)                     KG produzido por receita            OPERACIONAL                        —
PCRECEITAPRODUCAO        PRODUZIDOPESO  NUMBER(22,6)                   Peso produzido por receita            OPERACIONAL                        —
PCRECEITAPRODUCAO   CAPACIDADEEQUIPMAX  NUMBER(22,6)             Capacidade máxima do equipamento            OPERACIONAL                        —
PCRECEITAPRODUCAO   CAPACIDADEEQUIPMIN  NUMBER(22,6)             Capacidade mínima do equipamento            OPERACIONAL                        —
PCRECEITAPRODUCAO         TEMPOPREPARO  NUMBER(22,6)                             Tempo de preparo            OPERACIONAL                        —
PCRECEITAPRODUCAO      PESOINGREDIENTE  NUMBER(22,6)                  Peso total dos ingredientes            OPERACIONAL                        —
PCRECEITAPRODUCAO            PERDAEMKG  NUMBER(22,6)                                  Perda em KG            OPERACIONAL                        —
PCRECEITAPRODUCAO    PERDAEMPRECENTUAL  NUMBER(22,6)                          Perda em percentual            OPERACIONAL                        —
PCRECEITAPRODUCAO         PRECOUNIDADE  NUMBER(22,6)                            Preço por unidade            OPERACIONAL                        —
PCRECEITAPRODUCAO              PRECOKG  NUMBER(22,6)                                 Preço por KG            OPERACIONAL                        —
PCRECEITAPRODUCAO       PRECOMAODEOBRA  NUMBER(22,6)                       Preço por mão de obras            OPERACIONAL                        —
PCRECEITAPRODUCAO       PRECOEMBALAGEM  NUMBER(22,6)                          Preço por embalagem            OPERACIONAL                        —
PCRECEITAPRODUCAO    PRECOINGREDIENTES  NUMBER(22,6)                       Preço por ingredientes            OPERACIONAL                        —
PCRECEITAPRODUCAO           PRECOFINAL  NUMBER(22,6)                                  Preço final            OPERACIONAL                        —
PCRECEITAPRODUCAO    PRODUZIRNASEGUNDA   VARCHAR2(1)                            Produz na segunga            OPERACIONAL                        —
PCRECEITAPRODUCAO      PRODUZIRNATERCA   VARCHAR2(1)                              Produz na terça            OPERACIONAL                        —
PCRECEITAPRODUCAO     PRODUZIRNAQUARTA   VARCHAR2(1)                             Produz na quarta            OPERACIONAL                        —
PCRECEITAPRODUCAO     PRODUZIRNAQUINTA   VARCHAR2(1)                             Produz na quinta            OPERACIONAL                        —
PCRECEITAPRODUCAO      PRODUZIRNASEXTA   VARCHAR2(1)                              Produz na sexta            OPERACIONAL                        —
PCRECEITAPRODUCAO    PRODUZIRNSASABADO   VARCHAR2(1)                             Produz no sábado            OPERACIONAL                        —
PCRECEITAPRODUCAO    PRODUZIRNADOMINGO   VARCHAR2(1)                            Produz no domingo            OPERACIONAL                        —
PCRECEITAPRODUCAO                SETOR  VARCHAR2(15)                                        Setor            OPERACIONAL                        —
PCRECEITAPRODUCAO         QTPRODUCAO01  NUMBER(22,6)                   Quantidade para produção 1            OPERACIONAL                        —
PCRECEITAPRODUCAO         QTPRODUCAO02  NUMBER(22,6)                   Quantidade para produção 2            OPERACIONAL                        —
PCRECEITAPRODUCAO         QTPRODUCAO03  NUMBER(22,6)                   Quantidade para produção 3            OPERACIONAL                        —
PCRECEITAPRODUCAO         QTPRODUCAO04  NUMBER(22,6)                   Quantidade para produção 4            OPERACIONAL                        —
PCRECEITAPRODUCAO         QTPRODUCAO05  NUMBER(22,6)                   Quantidade para produção 5            OPERACIONAL                        —
PCRECEITAPRODUCAO         QTPRODUCAO06  NUMBER(22,6)                   Quantidade para produção 6            OPERACIONAL                        —
PCRECEITAPRODUCAO         QTPRODUCAO07  NUMBER(22,6)                   Quantidade para produção 7            OPERACIONAL                        —
PCRECEITAPRODUCAO         QTPRODUCAO08  NUMBER(22,6)                   Quantidade para produção 8            OPERACIONAL                        —
PCRECEITAPRODUCAO       ETIQUETATITULO VARCHAR2(100)                           Título da etiqueta            OPERACIONAL                        —
PCRECEITAPRODUCAO  ETIQUETAINGREDIENTE          CLOB                     Ingredientes na etiqueta            OPERACIONAL                        —
PCRECEITAPRODUCAO    NUMDIASVENCIMENTO   NUMBER(4,0)      Número de dias de vencimento / validade            OPERACIONAL                        —
PCRECEITAPRODUCAO            MODOFAZER          CLOB                                Modo de fazer            OPERACIONAL                        —
PCRECEITAPRODUCAO           DTCADASTRO          DATE                             Data de cadastro            OPERACIONAL                        —
PCRECEITAPRODUCAO          DTALTERACAO          DATE                            Data de alteração            OPERACIONAL                        —
PCRECEITAPRODUCAO        CODUSUARIOINC   NUMBER(8,0)                Código do usuário que incluiu            OPERACIONAL                        —
PCRECEITAPRODUCAO        CODUSUARIOALT   NUMBER(8,0)                Código do usuário que alterou            OPERACIONAL                        —
PCRECEITAPRODUCAO     PRODUZIRNASABADO   VARCHAR2(1)                             Produz no sábado            OPERACIONAL                        —
PCRECEITAPRODUCAO    PERDAEMPERCENTUAL  NUMBER(18,6)              Percentual de perda na produção            OPERACIONAL                        —
PCRECEITAPRODUCAO              CUSTOKG  NUMBER(22,6)                                 Custo por kg            OPERACIONAL                        —
PCRECEITAPRODUCAO       CUSTOEMBALAGEM  NUMBER(22,6)                           Custo da embalagem            OPERACIONAL                        —
PCRECEITAPRODUCAO     CODSETORPRODUCAO   VARCHAR2(5)                  Código do setor de produção            OPERACIONAL                        —
PCRECEITAPRODUCAO              TOTALKG  NUMBER(22,6)                           Valor total por kg            OPERACIONAL                        —
PCRECEITAPRODUCAO     ESTOQUEPRODUTOKG   VARCHAR2(1)  Estoque do produto por KG senão por Unidade            OPERACIONAL                        —
PCRECEITAPRODUCAO PERCVARIACAOPRODUCAO  NUMBER(22,6) Percentual de variação de produção permitida            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*