# 📊 Tabela: PCANOTACOESFUNCIONARIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODANOTACAO | NUMBER(10,0) | Código da Anotação | CHAVE PRIMÁRIA (PK) | — |
| MATRICULAINCLUSAO | NUMBER(8,0) | Matricula do usuário que incluiu a anotação. | OPERACIONAL | — |
| ANOTACAO | VARCHAR2(500) | Texto da anotação | OPERACIONAL | — |
| MATRICULAANOTACAO | NUMBER(8,0) | Matricula anotação | OPERACIONAL | — |
| DATAANOTACAO | DATE | Data anotação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
