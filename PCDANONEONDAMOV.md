# 📊 Tabela: PCDANONEONDAMOV

### Estrutura de Colunas e Restrições

         Tabela         Coluna  Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDANONEONDAMOV        CODONDA  VARCHAR2(20)               Código da Onda    CHAVE PRIMÁRIA (PK)                        —
PCDANONEONDAMOV CODEQUIPAMENTO  VARCHAR2(30)        Código do equipamento    CHAVE PRIMÁRIA (PK)                        —
PCDANONEONDAMOV         CODFAB  VARCHAR2(20) Código de fábrica do produto    CHAVE PRIMÁRIA (PK)                        —
PCDANONEONDAMOV          LIVRO VARCHAR2(100)   Livro definido pela Danone            OPERACIONAL                        —
PCDANONEONDAMOV             QT   NUMBER(4,0)                   Quantidade            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*