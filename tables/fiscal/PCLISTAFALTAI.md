# 📊 Tabela: PCLISTAFALTAI

> **Descrição (Oracle):** Sugestão de produtos para compras

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMLISTA | NUMBER(6,0) | Numero da lista de compras | CHAVE PRIMÁRIA (PK) | [PCLISTAFALTAC](PCLISTAFALTAC.md) |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |
| NUMSEQ | NUMBER(6,0) | Número da sequencia de lançamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
