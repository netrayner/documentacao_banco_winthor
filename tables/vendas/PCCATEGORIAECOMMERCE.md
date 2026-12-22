# 📊 Tabela: PCCATEGORIAECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(225) | Nome da categoria no ecommerce | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(4000) | Descrição da categoria no ecommerce | OPERACIONAL | — |
| URL | VARCHAR2(300) | URL da categoria no ecommerce | OPERACIONAL | — |
| ORDEM | NUMBER(3,0) | Ordem de exibição da catetoria no ecommerce | OPERACIONAL | — |
| VISIVEL | NUMBER(1,0) | Indica se a categoria estará visivil no ecommerce | OPERACIONAL | — |
| CATEGORIAID | NUMBER(10,0) | Identificador da categoiria no winthor | CHAVE ESTRANGEIRA (FK) | [PCCATEGORIAECOMMERCE](PCCATEGORIAECOMMERCE.md) |
| DATAULTIMAATUALIZACAO | DATE | Data da última atualização | OPERACIONAL | — |
| ATIVO | NUMBER(1,0) | Indica se a categoria está ativa no ecommerce | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
