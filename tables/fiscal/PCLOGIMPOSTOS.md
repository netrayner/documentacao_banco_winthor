# 📊 Tabela: PCLOGIMPOSTOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SEQUENCIA | NUMBER(20,0) | Indica o sequencial da tabela | OPERACIONAL | — |
| DATA | DATE | Indica a data que foi feita a inserção do log | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Indica o número do pedido | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Indica o número de sequencia do produto | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(20,0) | Indica o número de transação de venda | OPERACIONAL | — |
| OBJETO | VARCHAR2(30) | Indica qual o objeto que está armazenando o LOG | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(4000) | Indica o texto do log | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
