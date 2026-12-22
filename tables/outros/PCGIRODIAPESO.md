# 📊 Tabela: PCGIRODIAPESO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPERIODO | NUMBER(6,0) | Código do período | CHAVE PRIMÁRIA (PK) | — |
| ITEM | NUMBER(6,0) | Número do item | CHAVE PRIMÁRIA (PK) | — |
| PESO | NUMBER(18,6) | Valor do peso | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOCAD | NUMBER(8,0) | Código do usuário que cadastrou | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
