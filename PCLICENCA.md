# 📊 Tabela: PCLICENCA

> **Descrição (Oracle):** Informações sobre a licença atual do cliente

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| LICENCAID | VARCHAR2(100) | Identificação do registro de licença | CHAVE PRIMÁRIA (PK) | — |
| VERSAO | NUMBER(22,0) | Versão do contrato | OPERACIONAL | — |
| EMAILRESPONSAVEL | VARCHAR2(60) | E-mail do responsável pela chave no cliente | OPERACIONAL | — |
| STATUS | NUMBER(5,0) | Status atual do cliente junto a PC | OPERACIONAL | — |
| MODELOVERSAO | NUMBER(1,0) | Modelo de Versionamento de Rotinas | OPERACIONAL | — |
| VERSAOWINTHOR | NUMBER(4,0) | Versão Atual do WinThor | OPERACIONAL | — |
| VERSAOPATCH | NUMBER(4,0) | Versão do Patch de Correção | OPERACIONAL | — |
| MODELO | NUMBER(1,0) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
