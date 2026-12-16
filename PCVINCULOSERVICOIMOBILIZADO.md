# 📊 Tabela: PCVINCULOSERVICOIMOBILIZADO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial da operação. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor da operação. | OPERACIONAL | — |
| CODLOCALIZACAOBEM | NUMBER(6,0) | Código de localização do bem. | OPERACIONAL | — |
| CODPRODIMOBPRI | NUMBER(6,0) | Código do produto imobilizado principal | OPERACIONAL | — |
| CODRESPONSAVELBEM | NUMBER(8,0) | Código responsável do bem | OPERACIONAL | — |
| DTENTRADA | DATE | Data da Entrada | OPERACIONAL | — |
| DTCANCEL | DATE | Data de Cancelamento | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da Nota | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(10,0) | Número da transação | OPERACIONAL | — |
| TIPOTRANSACAO | VARCHAR2(2) | Tipo da Transação | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto, neste caso, pode ser considerado também como código do serviço. | OPERACIONAL | — |
| DESCPROD | VARCHAR2(45) | Descrição do produto, neste caso, poe ser considerado também como descrição do serviço. | OPERACIONAL | — |
| VLSERVICO | NUMBER(22,2) | Valor do serviço | OPERACIONAL | — |
| PERCVINCULADO | NUMBER(12,4) | Percentual vinculado | OPERACIONAL | — |
| CODBEM | NUMBER(6,0) | Código do Bem | OPERACIONAL | — |
| DESCBEM | VARCHAR2(45) | Descrição do Bem | OPERACIONAL | — |
| SEQUENCIA | NUMBER(10,0) | Sequencia do bem | OPERACIONAL | — |
| VLSERVICOUTILIZADO | NUMBER(22,2) | Valor do serviço que foi útilizado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
