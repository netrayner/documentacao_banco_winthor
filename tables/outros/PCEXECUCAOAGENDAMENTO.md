# 📊 Tabela: PCEXECUCAOAGENDAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| EXECUCAOID | VARCHAR2(80) | Identificador da execução | CHAVE PRIMÁRIA (PK) | — |
| CODJOB | VARCHAR2(120) | Identificador do job | OPERACIONAL | — |
| CODGROUP | VARCHAR2(120) | Identificador do grupo do job | OPERACIONAL | — |
| STATUS | VARCHAR2(20) | Status da execução | OPERACIONAL | — |
| DTINICIO | DATE | Data e hora de início da execução do agendamento | OPERACIONAL | — |
| DTFIM | DATE | Data e hora final da execução do agendamento | OPERACIONAL | — |
| DETALHE | CLOB | Maiores detalhes a respeito da execução do agendamento. | OPERACIONAL | — |
| DTINICIOFUSO | DATE | Hora de Início no Fuso Horário da Tarefa | OPERACIONAL | — |
| DTFIMFUSO | DATE | Hora de Fim no Fuso Horário da Tarefa | OPERACIONAL | — |
| TIMEZONESERVIDOR | VARCHAR2(80) | Fuso Horário do Servidor | OPERACIONAL | — |
| TIMEZONETAREFA | VARCHAR2(80) | Fuso Horário da Tarefa | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
