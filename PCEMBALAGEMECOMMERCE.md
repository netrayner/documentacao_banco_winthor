# 📊 Tabela: PCEMBALAGEMECOMMERCE

### Estrutura de Colunas e Restrições

              Tabela                Coluna  Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEMBALAGEMECOMMERCE                    ID  NUMBER(10,0)         Identificador de registro    CHAVE PRIMÁRIA (PK)                        —
PCEMBALAGEMECOMMERCE                  NOME VARCHAR2(255)                 Nome da embalagem            OPERACIONAL                        —
PCEMBALAGEMECOMMERCE        DESCRICAOCURTA VARCHAR2(255)          Descrição da embalagem            OPERACIONAL                        —
PCEMBALAGEMECOMMERCE                 ORDEM   NUMBER(3,0)                Ordem da embalagem            OPERACIONAL                        —
PCEMBALAGEMECOMMERCE           POSSUIGRADE   NUMBER(1,0)           Informa se possui grade            OPERACIONAL                        —
PCEMBALAGEMECOMMERCE           CATEGORIAID  NUMBER(10,0)            Categoria da embalagem            OPERACIONAL                        —
PCEMBALAGEMECOMMERCE               CODPROD   NUMBER(6,0)     Produdo associado a embalagem            OPERACIONAL                        —
PCEMBALAGEMECOMMERCE                 ATIVO   NUMBER(1,0) Indica se a embalagem está ativa            OPERACIONAL                        —
PCEMBALAGEMECOMMERCE                 BONUS  NUMBER(10,0)                Bonus da embalagem            OPERACIONAL                        —
PCEMBALAGEMECOMMERCE          DEFINICAO1ID  NUMBER(10,0) Primeira definição da embalagem            OPERACIONAL                        —
PCEMBALAGEMECOMMERCE          DEFINICAO2ID  NUMBER(10,0)  Segunda definição da embalagem            OPERACIONAL                        —
PCEMBALAGEMECOMMERCE DATAULTIMAATUALIZACAO          DATE               Data de alteração            OPERACIONAL                        —
PCEMBALAGEMECOMMERCE                   URL VARCHAR2(255)                  URL da embalagem            OPERACIONAL                        —
PCEMBALAGEMECOMMERCE    PERCACRESCIMOPRECO  NUMBER(18,6)  Percentual de acrescimo no preço            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*