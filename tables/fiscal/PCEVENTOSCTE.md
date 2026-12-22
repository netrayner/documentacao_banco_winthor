# 📊 Tabela: PCEVENTOSCTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Sequencial chave dos eventos do CTe | CHAVE PRIMÁRIA (PK) | — |
| CHAVECTE | VARCHAR2(44) | Chave do CTe | OPERACIONAL | — |
| DTEVENTOCTE | DATE | Momento do evento CTe | OPERACIONAL | — |
| PROTOCOLOEVENTO | VARCHAR2(20) | Número do protocolo do evento | OPERACIONAL | — |
| DESCRICAOEVENTOCTE | VARCHAR2(256) | Descrição do evento do CTe | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número de transação do CTe | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
