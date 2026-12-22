# 📊 Tabela: PCLOGEDIFINANCEIRO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLOG | NUMBER(20,0) | CHAVE PRIMARIA | CHAVE PRIMÁRIA (PK) | — |
| DTLOG | DATE | DATA DE CRIAÇÃO DO LOG | OPERACIONAL | — |
| ORIGEM | VARCHAR2(30) | ORIGEM DO LOG (NOME DA TABELA) | OPERACIONAL | — |
| CHAVE | VARCHAR2(200) | CHAVE DA ORIGEM (ID DA TABELA QUE ESTÁ GRAVANDO O LOG) | OPERACIONAL | — |
| TIPOCHAMADA | VARCHAR2(3) | TIPO DE CHAMADA (REQ - REQUISIÇÃO, RES - RESPONSE) | OPERACIONAL | — |
| JSON | CLOB | JSON DA REQUISIÇÃO OU RESPONSE | OPERACIONAL | — |
| OBS | VARCHAR2(200) | Observação | OPERACIONAL | — |
| ROTINA | VARCHAR2(40) | Rotina e versão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
