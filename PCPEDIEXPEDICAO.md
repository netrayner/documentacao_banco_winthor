# 📊 Tabela: PCPEDIEXPEDICAO

### Estrutura de Colunas e Restrições

         Tabela       Coluna Tipo/Tamanho                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPEDIEXPEDICAO CODEXPEDICAO NUMBER(20,0)                   CÓDIGO DE EXPEDICAO    CHAVE PRIMÁRIA (PK)                        —
PCPEDIEXPEDICAO       NUMPED NUMBER(10,0)             NÚMERO DO PEDIDO EXPEDIDO            OPERACIONAL                        —
PCPEDIEXPEDICAO      CODPROD  NUMBER(6,0)            CÓDIGO DO PRODUTO EXPEDIDO            OPERACIONAL                        —
PCPEDIEXPEDICAO       NUMSEQ NUMBER(20,0) NÚMERO SEQUENCIAL DO PRODUTO EXPEDIDO            OPERACIONAL                        —
PCPEDIEXPEDICAO   QTEXPEDIDA NUMBER(20,6)        QUANTIDADE EXPEDIDA DO PRODUTO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*