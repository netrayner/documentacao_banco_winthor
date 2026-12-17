# 📊 Tabela: PCMETAOSCOMODC

> **Descrição (Oracle):** Tabela de cabeçalho das metas de comodato e ordem de serviço

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMMETA | NUMBER(8,0) | Campo para armazenar o código da meta | CHAVE PRIMÁRIA (PK) | — |
| TIPOMETA | NUMBER(1,0) | Campo para armazenar o tipo da meta | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Campo para armazenar a descrição da meta. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Campo para armazenar o código da filial em que a meta será validada | OPERACIONAL | — |
| DTINICIO | DATE | Campo para armazenar a data de inicio da meta. | OPERACIONAL | — |
| DTFIM | DATE | Campo para armazenar a data fim da meta. | OPERACIONAL | — |
| OBS | VARCHAR2(200) | Campo para armazenar as observações da meta. | OPERACIONAL | — |
| DTCANCEL | DATE | Campo para armazenar a data do cancelamento da meta. | OPERACIONAL | — |
| TODASCONDICOES | VARCHAR2(1) | Campo para armazenar se para na apuração da meta o participante deve alcançar todos os critérios da meta. | OPERACIONAL | — |
| TODOSRCA | VARCHAR2(1) | Campo para armazenar se todos os RCAs participam da meta. | OPERACIONAL | — |
| TODOSFUNC | VARCHAR2(1) | Campo para armazenar se todos os funcionários participam da meta. | OPERACIONAL | — |
| TODOSSUP | VARCHAR2(1) | Campo para armazenar se todos os supervisores participam da meta. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
