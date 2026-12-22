# 📊 Tabela: PCCOBRANCAINTEGRACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| CODIGOCOBWINTHOR | VARCHAR2(45) | Código de cobrança do winthor | CHAVE ESTRANGEIRA (FK) | [PCCOB](../core/PCCOB.md) |
| CODIGOECOMMERCE | NUMBER(10,0) | Código do ecommerce | CHAVE ESTRANGEIRA (FK) | [PCCOBRANCAECOMMERCE](PCCOBRANCAECOMMERCE.md) |
| FILIALID | NUMBER(10,0) | Código da filial no ecommerce | CHAVE ESTRANGEIRA (FK) | [PCFILIALECOMMERCE](../vendas/PCFILIALECOMMERCE.md) |

---
*Documentação gerada automaticamente.*
