# 📊 Tabela: PCCOMPLEMENTOORCAI

### Estrutura de Colunas e Restrições

            Tabela              Coluna Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMPLEMENTOORCAI             NUMORCA NUMBER(10,0)                 Número do Orçamento    CHAVE PRIMÁRIA (PK)                        —
PCCOMPLEMENTOORCAI      NUMSEQITEMORCA NUMBER(20,0)         Número de sequência do item    CHAVE PRIMÁRIA (PK)                        —
PCCOMPLEMENTOORCAI              NUMSEQ NUMBER(10,0)  Número de sequência do complemento    CHAVE PRIMÁRIA (PK)                        —
PCCOMPLEMENTOORCAI             CODCOMP  NUMBER(8,0)               Código do complemento            OPERACIONAL                        —
PCCOMPLEMENTOORCAI         CODAUXILIAR NUMBER(20,0)                     Código Auxiliar            OPERACIONAL                        —
PCCOMPLEMENTOORCAI              QTCOMP NUMBER(20,6)          Quantidade de complementos            OPERACIONAL                        —
PCCOMPLEMENTOORCAI         VLACRESCIMO  NUMBER(8,2)                  Valor do acréscimo            OPERACIONAL                        —
PCCOMPLEMENTOORCAI      TOTALACRESCIMO NUMBER(12,2)            Valor total do acréscimo            OPERACIONAL                        —
PCCOMPLEMENTOORCAI  IMPRIMERESTAURANTE  VARCHAR2(1) Imprime complemento no restaurante.            OPERACIONAL                        —
PCCOMPLEMENTOORCAI IMPRESSORESTAURANTE  VARCHAR2(1)                 STATUS DE IMPRESSAO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*