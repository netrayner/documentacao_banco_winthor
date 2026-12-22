# 📊 Tabela: PCPERGUNTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPESQUISA | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPERGUNTA | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PERGUNTA | VARCHAR2(200) | Sem descrição | OPERACIONAL | — |
| TIPORESPOSTA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ENCADEADA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| MODULO | NUMBER(3,0) | Indica o modulo da pergunta. | OPERACIONAL | — |
| CODSERVICO | NUMBER(6,0) | Indica o código do serviço. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
