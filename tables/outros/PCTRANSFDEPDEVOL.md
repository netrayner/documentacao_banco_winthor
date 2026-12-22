# 📊 Tabela: PCTRANSFDEPDEVOL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Transação de venda. | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Transação de entrada. | OPERACIONAL | — |
| CODFILIALDESTINO | VARCHAR2(2) | Código filial destino. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Codigo do produto. | OPERACIONAL | — |
| CODFILIALORIGEM | VARCHAR2(2) | Codigo da filial origem. | OPERACIONAL | — |
| QTTRANSF | NUMBER(22,8) | Quantidade de transferência. | OPERACIONAL | — |
| QTTRANSFCONT | NUMBER(22,8) | Quantidade de transferência contábil. | OPERACIONAL | — |
| DTTRANSF | DATE | Data de transferencia. | OPERACIONAL | — |
| NUMTRANSTRANSFSAIDA | NUMBER(10,0) | Numero de transação da transferencia saida. | OPERACIONAL | — |
| NUMTRANSTRANSFENT | NUMBER(10,0) | Numero de transação da transferencia entrada. | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote. | OPERACIONAL | — |
| DTMOVTRANSF | DATE | Data e hora que é gravada movimentação da transferência | OPERACIONAL | — |
| VOLTARESTOQUEFILIALRETIRA | VARCHAR2(1) | Volta estoque filial retira | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
