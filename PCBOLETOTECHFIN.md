# 📊 Tabela: PCBOLETOTECHFIN

> **Descrição (Oracle):** Tabela para armazenar boleto recebido da API do mais negócios em base64

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| INTEGRACAO | VARCHAR2(100) | Nome da API de integracao | OPERACIONAL | — |
| FILIAL | VARCHAR2(2) | Codigo da filial | OPERACIONAL | — |
| IDENTIFICADOR | VARCHAR2(14) | Identificador | OPERACIONAL | — |
| TIPO | VARCHAR2(100) | Tipo do documento da integracao | OPERACIONAL | — |
| DATAINTEGRACAO | DATE | Data da integracao | OPERACIONAL | — |
| ARQUIVO | CLOB | Arquivo em base64 | OPERACIONAL | — |
| GEROUSEGUNDAVIA | VARCHAR2(1) | GEROU SEGUNDA VIA DO BOLETO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
