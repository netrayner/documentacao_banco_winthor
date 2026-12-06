# 📊 Tabela: PCETQFORNECAIS

### Estrutura de Colunas e Restrições

        Tabela      Coluna  Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCETQFORNECAIS IDETQFORNEC        NUMBER  Identificador eitqueta fornecedor CHAVE ESTRANGEIRA (FK)                PCETQFORNEC
PCETQFORNECAIS          AI  VARCHAR2(40) Identificadoe de aplicação GS1 128            OPERACIONAL                        —
PCETQFORNECAIS      INDICE        NUMBER                             Indice            OPERACIONAL                        —
PCETQFORNECAIS       VALOR VARCHAR2(100)                              Valor            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*