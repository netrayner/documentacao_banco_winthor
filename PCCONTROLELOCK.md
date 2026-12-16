# 📊 Tabela: PCCONTROLELOCK

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODUSUR | NUMBER(8,0) | Código do usuário | OPERACIONAL | — |
| NOMEUSUR | VARCHAR2(40) | Nome de usuário | OPERACIONAL | — |
| DATAHORA | TIMESTAMP(6) | Data e hora de inserção do registro | OPERACIONAL | — |
| ROTINA | VARCHAR2(40) | Rotina que inseriu o registro na tabela | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do carregamento da 410 | OPERACIONAL | — |
| TABELA | VARCHAR2(255) | Nome da Tabela Usada | OPERACIONAL | — |
| REGISTRO | VARCHAR2(255) | ID da Tabela | OPERACIONAL | — |
| EMUSO | VARCHAR2(1) | Identifica se o registro ainda está em uso ou não | OPERACIONAL | — |
| TERMINAL | VARCHAR2(200) | Terminal do usuário | OPERACIONAL | — |
| OSUSER | VARCHAR2(200) | Usuário da sessão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
