# 📊 Tabela: PCCOTAFV

### Estrutura de Colunas e Restrições

  Tabela             Coluna  Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOTAFV            CODPROD   NUMBER(8,0)                        Código do produto    CHAVE PRIMÁRIA (PK)                        —
PCCOTAFV             NUMSEQ  NUMBER(20,0)                    Sequencial do produto    CHAVE PRIMÁRIA (PK)                        —
PCCOTAFV            CODCONC  VARCHAR2(40)                    Codigo do Concorrente    CHAVE PRIMÁRIA (PK)                        —
PCCOTAFV             CGCCLI  VARCHAR2(18)                           CGC do cliente    CHAVE PRIMÁRIA (PK)                        —
PCCOTAFV            CODUSUR   NUMBER(8,0)                            Codigo do rca    CHAVE PRIMÁRIA (PK)                        —
PCCOTAFV               DATA          DATE                                     Data    CHAVE PRIMÁRIA (PK)                        —
PCCOTAFV             CODCLI   NUMBER(8,0)                        Codigo do cliente            OPERACIONAL                        —
PCCOTAFV      OBSERVACAO_PC VARCHAR2(300)           Mensagem de retorno da package            OPERACIONAL                        —
PCCOTAFV          IMPORTADO   NUMBER(1,0)           Flag de controle de importação            OPERACIONAL                        —
PCCOTAFV              PUNIT  NUMBER(18,6)                             Preço cotado            OPERACIONAL                        —
PCCOTAFV          NUMREGIAO   NUMBER(4,0)                         Numero da regiao            OPERACIONAL                        —
PCCOTAFV          CODFILIAL   VARCHAR2(2)                         Codigo da Filial            OPERACIONAL                        —
PCCOTAFV            PTABELA  NUMBER(18,6)        Preço de tabela do produto cotado            OPERACIONAL                        —
PCCOTAFV           CODPLPAG   NUMBER(4,0)             Codigo do plano de pagamento            OPERACIONAL                        —
PCCOTAFV           CUSTOFIN  NUMBER(18,6)                         Custo Financeiro            OPERACIONAL                        —
PCCOTAFV          CUSTOREAL  NUMBER(18,6)                               Custo Real            OPERACIONAL                        —
PCCOTAFV              PRAZO   NUMBER(4,0)                                    Prazo            OPERACIONAL                        —
PCCOTAFV            DATADOC          DATE                           Data Documento            OPERACIONAL                        —
PCCOTAFV          PRECOCON1  NUMBER(10,2)                      Preço concorrente 1            OPERACIONAL                        —
PCCOTAFV          PRECOCON2  NUMBER(10,2)                      Preço concorrente 2            OPERACIONAL                        —
PCCOTAFV          PRECOCON3  NUMBER(10,2)                      Preço concorrente 3            OPERACIONAL                        —
PCCOTAFV          PRECOCON4  NUMBER(10,2)                      Preço concorrente 4            OPERACIONAL                        —
PCCOTAFV          PRECOCON5  NUMBER(10,2)                      Preço concorrente 5            OPERACIONAL                        —
PCCOTAFV                OBS  VARCHAR2(30)                               observação            OPERACIONAL                        —
PCCOTAFV               OBS2 VARCHAR2(500)                             Observação 2            OPERACIONAL                        —
PCCOTAFV            ESTOQUE   VARCHAR2(1)             Flag de indicação de estoque            OPERACIONAL                        —
PCCOTAFV        CODAUXILIAR  NUMBER(20,0)                          Codigo Auxiliar            OPERACIONAL                        —
PCCOTAFV              LISTA   NUMBER(6,0)                                    Lista            OPERACIONAL                        —
PCCOTAFV PERCMAXDESCMERCADO   NUMBER(7,4) Percentual Maximo de desconto do Mercado            OPERACIONAL                        —
PCCOTAFV        CODPRODCONC   NUMBER(6,0)         Codigo do produto no concorrente            OPERACIONAL                        —
PCCOTAFV         DTINCLUSAO          DATE              Data de inclusão da Cotação            OPERACIONAL                        —
PCCOTAFV        DTALTERACAO          DATE             Data de Alteração da Cotação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*