# 📊 Tabela: PCINTEGRACAONOTIFICACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Chave primária da tabela | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(255) | Armazena o nome | OPERACIONAL | — |
| TIPONOTIFICACAO | VARCHAR2(50) | Armazena o tipo da notificação | OPERACIONAL | — |
| SMTPHOST | VARCHAR2(255) | Armazena o host referente ao email | OPERACIONAL | — |
| SMTPPORT | NUMBER(8,0) | Armazena o SMTPPORT  do email | OPERACIONAL | — |
| USERNAME | VARCHAR2(255) | Armazena o USERNAME do email | OPERACIONAL | — |
| PASSWORD | VARCHAR2(255) | Armazena o PASSWORD  do email | OPERACIONAL | — |
| SSLENABLED | VARCHAR2(1) | Armazena o SSLENABLED  do email | OPERACIONAL | — |
| STARTTLSENABLED | VARCHAR2(1) | Armazena o STARTTLSENABLED  do email | OPERACIONAL | — |
| DEFAULTSENDER | VARCHAR2(255) | Armazena o DEFAULTSENDER  do email | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
