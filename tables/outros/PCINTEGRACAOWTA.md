# 📊 Tabela: PCINTEGRACAOWTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER | Identificador da integração | CHAVE PRIMÁRIA (PK) | — |
| ULTIMAEXECUCAO | DATE | Data da última execução da integração | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(255) | Descrição da integração | OPERACIONAL | — |
| SERVICO | VARCHAR2(80) | Identificador do serviço da integração | OPERACIONAL | — |
| VERSAO | VARCHAR2(20) | Versão da integração | OPERACIONAL | — |
| CODIGOFILA | VARCHAR2(80) | Identificador da fila do serviço | OPERACIONAL | — |
| CODIGORETORNOFILA | VARCHAR2(80) | Identificador da fila de retorno do serviço | OPERACIONAL | — |
| STATUS | NUMBER(1,0) | Indicador do status da integração | OPERACIONAL | — |
| NOME | VARCHAR2(255) | Nome da integração | OPERACIONAL | — |
| JOBID | VARCHAR2(255) | Identificador do agendamento no Quartz | OPERACIONAL | — |
| TIMEZONEID | NUMBER(10,0) | Identificador único do Timezone para o agendamento | OPERACIONAL | — |
| CODIGOFILIAL | VARCHAR2(80) | Código filial vinculada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
