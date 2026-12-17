# 📊 Tabela: PCPEDGERABONIF

> **Descrição (Oracle):** Dados de geração do pedido bonificado apartir do pedido normal.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido de entrada. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto bonificado. | CHAVE PRIMÁRIA (PK) | — |
| QTDE | NUMBER(20,6) | Quantidade bonificada. | OPERACIONAL | — |
| VLPRECO | NUMBER(18,6) | Preço do produto bonificado. | OPERACIONAL | — |
| CODPRODBONIFIC | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
