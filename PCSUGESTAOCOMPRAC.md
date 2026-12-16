# 📊 Tabela: PCSUGESTAOCOMPRAC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSUGESTAO | NUMBER(10,0) | Núm. Sugestão. | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Cód. Fornecedor. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Cód. Filial. | OPERACIONAL | — |
| CODUSUARIOSUGESTAO | NUMBER(8,0) | Cód. Usuário Sugestão. | OPERACIONAL | — |
| DATASUGESTAO | DATE | Data Sugestão. | OPERACIONAL | — |
| CODEDITAL | NUMBER(9,0) | Código do edital | OPERACIONAL | — |
| TIPODESCARGA | VARCHAR2(1) | Tipo do pedido de compra ( 1 - Normal / 5 - Bonificado ) | OPERACIONAL | — |
| IMPORTACAO | VARCHAR2(1) | Identificar que o pedido de compra já foi importado | OPERACIONAL | — |
| TIPOEMBALAGEMPEDIDO | VARCHAR2(1) | Tipo embalagem do pedido | OPERACIONAL | — |
| DTPREVENT | DATE | Data de previsão de entrega | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
