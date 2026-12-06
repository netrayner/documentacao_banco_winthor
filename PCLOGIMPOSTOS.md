# 📊 Tabela: PCLOGIMPOSTOS

### Estrutura de Colunas e Restrições

       Tabela        Coluna   Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGIMPOSTOS     SEQUENCIA   NUMBER(20,0)                   Indica o sequencial da tabela            OPERACIONAL                        —
PCLOGIMPOSTOS          DATA           DATE   Indica a data que foi feita a inserção do log            OPERACIONAL                        —
PCLOGIMPOSTOS        NUMPED   NUMBER(10,0)                       Indica o número do pedido            OPERACIONAL                        —
PCLOGIMPOSTOS       CODPROD    NUMBER(6,0)                      Indica o código do produto            OPERACIONAL                        —
PCLOGIMPOSTOS        NUMSEQ   NUMBER(20,0)         Indica o número de sequencia do produto            OPERACIONAL                        —
PCLOGIMPOSTOS NUMTRANSVENDA   NUMBER(20,0)           Indica o número de transação de venda            OPERACIONAL                        —
PCLOGIMPOSTOS        OBJETO   VARCHAR2(30) Indica qual o objeto que está armazenando o LOG            OPERACIONAL                        —
PCLOGIMPOSTOS     DESCRICAO VARCHAR2(4000)                           Indica o texto do log            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*