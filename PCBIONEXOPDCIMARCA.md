# 📊 Tabela: PCBIONEXOPDCIMARCA

### Estrutura de Colunas e Restrições

            Tabela         Coluna  Tipo/Tamanho         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBIONEXOPDCIMARCA         ID_PDC  NUMBER(10,0)     Identificação do pedido            OPERACIONAL                        —
PCBIONEXOPDCIMARCA      SEQUENCIA  NUMBER(10,0) Sequência do item no pedido            OPERACIONAL                        —
PCBIONEXOPDCIMARCA CODIGO_PRODUTO VARCHAR2(100)           Código do produto            OPERACIONAL                        —
PCBIONEXOPDCIMARCA     NOME_MARCA VARCHAR2(300)               Nome da marca            OPERACIONAL                        —
PCBIONEXOPDCIMARCA   CODIGO_MARCA  VARCHAR2(15)             Código da marca            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*