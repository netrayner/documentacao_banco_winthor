# 📊 Tabela: PCDANONEONDAMOV

> **Descrição (Oracle):** Tabela irá conter as itens das ondas definidas pela Danone

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODONDA | VARCHAR2(20) | Código da Onda | CHAVE PRIMÁRIA (PK) | — |
| CODEQUIPAMENTO | VARCHAR2(30) | Código do equipamento | CHAVE PRIMÁRIA (PK) | — |
| CODFAB | VARCHAR2(20) | Código de fábrica do produto | CHAVE PRIMÁRIA (PK) | — |
| LIVRO | VARCHAR2(100) | Livro definido pela Danone | OPERACIONAL | — |
| QT | NUMBER(4,0) | Quantidade | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
