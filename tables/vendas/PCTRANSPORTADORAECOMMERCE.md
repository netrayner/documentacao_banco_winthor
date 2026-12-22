# 📊 Tabela: PCTRANSPORTADORAECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| CODIGOECOMMERCE | NUMBER(10,0) | CÃ³digo do ecommerce | OPERACIONAL | — |
| CODIGOFORNECEDOR | NUMBER(10,0) | CÃ³digo do fornecedor | CHAVE ESTRANGEIRA (FK) | [PCFORNEC](../core/PCFORNEC.md) |
| FILIALID | NUMBER(10,0) | Identificador da filial | CHAVE ESTRANGEIRA (FK) | [PCFILIALECOMMERCE](PCFILIALECOMMERCE.md) |

---
*Documentação gerada automaticamente.*
