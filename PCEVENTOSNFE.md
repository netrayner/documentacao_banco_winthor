# 📊 Tabela: PCEVENTOSNFE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CHAVENFE | VARCHAR2(44) | Chave da NFe | CHAVE PRIMÁRIA (PK) | — |
| CODIGOEVENTO | VARCHAR2(6) | Código identificador do evento | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQEVENTO | VARCHAR2(3) | Número sequencia do evento | CHAVE PRIMÁRIA (PK) | — |
| PROTOCOLOEVENTO | VARCHAR2(17) | Protocolo de autorização do evento | OPERACIONAL | — |
| DATAEVENTO | DATE | Data de autorização do evento | OPERACIONAL | — |
| XMLEVENTO | CLOB | XML de autorização do evento | OPERACIONAL | — |
| CSTAT | NUMBER(10,0) | Status do evento na SEFAZ | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
