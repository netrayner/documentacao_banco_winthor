# 📊 Tabela: PCMOVSELOPREFAT

### Estrutura de Colunas e Restrições

         Tabela                 Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVSELOPREFAT                CODGUIA VARCHAR2(14)                    Código da Guia            OPERACIONAL                        —
PCMOVSELOPREFAT            NUMTRANSENT NUMBER(10,0)    Número de Transação de Entrada            OPERACIONAL                        —
PCMOVSELOPREFAT           NUMTRANSITEM NUMBER(10,0)       Número de Movimentação Item            OPERACIONAL                        —
PCMOVSELOPREFAT          NUMTRANSVENDA NUMBER(10,0)      Número de Transação de Saída            OPERACIONAL                        —
PCMOVSELOPREFAT                QTSAIDA NUMBER(10,0)                  Quantidade Saída            OPERACIONAL                        —
PCMOVSELOPREFAT DATACONSOLIDACAOPREFAT         DATE Data Consolidação Pré Faturamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*