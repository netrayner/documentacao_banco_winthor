# 📊 Tabela: PCGRUPOSCAMPANHAC

> **Descrição (Oracle):** Tabela de Grupos de campanha

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGRUPO | NUMBER(6,0) | Código do grupo. | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(2) | Tipo do grupo. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código filial do grupo. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(100) | Descrição do grupo. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data exclusão do grupo. | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data inclusão do grupo. | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código funcionário. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| DATAALTERACAO | DATE | Data de alteração, caso algum registro seja inserido e/ ou alterado na tabela, independente do tipo do grupo. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
