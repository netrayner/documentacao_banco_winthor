# 📊 Tabela: PCLOGERROWMSAUTOMATICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Filial de processamento | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido a ser processado | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do carregamento a ser processado | OPERACIONAL | — |
| NUMNOTAENT | NUMBER(10,0) | NF entrada a ser processada | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Trans. Entrada a ser processada | OPERACIONAL | — |
| NUMNOTASAIDA | NUMBER(10,0) | NF saída a ser processada | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Trans. Saída a ser processada | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| MOTIVO | VARCHAR2(500) | Motivo do erro de processamento | OPERACIONAL | — |
| DTPROCESSAMENTO | DATE | Data de processamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
