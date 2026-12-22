# 📊 Tabela: PCMONITORDFESPRESOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Transação do documento | CHAVE PRIMÁRIA (PK) | — |
| TIPOMOV | VARCHAR2(2) | Tipo do movimento (entrada ou saída) | CHAVE PRIMÁRIA (PK) | — |
| TIPODOC | VARCHAR2(2) | Tipo do documento (NF, CT, MD) | CHAVE PRIMÁRIA (PK) | — |
| DATAULTIMAALTERACAO | DATE | Data/ hora da última interação no documento | OPERACIONAL | — |
| ULTIMA_SITUACAO | NUMBER(10,0) | Última situação do documento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
