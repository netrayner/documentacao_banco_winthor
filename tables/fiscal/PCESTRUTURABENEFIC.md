# 📊 Tabela: PCESTRUTURABENEFIC

> **Descrição (Oracle):** Cadastro de Estoque de Comodato por Cliente.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPRODBENEF | NUMBER(6,0) | Código do Produto beneficiado | CHAVE PRIMÁRIA (PK) | — |
| CODPRODINSUMO | NUMBER(6,0) | Código do Insumo | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(14,8) | Quantidade | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do Cadastro | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Código usuário cadastro | OPERACIONAL | — |
| DTULTALTER | DATE | Data última alteração | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código usuário última alteração | OPERACIONAL | — |
| CODESTRUTURA | NUMBER(6,0) | Campo para armazenar código da  estrutura. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Campo para armazenar a descrição da  estrutura. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
