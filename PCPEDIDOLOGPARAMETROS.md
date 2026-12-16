# 📊 Tabela: PCPEDIDOLOGPARAMETROS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDORIGEM | NUMBER(20,0) | Identificador da tabela. | CHAVE PRIMÁRIA (PK) | [PCPEDIDOPARAMETROS](PCPEDIDOPARAMETROS.md) |
| NOMEPARAMETRO | VARCHAR2(200) | Nome do parâmetro. | CHAVE PRIMÁRIA (PK) | — |
| VALOR | VARCHAR2(50) | Valor do parâmetro. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
