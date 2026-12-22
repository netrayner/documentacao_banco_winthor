# 📊 Tabela: PCAPLICATIVO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data de inclusão do agente | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(100) | Descrição do agente | OPERACIONAL | — |
| VERSAO | NUMBER(4,0) | Versão do agente | OPERACIONAL | — |
| APLICATIVO | BLOB | Agente em forma de arquivo binário | OPERACIONAL | — |
| CODHASH | VARCHAR2(32) | Hash calculado | OPERACIONAL | — |
| HASHCODIGO | VARCHAR2(50) | Campo HashCodigo | OPERACIONAL | — |
| EXECUTARVIADLL | VARCHAR2(1) | Se o aplicativo será executado pela DLL | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
