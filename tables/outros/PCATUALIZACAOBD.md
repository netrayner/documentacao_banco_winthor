# 📊 Tabela: PCATUALIZACAOBD

> **Descrição (Oracle):** Informações sobre as rotinas que precisam ser atualizadas manualmente

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ROTINA | VARCHAR2(40) | Rotina que altera o BD | CHAVE PRIMÁRIA (PK) | — |
| OPCAO | NUMBER(6,0) | Opção da rotina | CHAVE PRIMÁRIA (PK) | — |
| VERSAO | VARCHAR2(15) | Versão atual da rotina | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(150) | Descrição que será mostrada ao usuário | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
