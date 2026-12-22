# 📊 Tabela: PCPRODUTOPOREQUIP

> **Descrição (Oracle):** Tabela de cadastro de produtos por equipamentos.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPRODEQUIP | NUMBER(6,0) | Código do Produto Equipamento. | CHAVE PRIMÁRIA (PK) | — |
| CODEQUIPAMENTO | NUMBER(10,0) | Codigo do Equipamento. | CHAVE PRIMÁRIA (PK) | — |
| IDPATRIMONIO | VARCHAR2(75) | Identificação do Patrimonio. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Codigo do Produto. | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(8,0) | Código do Cliente. | CHAVE PRIMÁRIA (PK) | — |
| PERIODICIDADE | NUMBER(4,0) | Periodicidade em dias. | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade. | OPERACIONAL | — |
| DTLANC | DATE | Data do lançamento. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Funcionário do lançamento. | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Situação do produto equipamento. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
