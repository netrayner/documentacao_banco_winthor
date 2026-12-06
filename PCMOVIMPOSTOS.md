# 📊 Tabela: PCMOVIMPOSTOS

### Estrutura de Colunas e Restrições

       Tabela               Coluna Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVIMPOSTOS        NUMTRANSVENDA NUMBER(10,0)    Número da transação de venda.            OPERACIONAL                        —
PCMOVIMPOSTOS              CODPROD  NUMBER(6,0)               Código do produto.            OPERACIONAL                        —
PCMOVIMPOSTOS               NUMSEQ NUMBER(20,0)  Número de sequência do produto.            OPERACIONAL                        —
PCMOVIMPOSTOS          NUMTRANSENT NUMBER(10,0)  Número da transação de entrada.            OPERACIONAL                        —
PCMOVIMPOSTOS PERCICMSCOMPLEMENTAR  NUMBER(8,4) Percentual de ICMS complementar.            OPERACIONAL                        —
PCMOVIMPOSTOS   VLICMSCOMPLEMENTAR NUMBER(18,6)      Valor do ICMS complementar.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*