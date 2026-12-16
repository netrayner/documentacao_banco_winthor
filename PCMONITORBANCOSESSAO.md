# 📊 Tabela: PCMONITORBANCOSESSAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSESSAO | NUMBER(10,0) | Identificador único | CHAVE PRIMÁRIA (PK) | — |
| CODMONITOR | NUMBER(10,0) | Identificador do monitaramento | CHAVE ESTRANGEIRA (FK) | [PCMONITORBANCO](PCMONITORBANCO.md) |
| SID | VARCHAR2(100) | Código de identificação da sessão | OPERACIONAL | — |
| MACHINE | VARCHAR2(100) | Intervalo de monitoramento da sessão | OPERACIONAL | — |
| MODULE | VARCHAR2(100) | Dados comlementares do programa | OPERACIONAL | — |
| OSUSER | VARCHAR2(100) | Usuário do sistesma operacional | OPERACIONAL | — |
| PROGRAM | VARCHAR2(100) | Nome do programa da sessão | OPERACIONAL | — |
| ACTION | VARCHAR2(100) | Descrição da ação da sessão | OPERACIONAL | — |
| CLIENT_INFO | VARCHAR2(100) | Informações complementares da sessão | OPERACIONAL | — |
| LOGON_TIME | DATE | Data e hora de logon da sessão | OPERACIONAL | — |
| BLOCKING_SESSION | VARCHAR2(100) | Identificador da sessão com lock | OPERACIONAL | — |
| MISSINGTIME | DATE | Data final da sessão | OPERACIONAL | — |
| LOCK_NUMBER | NUMBER(10,0) | Quantidade de sessões bloqueada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
