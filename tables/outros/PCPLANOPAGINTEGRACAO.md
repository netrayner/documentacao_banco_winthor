# 📊 Tabela: PCPLANOPAGINTEGRACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| CODIGOECOMMERCE | NUMBER(10,0) | Código do ecommerce | OPERACIONAL | — |
| CODIGOWINTHOR | NUMBER(10,0) | Código no winthor | CHAVE ESTRANGEIRA (FK) | [PCPLPAG](../core/PCPLPAG.md) |
| FILIALID | NUMBER(10,0) | Código da filial ecommerce | CHAVE ESTRANGEIRA (FK) | [PCFILIALECOMMERCE](../vendas/PCFILIALECOMMERCE.md) |

---
*Documentação gerada automaticamente.*
