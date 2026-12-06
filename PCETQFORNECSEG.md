# 📊 Tabela: PCETQFORNECSEG

### Estrutura de Colunas e Restrições

        Tabela      Coluna Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCETQFORNECSEG    VARIAVEL  VARCHAR2(1)            Possui tamanho variável            OPERACIONAL                        —
PCETQFORNECSEG          AI VARCHAR2(40) Identificador de aplicação Gs1 128    CHAVE PRIMÁRIA (PK)                        —
PCETQFORNECSEG      INICIO       NUMBER                 Início do segmento            OPERACIONAL                        —
PCETQFORNECSEG         FIM       NUMBER                    Fim do segmento            OPERACIONAL                        —
PCETQFORNECSEG    DECIMAIS       NUMBER          Quantidade casas decimais            OPERACIONAL                        —
PCETQFORNECSEG IDETQFORNEC       NUMBER             Identificador etiqueta    CHAVE PRIMÁRIA (PK)                PCETQFORNEC

---
*Documentação gerada automaticamente.*