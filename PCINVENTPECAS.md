# 📊 Tabela: PCINVENTPECAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMINVENT | NUMBER(8,0) | Numero de inventario | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data do inventario | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial ldo inventario | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Codigo do produto | CHAVE PRIMÁRIA (PK) | — |
| IDPECA | NUMBER(9,0) | Identificação da peça | CHAVE PRIMÁRIA (PK) | — |
| PESO | NUMBER(14,8) | Peso do produto pesado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
