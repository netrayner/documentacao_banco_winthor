# 📊 Tabela: PCERRORLOGCONSINCO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ERROR_CODE | NUMBER(20,0) | Código do erro | OPERACIONAL | — |
| ERROR_MESSAGE | VARCHAR2(4000) | Descrição do erro | OPERACIONAL | — |
| BACKTRACE | CLOB | Rastreia o erro até a linha em que ele foi levantado | OPERACIONAL | — |
| CALLSTACK | CLOB | Pilha de erros | OPERACIONAL | — |
| CREATED_ON | DATE | Data da criação | OPERACIONAL | — |
| CREATED_BY | VARCHAR2(50) | Origem do erro | OPERACIONAL | — |
| ID_PROCESSO | NUMBER(4,0) | Identificar do processo que gerou erro | OPERACIONAL | — |
| TIPO_ERRO | VARCHAR2(1) | Tipo do erro. A- Alerta ou E - Erro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
