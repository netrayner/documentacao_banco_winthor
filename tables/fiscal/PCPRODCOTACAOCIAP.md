# 📊 Tabela: PCPRODCOTACAOCIAP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| NUMCOTACAO | NUMBER(8,0) | Número da cotação | CHAVE PRIMÁRIA (PK) | — |
| QTPEDIDA | NUMBER(14,4) | Qtde pedida de compra | OPERACIONAL | — |
| PEDIDOGERADO | VARCHAR2(1) | Pedido foi gerado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
