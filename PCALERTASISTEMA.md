# 📊 Tabela: PCALERTASISTEMA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador do alerta | CHAVE PRIMÁRIA (PK) | — |
| MENSAGEM | VARCHAR2(250) | Mensagem do alerta | OPERACIONAL | — |
| SCRIPT | CLOB | Script do alerta | OPERACIONAL | — |
| TIPO | VARCHAR2(250) | Tipo do alerta | OPERACIONAL | — |
| TIPOSCRIPT | VARCHAR2(250) | Tipo do Script | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
