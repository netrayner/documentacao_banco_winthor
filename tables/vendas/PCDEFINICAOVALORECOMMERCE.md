# 📊 Tabela: PCDEFINICAOVALORECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(225) | Descrição do valor da definição | OPERACIONAL | — |
| DEFINICAOID | NUMBER(10,0) | Identificador da definição ecommerce | CHAVE ESTRANGEIRA (FK) | [PCDEFINICAOECOMMERCE](PCDEFINICAOECOMMERCE.md) |

---
*Documentação gerada automaticamente.*
