# 📊 Tabela: PCARMAZEMECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | idenficador incremental | CHAVE PRIMÁRIA (PK) | — |
| COD_FILIAL | VARCHAR2(2) | codigo da filial no WinThor | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| ID_ARMAZEM_ECOMMERCE | NUMBER(4,0) | id do armazém no ecommerce | OPERACIONAL | — |
| ID_BRANCH_ECOMMERCE | NUMBER(4,0) | id da filial do armazém no ecommerce | OPERACIONAL | — |
| NOME | VARCHAR2(64) | nome do armazém | OPERACIONAL | — |
| ENDERECO | VARCHAR2(64) | endereço do armazém | OPERACIONAL | — |
| NUMERO | VARCHAR2(5) | número do armazém | OPERACIONAL | — |
| COMPLEMENTO | VARCHAR2(64) | complemento do armazém | OPERACIONAL | — |
| CIDADE | VARCHAR2(32) | cidade do armazem | OPERACIONAL | — |
| UF | VARCHAR2(2) | uf do armazem | OPERACIONAL | — |
| CEP | VARCHAR2(8) | cep do armazem | OPERACIONAL | — |
| INTEGRADO_ECOMMERCE | NUMBER(1,0) | Indica se esta integrado no ecommerce | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
