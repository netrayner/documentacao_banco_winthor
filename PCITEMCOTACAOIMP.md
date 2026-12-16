# 📊 Tabela: PCITEMCOTACAOIMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | OPERACIONAL | — |
| NUMCOTACAO | NUMBER(8,0) | Número da cotação | CHAVE PRIMÁRIA (PK) | [PCCOTACAOIMP](PCCOTACAOIMP.md) |
| PCOMPRA | NUMBER(18,6) | Preço de compra | OPERACIONAL | — |
| GANHADOR | CHAR(1) | Flag verificando se o fornecedor é o vencedor da cotação | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |
| VALORULTENTPREVISTO | NUMBER(18,6) | Valor última entrada prevista | OPERACIONAL | — |
| CUSTOULTENTPREVISTO | NUMBER(18,6) | Custo última entrada prevista | OPERACIONAL | — |
| CODPRODCOTACAOIMP | NUMBER(8,0) | Código de ligação com a tabela PCPRODCOTACAOIMP | CHAVE PRIMÁRIA (PK) | — |
| STATUS | CHAR(1) | Status do item cotado por fonecedor | OPERACIONAL | — |
| CODFORNECCOTIMP | NUMBER(8,0) | Código do fornecedor cotação | CHAVE PRIMÁRIA (PK) | — |
| DESPESAADICIONAL | NUMBER(18,6) | Despesas que devem ser somadas ao preço ofertado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
