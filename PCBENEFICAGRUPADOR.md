# 📊 Tabela: PCBENEFICAGRUPADOR

> **Descrição (Oracle):** Tabela de Agrupamento de Itens de Pedidos Faturados

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido de materia prima | CHAVE PRIMÁRIA (PK) | [PCBENEFICMPI](PCBENEFICMPI.md) |
| CODPROD | NUMBER(10,0) | Código do produto materia prima | CHAVE PRIMÁRIA (PK) | [PCBENEFICMPI](PCBENEFICMPI.md) |
| NUMSEQ | NUMBER(5,0) | Sequencial de materia prima | CHAVE PRIMÁRIA (PK) | [PCBENEFICMPI](PCBENEFICMPI.md) |
| CODBENEFAGRUAPADO | NUMBER(10,0) | Código agrupador de itens faturado | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
