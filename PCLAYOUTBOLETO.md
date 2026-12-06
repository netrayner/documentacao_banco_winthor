# 📊 Tabela: PCLAYOUTBOLETO

### Estrutura de Colunas e Restrições

        Tabela                 Coluna Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLAYOUTBOLETO                 CODIGO NUMBER(10,0)                   Código identificador    CHAVE PRIMÁRIA (PK)                        —
PCLAYOUTBOLETO                   NOME VARCHAR2(50)                         Nome do layout            OPERACIONAL                        —
PCLAYOUTBOLETO                TAMANHO  NUMBER(4,0)                      Tamanho do Layout            OPERACIONAL                        —
PCLAYOUTBOLETO    BANCOCORRESPONDENTE NUMBER(10,0)       Variavel de banco correspondente            OPERACIONAL                        —
PCLAYOUTBOLETO VARIAVELLINHADIGITAVEL NUMBER(10,0)            Variavel de linha digitável            OPERACIONAL                        —
PCLAYOUTBOLETO                 STATUS VARCHAR2(15) Status da variável, Invalido ou válido            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*