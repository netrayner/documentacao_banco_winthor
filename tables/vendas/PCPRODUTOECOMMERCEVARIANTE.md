# 📊 Tabela: PCPRODUTOECOMMERCEVARIANTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(10,0) | Código do produto | CHAVE ESTRANGEIRA (FK) | [PCPRODUT](../core/PCPRODUT.md) |
| PRODUTOID | NUMBER(10,0) | Identificador do produto | CHAVE ESTRANGEIRA (FK) | [PCPRODUTOECOMMERCE](PCPRODUTOECOMMERCE.md) |
| DEFINICAOVALORECOMMERCE1 | NUMBER(10,0) | Identificador do valor de definição | OPERACIONAL | — |
| DEFINICAOVALORECOMMERCE2 | NUMBER(10,0) | Identificador do valor de definição | OPERACIONAL | — |
| VISIVEL | NUMBER(1,0) | Vísível(1 ou 0) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
