# 📊 Tabela: PCCATALOGOPENDENCIA

### Estrutura de Colunas e Restrições

             Tabela       Coluna   Tipo/Tamanho       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCATALOGOPENDENCIA           ID   NUMBER(10,0) Identificador de registro    CHAVE PRIMÁRIA (PK)                        —
PCCATALOGOPENDENCIA       CODIGO   NUMBER(10,0)        Código do catáloco            OPERACIONAL                        —
PCCATALOGOPENDENCIA      ASSUNTO  VARCHAR2(100)       Assunto do catálogo            OPERACIONAL                        —
PCCATALOGOPENDENCIA    DESCRICAO  VARCHAR2(250)     Descrição do catálogo            OPERACIONAL                        —
PCCATALOGOPENDENCIA DETALHAMENTO VARCHAR2(4000)  Detalhamento do catálogo            OPERACIONAL                        —
PCCATALOGOPENDENCIA         TIPO   VARCHAR2(50)          Tipo de catálogo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*