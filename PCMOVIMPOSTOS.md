# 📊 Tabela: PCMOVIMPOSTOS

> **Descrição (Oracle):** Tabela para registrar os impostos da venda e ou entrada

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto. | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número de sequência do produto. | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da transação de entrada. | OPERACIONAL | — |
| PERCICMSCOMPLEMENTAR | NUMBER(8,4) | Percentual de ICMS complementar. | OPERACIONAL | — |
| VLICMSCOMPLEMENTAR | NUMBER(18,6) | Valor do ICMS complementar. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
