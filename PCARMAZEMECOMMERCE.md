# 📊 Tabela: PCARMAZEMECOMMERCE

### Estrutura de Colunas e Restrições

            Tabela               Coluna Tipo/Tamanho                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCARMAZEMECOMMERCE                   ID NUMBER(22,0)               idenficador incremental    CHAVE PRIMÁRIA (PK)                        —
PCARMAZEMECOMMERCE           COD_FILIAL  VARCHAR2(2)           codigo da filial no WinThor CHAVE ESTRANGEIRA (FK)                   PCFILIAL
PCARMAZEMECOMMERCE ID_ARMAZEM_ECOMMERCE  NUMBER(4,0)            id do armazém no ecommerce            OPERACIONAL                        —
PCARMAZEMECOMMERCE  ID_BRANCH_ECOMMERCE  NUMBER(4,0)  id da filial do armazém no ecommerce            OPERACIONAL                        —
PCARMAZEMECOMMERCE                 NOME VARCHAR2(64)                       nome do armazém            OPERACIONAL                        —
PCARMAZEMECOMMERCE             ENDERECO VARCHAR2(64)                   endereço do armazém            OPERACIONAL                        —
PCARMAZEMECOMMERCE               NUMERO  VARCHAR2(5)                     número do armazém            OPERACIONAL                        —
PCARMAZEMECOMMERCE          COMPLEMENTO VARCHAR2(64)                complemento do armazém            OPERACIONAL                        —
PCARMAZEMECOMMERCE               CIDADE VARCHAR2(32)                     cidade do armazem            OPERACIONAL                        —
PCARMAZEMECOMMERCE                   UF  VARCHAR2(2)                         uf do armazem            OPERACIONAL                        —
PCARMAZEMECOMMERCE                  CEP  VARCHAR2(8)                        cep do armazem            OPERACIONAL                        —
PCARMAZEMECOMMERCE  INTEGRADO_ECOMMERCE  NUMBER(1,0) Indica se esta integrado no ecommerce            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*