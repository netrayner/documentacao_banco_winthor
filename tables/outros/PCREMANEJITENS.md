# 📊 Tabela: PCREMANEJITENS

> **Descrição (Oracle):** Tabela de Remessa de Remanejamento - Itens (PCREMANEJITENS)

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODREMANEJI | NUMBER(10,0) | Código que identifica a combinação: nº pedido, cod. Filial origem, cod. Filial destino e nº remessa remanejamento. | CHAVE PRIMÁRIA (PK) | [PCREMANEJD](PCREMANEJD.md) |
| CODPROD | NUMBER(6,0) | Código do produto. | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(14,4) | Quantidade remanejada. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
