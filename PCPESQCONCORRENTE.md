# 📊 Tabela: PCPESQCONCORRENTE

> **Descrição (Oracle):** Tabela grava pesq. de produtos do concorrente no varejo.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPESQ | NUMBER(6,0) | Código da pesquisa. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial. | CHAVE PRIMÁRIA (PK) | — |
| DTCRIACAO | DATE | Data de criação da pesquisa. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produtos pesquisado. | CHAVE PRIMÁRIA (PK) | — |
| CODCONC | VARCHAR2(4) | Código do concorrente. | CHAVE PRIMÁRIA (PK) | — |
| DTREALIZACAO | DATE | Data de realização da pesquisa. | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Preço de venda. | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código de barras do produto. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
