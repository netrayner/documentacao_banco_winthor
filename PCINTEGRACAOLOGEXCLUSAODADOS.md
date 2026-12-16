# 📊 Tabela: PCINTEGRACAOLOGEXCLUSAODADOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CRONTAB | VARCHAR2(20) | Armezena cron da tabela | OPERACIONAL | — |
| LOG_DADOSEXCLUIDOS | CLOB | Armazena o log dos dados excluídos | OPERACIONAL | — |
| DATA_EXECUCAO | DATE | Armazena a data de execução | OPERACIONAL | — |
| DIAS | NUMBER(10,0) | Armezana os dias para exclusão | OPERACIONAL | — |
| TIPO_DADO | VARCHAR2(20) | Armazena o tipo de dados | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
