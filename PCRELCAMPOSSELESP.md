# 📊 Tabela: PCRELCAMPOSSELESP

### Estrutura de Colunas e Restrições

           Tabela       Coluna  Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRELCAMPOSSELESP CODRELATORIO   NUMBER(4,0)                         CÓDIGO DO RELATORIO            OPERACIONAL                        —
PCRELCAMPOSSELESP     CODCAMPO   NUMBER(6,0)                             CÓDIGO DO CAMPO    CHAVE PRIMÁRIA (PK)                        —
PCRELCAMPOSSELESP    NOMECAMPO VARCHAR2(100)                     NOME DO CAMPO DA TABELA            OPERACIONAL                        —
PCRELCAMPOSSELESP       FUNCAO   VARCHAR2(5)            FUNÇÃO DE AGRUPAMENTO DOS CAMPOS            OPERACIONAL                        —
PCRELCAMPOSSELESP        ORDEM   NUMBER(4,0) ORDEM DOS CAMPOS QUE IRÃO SAIR NO RELATORIO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*