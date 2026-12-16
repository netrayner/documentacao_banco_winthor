# 📊 Tabela: PCSPEDECFN500

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | Identificador único do registro (PK) | CHAVE PRIMÁRIA (PK) | — |
| IDLANCAMENTO | NUMBER | ID da tabela PCSPEDECFLANCAMENTO | CHAVE ESTRANGEIRA (FK) | [PCSPEDECFLANCAMENTO](PCSPEDECFLANCAMENTO.md) |
| VALOR | NUMBER(22,4) | Valor do lançamento | OPERACIONAL | — |
| DTCRIACAO | DATE | Data de criação do registro no banco de dados | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
