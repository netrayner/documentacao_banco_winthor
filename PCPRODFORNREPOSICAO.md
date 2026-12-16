# 📊 Tabela: PCPRODFORNREPOSICAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor | CHAVE PRIMÁRIA (PK) | — |
| PRIORIDADE | NUMBER(3,0) | Prioridade de Reposição | OPERACIONAL | — |
| INTEGRADORA | NUMBER(6,0) | Código da Integradora | OPERACIONAL | — |
| INTEGRADORAESPELHONF | NUMBER(6,0) | Cód. Integradora para Espelho NF | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
