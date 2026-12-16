# 📊 Tabela: PCPRODCOTACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto. | CHAVE PRIMÁRIA (PK) | — |
| NUMCOTACAO | NUMBER(8,0) | Indica o número da cotação. | CHAVE PRIMÁRIA (PK) | [PCCOTACAO](PCCOTACAO.md) |
| QTPEDIDA | NUMBER(14,4) | Indica quantidade pedida. | OPERACIONAL | — |
| QTSUGESTAO | NUMBER(14,4) | Indica quantidade sugestão de compra. | OPERACIONAL | — |
| PEDIDOGERADO | VARCHAR2(1) | Verifica se gerou ou não o pedido de compra para o pedido da cotação. | OPERACIONAL | — |
| TIPOEMBALAGEMPEDIDO | VARCHAR2(1) | Representa a unidade em que o item foi digitado (Venda ou Master) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
