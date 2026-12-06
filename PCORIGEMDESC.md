# 📊 Tabela: PCORIGEMDESC

### Estrutura de Colunas e Restrições

      Tabela                      Coluna Tipo/Tamanho                                                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCORIGEMDESC                      NUMPED NUMBER(10,0)                                                                   Número do pedido no Winthor            OPERACIONAL                        —
PCORIGEMDESC                   ORIGEMPED  VARCHAR2(1)             Origem do pedido, se 'T' Telemarketing, se  'F' Força de vendas, se 'W' Web, etc.            OPERACIONAL                        —
PCORIGEMDESC                     CODPROD  NUMBER(6,0)                                                                             Código do Produto            OPERACIONAL                        —
PCORIGEMDESC                 CODAUXILIAR NUMBER(20,0)                                                                     Código de barras auxiliar            OPERACIONAL                        —
PCORIGEMDESC                      NUMSEQ NUMBER(20,0)                                                                         Sequência de inserção            OPERACIONAL                        —
PCORIGEMDESC                     PTABELA NUMBER(18,6)                     Preço de tabela encontrado e utilizado  como base para validação de preço            OPERACIONAL                        —
PCORIGEMDESC                  PEMBALAGEM  VARCHAR2(1)                                  Se o preço do produto é por embalagem "S"    ou pela 201 "N"            OPERACIONAL                        —
PCORIGEMDESC                     PERDESC NUMBER(18,6)                                                       Percentual de desconto aplicado no item            OPERACIONAL                        —
PCORIGEMDESC                 PERCBASERCA NUMBER(18,6)                                               Percentual de desconto aplicado no Flex  do RCA            OPERACIONAL                        —
PCORIGEMDESC             PERCDESCPCATIVI  NUMBER(5,2)                                        Percentual de desconto aplicado por Ramo  de Atividade            OPERACIONAL                        —
PCORIGEMDESC                    PERTXFIM  NUMBER(8,4)                                    Se o preço sofreu alteração de taxa do  plano de pagamento            OPERACIONAL                        —
PCORIGEMDESC                  PERACRESPF  NUMBER(8,4)         Percentual de acréscimo Pessoa Física /  Jurídica Isenta aplicado ao preço de  tabela            OPERACIONAL                        —
PCORIGEMDESC                    TIPODESC  VARCHAR2(1)                                        Se o tipo de desconto é Automático "A" ou Flexível "F"            OPERACIONAL                        —
PCORIGEMDESC                   PRECOFIXO  VARCHAR2(1)                                                      Indica se o ptabela gravado é preço fixo            OPERACIONAL                        —
PCORIGEMDESC               CODROTINADESC  VARCHAR2(4)                                     Rotina utilizada para lançamento da  política de desconto            OPERACIONAL                        —
PCORIGEMDESC             CODPOLITICADESC NUMBER(10,0)                                          Código do registro da política de desconto  validado            OPERACIONAL                        —
PCORIGEMDESC            CODROTINABASERCA  VARCHAR2(4)        Rotina utilizada para validar o preço base   de venda para movimentação do Flex do RCA            OPERACIONAL                        —
PCORIGEMDESC          CODPOLITICABASERCA NUMBER(10,0)         Código do registro da política de desconto  validado para movimentação do Flex do RCA            OPERACIONAL                        —
PCORIGEMDESC              BASEDEBCREDRCA  VARCHAR2(1)                  Indica se o percentual de desconto é  descontado ou não do saldo Flex do RCA            OPERACIONAL                        —
PCORIGEMDESC CREDITASOBREPOLITICABASERCA  VARCHAR2(1) Indica se a diferença do preço de tabela e o preço com o desconto é creditado no  Flex do RCA            OPERACIONAL                        —
PCORIGEMDESC                 PRIORITARIA  VARCHAR2(1)        Indica se a política de desconto validado estava ou não parametrizada como Prioritária            OPERACIONAL                        —
PCORIGEMDESC            PRIORITARIAGERAL  VARCHAR2(1)  Indica se a política de desconto validado estava ou não parametrizada como Prioritária Geral            OPERACIONAL                        —
PCORIGEMDESC               ALTERAPTABELA  VARCHAR2(1)                                    Indica se a política de desconto altera o  preço de tabela            OPERACIONAL                        —
PCORIGEMDESC VALIDARPOLITICASDESCCLIBLOQ  VARCHAR2(1)                           Indica se o parâmetro 2618 da rotina 132  estava marcado "S" ou "N"            OPERACIONAL                        —
PCORIGEMDESC                  DTINCLUSAO         DATE                                               Data em que o registro foi inserido na   tabela            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*