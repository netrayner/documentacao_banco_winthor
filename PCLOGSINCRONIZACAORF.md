# 📊 Tabela: PCLOGSINCRONIZACAORF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador do processo em execução | OPERACIONAL | — |
| ORIGEM | VARCHAR2(10) | Origem da criação do registro. (APP ou SERVER) | OPERACIONAL | — |
| DATA_INSERCAO | DATE | Data da criação do registro no banco | OPERACIONAL | — |
| DATA_SINCRONIZACAO | DATE | Data da gravação da sincorinazação com o Winthor | OPERACIONAL | — |
| TABELA | VARCHAR2(40) | Tabela manipulada pelo processo | OPERACIONAL | — |
| SINCRONIZACAO_AUTOMATICA | VARCHAR2(1) | Sincronização automática (S ou N) | OPERACIONAL | — |
| USUARIO_APP | VARCHAR2(30) | Usuário do aplicativo | OPERACIONAL | — |
| VERSAO_APP | VARCHAR2(15) | Versão do aplicativo | OPERACIONAL | — |
| VERSAO_SERVICO | VARCHAR2(50) | Versão do serviço | OPERACIONAL | — |
| STATUS | VARCHAR2(10) | Status da sincronização(CONCLUIDO, FALHA, PARCIAL) | OPERACIONAL | — |
| OBSERVACAO | CLOB | Campo usado para salvar causas de exceção e/ou informações importantes para histórico | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
