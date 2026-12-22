# 📊 Tabela: PCWTASNAPSHOT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(12,0) | Identificador da Atualização | CHAVE PRIMÁRIA (PK) | — |
| DATACRIACAO | TIMESTAMP(6) | Data de Execução do Snapshot | OPERACIONAL | — |
| EXECUTADO | CHAR(1) | Se a restauração foi aplicada ou não | OPERACIONAL | — |
| USUARIOATUALIZACAO | VARCHAR2(50) | Usuário que executou a atualização | OPERACIONAL | — |
| USUARIORESTAURACAO | VARCHAR2(50) | Usuário que executou a restauração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
