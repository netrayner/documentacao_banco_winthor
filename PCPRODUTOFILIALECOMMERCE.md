# 📊 Tabela: PCPRODUTOFILIALECOMMERCE

### Estrutura de Colunas e Restrições

                  Tabela                Coluna Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODUTOFILIALECOMMERCE                    ID NUMBER(10,0)  Identificador de registro    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTOFILIALECOMMERCE             PRODUTOID NUMBER(10,0)   Identificador do produto            OPERACIONAL                        —
PCPRODUTOFILIALECOMMERCE             CODFILIAL  VARCHAR2(2)           Código da filial            OPERACIONAL                        —
PCPRODUTOFILIALECOMMERCE       CODIGOECOMMERCE NUMBER(10,0)        Código do ecommerce            OPERACIONAL                        —
PCPRODUTOFILIALECOMMERCE DATAULTIMAATUALIZACAO         DATE Data da última atualização            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*