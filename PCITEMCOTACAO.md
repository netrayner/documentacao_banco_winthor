# 📊 Tabela: PCITEMCOTACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Indica o código filial. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto. | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Indica o código do fornecedor. | CHAVE PRIMÁRIA (PK) | — |
| NUMCOTACAO | NUMBER(8,0) | Indica o número da cotação. | CHAVE PRIMÁRIA (PK) | [PCCOTACAO](PCCOTACAO.md) |
| PCOMPRA | NUMBER(18,6) | Indica o preço de compra. | OPERACIONAL | — |
| GANHADOR | VARCHAR2(1) | Indica o fornecedor ganhador. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Indica o pedido de compra gerado. | OPERACIONAL | — |
| VALORULTENTPREVISTO | NUMBER(18,6) | GRAVAR O VALOR DA ULTIMA ENTRADA PREVISTA | OPERACIONAL | — |
| CUSTOULTENTPREVISTO | NUMBER(18,6) | GRAVAR O CUSTO DA ULTIMA ENTRADA PREVISTA | OPERACIONAL | — |
| DESPESAADICIONAL | NUMBER(18,6) | Despesas que devem ser somadas ao preço ofertado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
