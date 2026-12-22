# 📊 Tabela: PCTOKENINFO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TOKEN | VARCHAR2(600) | Token de Autenticação | OPERACIONAL | — |
| ESTADO | VARCHAR2(40) | Estado do Token | OPERACIONAL | — |
| DATACRIACAO | TIMESTAMP(6) | Data de Criação do Token | OPERACIONAL | — |
| DATAEXPIRACAO | TIMESTAMP(6) | Data de Expiração do Token | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matrícula do Usuário | OPERACIONAL | — |
| ID | NUMBER(11,0) | ID do Token | CHAVE PRIMÁRIA (PK) | — |
| ORIGEM | VARCHAR2(20) | Campo que define em qual servidor o token de acesso foi gerado. Valores possíveis (WinthorWebServer, WTA, WinthorNG) | OPERACIONAL | — |
| REFRESHTOKEN | VARCHAR2(100) | Armazena o hash do token de atualização (Refresh Token) emitido durante o processo de autenticação web | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
