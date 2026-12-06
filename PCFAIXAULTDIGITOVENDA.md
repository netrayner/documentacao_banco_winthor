# 📊 Tabela: PCFAIXAULTDIGITOVENDA

### Estrutura de Colunas e Restrições

               Tabela    Coluna Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFAIXAULTDIGITOVENDA  CODFAIXA  NUMBER(6,0) Codigo da faixa de valores(número sequencial)    CHAVE PRIMÁRIA (PK)                        —
PCFAIXAULTDIGITOVENDA VLINICIAL NUMBER(22,6)             Valor inicial da faixa de valores            OPERACIONAL                        —
PCFAIXAULTDIGITOVENDA   VLFINAL NUMBER(22,6)               Valor final da faixa de valores            OPERACIONAL                        —
PCFAIXAULTDIGITOVENDA CODFILIAL  VARCHAR2(2)                              Código da filial            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*