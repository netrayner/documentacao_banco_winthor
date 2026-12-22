# 📊 Tabela: PCMALHAAGENDAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMALHAAGENDAMENTO | NUMBER(8,0) | Código de identificação do agendamento | CHAVE PRIMÁRIA (PK) | — |
| CODMALHA | NUMBER(8,0) | Código de identificação da malha | CHAVE ESTRANGEIRA (FK) | [PCMALHA](PCMALHA.md) |
| DATAINICIO | DATE | Data de início da execução da malha | OPERACIONAL | — |
| DATAFINAL | DATE | Data de expiração da malha | OPERACIONAL | — |
| CRON | VARCHAR2(20) | Expressão responsável por organizar quando será a execução da malha - baseada no Cron Expressions Oracle | OPERACIONAL | — |
| SITUACAOEXECUCAO | VARCHAR2(1) | Situação da última execução do agendamento | OPERACIONAL | — |
| EXECUCAOMANUAL | VARCHAR2(1) | Identificador da execução manual do cliente | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
