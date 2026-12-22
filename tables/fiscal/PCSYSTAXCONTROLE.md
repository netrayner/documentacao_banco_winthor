# 📊 Tabela: PCSYSTAXCONTROLE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONTROLE | NUMBER(7,0) | CÓDIGO SEQUENCIAL DE CONTROLE | CHAVE PRIMÁRIA (PK) | — |
| ID_CENARIO | VARCHAR2(7) | ID DO CENARIO | OPERACIONAL | — |
| COD_PROD | NUMBER(7,0) | CÓDIGO DO PRODUTO | OPERACIONAL | — |
| ORIGEM_PRODUTO | VARCHAR2(3) | ORIGEM DO PRODUTO | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | STATUS DO REGISTRO. I-INICIADO; F-FINALIZADO | OPERACIONAL | — |
| PONTEIRO_ATUALIZACAO | VARCHAR2(50) | Ponteiro de atualização dos produtos tributados Cockpit | OPERACIONAL | — |
| DT_INSERT | DATE | DATA DE INSEÇÃO DO REGISTRO | OPERACIONAL | — |
| DT_UPDATE | DATE | DATA DE ATUALIZAÇÃO DO REGISTRO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
