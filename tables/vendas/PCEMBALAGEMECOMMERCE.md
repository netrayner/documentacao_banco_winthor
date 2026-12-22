# 📊 Tabela: PCEMBALAGEMECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(255) | Nome da embalagem | OPERACIONAL | — |
| DESCRICAOCURTA | VARCHAR2(255) | Descrição da embalagem | OPERACIONAL | — |
| ORDEM | NUMBER(3,0) | Ordem da embalagem | OPERACIONAL | — |
| POSSUIGRADE | NUMBER(1,0) | Informa se possui grade | OPERACIONAL | — |
| CATEGORIAID | NUMBER(10,0) | Categoria da embalagem | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Produdo associado a embalagem | OPERACIONAL | — |
| ATIVO | NUMBER(1,0) | Indica se a embalagem está ativa | OPERACIONAL | — |
| BONUS | NUMBER(10,0) | Bonus da embalagem | OPERACIONAL | — |
| DEFINICAO1ID | NUMBER(10,0) | Primeira definição da embalagem | OPERACIONAL | — |
| DEFINICAO2ID | NUMBER(10,0) | Segunda definição da embalagem | OPERACIONAL | — |
| DATAULTIMAATUALIZACAO | DATE | Data de alteração | OPERACIONAL | — |
| URL | VARCHAR2(255) | URL da embalagem | OPERACIONAL | — |
| PERCACRESCIMOPRECO | NUMBER(18,6) | Percentual de acrescimo no preço | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
