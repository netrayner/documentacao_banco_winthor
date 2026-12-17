# 📊 Tabela: PCVALIDADEPRODOFERTA

> **Descrição (Oracle):** Armazena validades de produtos de consumo humano e/ou animal que estão em oferta.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| CODAUXILIAR | NUMBER(16,0) | Código da embalagem | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| NUMVALIDADE | NUMBER(2,0) | Índice da validade da embalagem | CHAVE PRIMÁRIA (PK) | — |
| DTVALIDADE | DATE | Data de validade do produto por embalagem | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
