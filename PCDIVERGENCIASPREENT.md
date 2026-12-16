# 📊 Tabela: PCDIVERGENCIASPREENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENT | NUMBER(10,0) | Transação de entrada | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(10,0) | Sequencia do item | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(10,0) | Codigo do produto | CHAVE PRIMÁRIA (PK) | — |
| NUMLOTE | VARCHAR2(15) | Numero do Lote | OPERACIONAL | — |
| NUMPED | NUMBER(9,0) | Numero de pedido | OPERACIONAL | — |
| PRECOBRUTOPEDIDO | NUMBER(18,6) | Preço de compra pedido | OPERACIONAL | — |
| PERCDESCPEDIDO | NUMBER(18,6) | Desconto pedido | OPERACIONAL | — |
| PRECOLIQUIDOPEDIDO | NUMBER(18,6) | Preço liquido pedido | OPERACIONAL | — |
| PRECOMERCADORIAPEDIDO | NUMBER(18,6) | Preço mercadoria pedido | OPERACIONAL | — |
| QTDEPEDIDO | NUMBER(20,6) | Quantidade pedido | OPERACIONAL | — |
| PRECOBRUTONOTA | NUMBER(18,6) | Preço de compra nota | OPERACIONAL | — |
| PERCDESCNOTA | NUMBER(18,6) | Desconto nota | OPERACIONAL | — |
| PRECOLIQUIDONOTA | NUMBER(18,6) | Preço liquido nota | OPERACIONAL | — |
| PRECOMERCADORIANOTA | NUMBER(18,6) | Preço mercadoria nota | OPERACIONAL | — |
| QTDENOTA | NUMBER(20,6) | Quantidade nota | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
