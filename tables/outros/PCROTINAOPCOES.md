# 📊 Tabela: PCROTINAOPCOES

> **Descrição (Oracle):** Tabela responsável por armazenar as opções específicas de uma rotina

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | NUMBER(10,0) | Códido da rotina | CHAVE PRIMÁRIA (PK) | — |
| CODOPCAO | NUMBER(10,0) | Código da opção | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(160) | Nome da opção | OPERACIONAL | — |
| CODCONTROLE | NUMBER(10,0) | Código de controle de permissão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
