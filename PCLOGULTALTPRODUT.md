# 📊 Tabela: PCLOGULTALTPRODUT

### Estrutura de Colunas e Restrições

           Tabela     Coluna Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGULTALTPRODUT  CODFILIAL  VARCHAR2(2)              codigo da filial do produto    CHAVE PRIMÁRIA (PK)                        —
PCLOGULTALTPRODUT    CODPROD  NUMBER(9,0)                        Codigo do produto    CHAVE PRIMÁRIA (PK)                        —
PCLOGULTALTPRODUT DATAULTALT         DATE                 data da ultima alteração            OPERACIONAL                        —
PCLOGULTALTPRODUT  DATPRIMOV         DATE Data da primeira movimentação do produto            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*