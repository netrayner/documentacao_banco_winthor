# 📊 Tabela: PCSUGESTAOCOMPRAI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSUGESTAO | NUMBER(10,0) | O número da sugestão gerada. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(9,0) | Código do produto para qual foi gerada a sugestão. | CHAVE PRIMÁRIA (PK) | — |
| QTSUGERIDA | NUMBER(18,6) | Quantidade gerada pela sugestão. | OPERACIONAL | — |
| QTPEDIDO | NUMBER(18,6) | Quantidade gerada no pedido. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido de compra gerado no processamento. | OPERACIONAL | — |
| OBS | VARCHAR2(200) | Observação será o campo onde será gravado o motivo de não geração do pedido de compra para o item sugerido. | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | "Status da sugestão G - Gerado S - Sugerido  C - Cancelado P - Pendente ". | OPERACIONAL | — |
| CODUSUARIOPROCESSAMENTO | NUMBER(8,0) | Código o usuário responsável pelo processamento do pedido de compra. | OPERACIONAL | — |
| DATAPROCESSAMENTO | DATE | Data do processamento e geração do pedido de compra. | OPERACIONAL | — |
| CODUSUARIOCANCELAMENTO | NUMBER(8,0) | Código do usuário responsável pelo cancelamento do pedido. | OPERACIONAL | — |
| PCOMPRALIQSUGERIDO | NUMBER(18,6) | Preço Compra Liq. Sug. | CHAVE PRIMÁRIA (PK) | — |
| LOTELICIT | VARCHAR2(10) | Lote da licitação | OPERACIONAL | — |
| NUMEROITEMLICIT | NUMBER(9,0) | Número item licitação | OPERACIONAL | — |
| PERCICMSDIFERIDO | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCREDICMS | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERICM | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCICMRED | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PESOLIQDI | NUMBER(12,6) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
