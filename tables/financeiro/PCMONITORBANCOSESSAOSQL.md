# 📊 Tabela: PCMONITORBANCOSESSAOSQL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSESSAO | NUMBER(10,0) | Identificador do monitaramento | CHAVE ESTRANGEIRA (FK) | [PCMONITORBANCOSESSAO](PCMONITORBANCOSESSAO.md) |
| SQL_ID | VARCHAR2(100) | Código de identificação da sessão | OPERACIONAL | — |
| HASH | VARCHAR2(100) | Hash do SQL | OPERACIONAL | — |
| SQL | CLOB | SQL capturada da sessão | OPERACIONAL | — |
| CAPTURETIME | DATE | Data e hora da gravação do SQL | OPERACIONAL | — |
| LOCK_NUMBER | NUMBER(10,0) | Número da sessão bloqueada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
