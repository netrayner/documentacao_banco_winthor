# 📊 Tabela: PCPRODUTOECOMMERCE

### Estrutura de Colunas e Restrições

            Tabela                Coluna  Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODUTOECOMMERCE                    ID  NUMBER(10,0)        Identificador de registro    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTOECOMMERCE               CODPROD  NUMBER(10,0)       Código do produto winthor CHAVE ESTRANGEIRA (FK)                   PCPRODUT
PCPRODUTOECOMMERCE                  NOME VARCHAR2(255)                  Nome do produto            OPERACIONAL                        —
PCPRODUTOECOMMERCE        DESCRICAOCURTA VARCHAR2(255)           Descrição do produto            OPERACIONAL                        —
PCPRODUTOECOMMERCE                 ORDEM   NUMBER(3,0)                            Ordem            OPERACIONAL                        —
PCPRODUTOECOMMERCE           POSSUIGRADE   NUMBER(1,0)                     Possui grade            OPERACIONAL                        —
PCPRODUTOECOMMERCE          DEFINICAO1ID  NUMBER(10,0)                    Definição 1            OPERACIONAL                        —
PCPRODUTOECOMMERCE          DEFINICAO2ID  NUMBER(10,0)                    Definição 2            OPERACIONAL                        —
PCPRODUTOECOMMERCE           CATEGORIAID  NUMBER(10,0)       Identificador da categoria            OPERACIONAL                        —
PCPRODUTOECOMMERCE                 ATIVO   NUMBER(1,0)                    Ativo(1 ou 0)            OPERACIONAL                        —
PCPRODUTOECOMMERCE                 BONUS  NUMBER(10,0)                           Bônus            OPERACIONAL                        —
PCPRODUTOECOMMERCE DATAULTIMAATUALIZACAO          DATE    Data da última atualização            OPERACIONAL                        —
PCPRODUTOECOMMERCE                   URL VARCHAR2(255)                   Url do produto            OPERACIONAL                        —
PCPRODUTOECOMMERCE     PERCENTUALESTOQUE   NUMBER(6,2)            Percentual do estoque            OPERACIONAL                        —
PCPRODUTOECOMMERCE    PERCACRESCIMOPRECO  NUMBER(18,6) Percentual de acrescimo no preço            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*