# 📊 Tabela: PCMONITORBANCOLOCK

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMONITOR | NUMBER(10,0) | Identificador do monitaramento | OPERACIONAL | — |
| LOCK_NUMBER | NUMBER(10,0) | Número da sessão bloqueada | OPERACIONAL | — |
| SID | VARCHAR2(100) | Código de identificação da sessão | OPERACIONAL | — |
| SID_BLOCKING | VARCHAR2(100) | Código de identificação da sessão bloqueada | OPERACIONAL | — |
| LOCK_TIME | DATE | Data e hora do LOCK da sessão | OPERACIONAL | — |
| RELEASE_TIME | DATE | Data e hora da liberação da LOCK da sessão | OPERACIONAL | — |
| CODSESSAO | NUMBER(10,0) | Identificador da sessão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
