# 📊 Tabela: PCPRODUTOECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(10,0) | Código do produto winthor | CHAVE ESTRANGEIRA (FK) | [PCPRODUT](../core/PCPRODUT.md) |
| NOME | VARCHAR2(255) | Nome do produto | OPERACIONAL | — |
| DESCRICAOCURTA | VARCHAR2(255) | Descrição do produto | OPERACIONAL | — |
| ORDEM | NUMBER(3,0) | Ordem | OPERACIONAL | — |
| POSSUIGRADE | NUMBER(1,0) | Possui grade | OPERACIONAL | — |
| DEFINICAO1ID | NUMBER(10,0) | Definição 1 | OPERACIONAL | — |
| DEFINICAO2ID | NUMBER(10,0) | Definição 2 | OPERACIONAL | — |
| CATEGORIAID | NUMBER(10,0) | Identificador da categoria | OPERACIONAL | — |
| ATIVO | NUMBER(1,0) | Ativo(1 ou 0) | OPERACIONAL | — |
| BONUS | NUMBER(10,0) | Bônus | OPERACIONAL | — |
| DATAULTIMAATUALIZACAO | DATE | Data da última atualização | OPERACIONAL | — |
| URL | VARCHAR2(255) | Url do produto | OPERACIONAL | — |
| PERCENTUALESTOQUE | NUMBER(6,2) | Percentual do estoque | OPERACIONAL | — |
| PERCACRESCIMOPRECO | NUMBER(18,6) | Percentual de acrescimo no preço | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
