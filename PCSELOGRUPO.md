# 📊 Tabela: PCSELOGRUPO

### Estrutura de Colunas e Restrições

     Tabela    Coluna Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSELOGRUPO  CODGRUPO NUMBER(10,0)        Armazena o código do grupo de produtos    CHAVE PRIMÁRIA (PK)                        —
PCSELOGRUPO    FILIAL  VARCHAR2(2) Armazena a filial que poderá utilizar o grupo    CHAVE PRIMÁRIA (PK)                        —
PCSELOGRUPO DESCRICAO VARCHAR2(40)                                 Nome do grupo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*