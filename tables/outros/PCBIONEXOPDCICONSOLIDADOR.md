# 📊 Tabela: PCBIONEXOPDCICONSOLIDADOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID_PDC | NUMBER(10,0) | Identificação do pedido | OPERACIONAL | — |
| SEQUENCIA | NUMBER(10,0) | Sequência do item do pedido | OPERACIONAL | — |
| CODIGO_PRODUTO | VARCHAR2(100) | Código do produto | OPERACIONAL | — |
| ID_ARTIGO_CONSOLIDADOR | NUMBER(10,0) | Identificação do artigo consolidador | OPERACIONAL | — |
| CODIGO_PRODUTO_CONSOLIDADOR | VARCHAR2(30) | Código do produto consolidador | OPERACIONAL | — |
| DESCRICAO_PRODUTO_CONSOLIDADOR | VARCHAR2(1500) | Descrição do produto consolidador | OPERACIONAL | — |
| QUANTIDADE_CONSOLIDADOR | NUMBER(12,6) | Quantidade consolidada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
