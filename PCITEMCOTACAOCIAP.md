# 📊 Tabela: PCITEMCOTACAOCIAP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor | CHAVE PRIMÁRIA (PK) | — |
| NUMCOTACAO | NUMBER(8,0) | Número da cotação | CHAVE PRIMÁRIA (PK) | — |
| PCOMPRA | NUMBER(18,6) | Preço de compra | OPERACIONAL | — |
| GANHADOR | VARCHAR2(1) | Ganhador da cotação de compra | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido de compra | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
