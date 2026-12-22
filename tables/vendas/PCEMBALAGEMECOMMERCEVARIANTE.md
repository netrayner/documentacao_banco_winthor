# 📊 Tabela: PCEMBALAGEMECOMMERCEVARIANTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| CODAUXILIAR | NUMBER(20,0) | Codigo de barras | OPERACIONAL | — |
| EMBALAGEMID | NUMBER(10,0) | Identificador da embalagem | CHAVE ESTRANGEIRA (FK) | [PCEMBALAGEMECOMMERCE](PCEMBALAGEMECOMMERCE.md) |
| DEFINICAOVALORECOMMERCE1 | NUMBER(10,0) | Identifcador do valor da definição | OPERACIONAL | — |
| DEFINICAOVALORECOMMERCE2 | NUMBER(10,0) | Identificador do valor da definição | OPERACIONAL | — |
| PERCENTUALESTOQUE | NUMBER(5,2) | Percentual do estoque | OPERACIONAL | — |
| VISIVEL | NUMBER(1,0) | Visivel(1 ou 0) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
