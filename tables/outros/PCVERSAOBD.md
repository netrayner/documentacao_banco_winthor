# 📊 Tabela: PCVERSAOBD

> **Descrição (Oracle):** Informações sobre as versões dos Objetos do Banco de Dados

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ROTINA | VARCHAR2(50) | Rotina que altera o BD | CHAVE PRIMÁRIA (PK) | — |
| OPCAO | NUMBER(6,0) | Opção da rotina | CHAVE PRIMÁRIA (PK) | — |
| VERSAO | VARCHAR2(15) | Versão atual da rotina | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(255) | Descrição que será mostrada ao usuário | OPERACIONAL | — |
| DTATUALIZACAO | DATE | Sem descrição | OPERACIONAL | — |
| DTSINCRONIZACAO | DATE | Data da ultima sincronização do CCW Agente | OPERACIONAL | — |
| DTBUILDROTINA | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
