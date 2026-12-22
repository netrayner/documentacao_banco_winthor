# 📊 Tabela: PCRESPOSTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPESQUISA | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPERGUNTA | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| RESPSN | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| VALOR | NUMBER(16,2) | Sem descrição | OPERACIONAL | — |
| QUALIDADE | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| TEXTO | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| NOTA | NUMBER(4,2) | Sem descrição | OPERACIONAL | — |
| TEMP | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(1000) | Sem descrição | OPERACIONAL | — |
| CODRESPPERGUNTA | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODAGENDA | NUMBER(10,0) | Código da agenda. | OPERACIONAL | — |
| COMENTARIO | VARCHAR2(200) | Indica o comentario da resposta. | OPERACIONAL | — |
| NUMOS | NUMBER(6,0) | Indica o número da ordem de serviço. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
