# 📊 Tabela: PCCTRLNOTIF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(20,0) | Identificador da notificação | CHAVE PRIMÁRIA (PK) | — |
| DATACRIACAO | DATE | Data de criação da notificação | OPERACIONAL | — |
| CABECALHO | VARCHAR2(100) | Cabeçalho da notificação | OPERACIONAL | — |
| CORPO | VARCHAR2(2048) | Fuso horário da tarefa | OPERACIONAL | — |
| TIPONOTIFICACAO | NUMBER(2,0) | Identificador do tipo de notificação | OPERACIONAL | — |
| NIVELNOTIFICACAO | NUMBER(2,0) | Nível de severidade da notificação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
