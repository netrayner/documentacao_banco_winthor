# 📊 Tabela: PCGMMETA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código da meta | CHAVE PRIMÁRIA (PK) | — |
| CODPARAMMETA | NUMBER(10,0) | Código da parametrização da meta | CHAVE ESTRANGEIRA (FK) | [PCGMPARAMMETA](PCGMPARAMMETA.md) |
| CODENTIDADEMETA | VARCHAR2(10) | Código da entidade colaborador | OPERACIONAL | — |
| SITUACAO | VARCHAR2(2) | Situação da meta ('L' Liberada, 'I' Iniciada, 'PE' Pendente, 'PS' Pendente Superior, 'A' Aprovada, 'R' Reanálise | OPERACIONAL | — |
| DATAEDICAO | DATE | Data da edição da meta | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
