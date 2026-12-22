# 📊 Tabela: PCMOVENDPENDLOGFIM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOS | NUMBER(10,0) | Número OS. | CHAVE PRIMÁRIA (PK) | — |
| EXESSAO | VARCHAR2(20) | Tipo do Erro. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(300) | Descrlção do Erro. | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data ocorrida. | OPERACIONAL | — |
| DATAULTIMA | DATE | Ultima da de ocorrência. | OPERACIONAL | — |
| TOTALOCORRENCIA | NUMBER(8,0) | Total de ocorrência. | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | matricula do usuário logado. | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Codigo da rotina que gerou o erro. | OPERACIONAL | — |
| USUARIOSISTEMA | VARCHAR2(30) | Usuário do sistema. | OPERACIONAL | — |
| MAQUINA | VARCHAR2(30) | Maquina que gerou o log. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
