# 📊 Tabela: PCFWLOGDEBUG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SERVICO | VARCHAR2(100) | Nome do serviço | OPERACIONAL | — |
| VERSAO | VARCHAR2(10) | Versão do serviço | OPERACIONAL | — |
| DATA | DATE | Data de geração do log | OPERACIONAL | — |
| TIPO | VARCHAR2(10) | Tipo de mensagem (DEBUG/ERRO) | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(4000) | Descrição do log | OPERACIONAL | — |
| TRANSACAO | NUMBER(10,0) | Transação da NF uso do serviço | OPERACIONAL | — |
| ROTINACAD | VARCHAR2(48) | Código da rotina uso do serviço | OPERACIONAL | — |
| SQL | CLOB | CONSULTA TRIBUTAÇÃO DA REFORMA | OPERACIONAL | — |
| SEQUENCIA | NUMBER(10,0) | SEQUENCIA DAS LINHAS DE REGISTRO DO LOG POR TRANSACAO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
