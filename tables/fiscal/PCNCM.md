# 📊 Tabela: PCNCM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODNCM | VARCHAR2(15) | Código NCM. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(500) | Descrição NCM. | OPERACIONAL | — |
| CAPITULO | NUMBER(2,0) | Capítulo NCM. | OPERACIONAL | — |
| CODEX | NUMBER(4,0) | Código de exceção. | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data da Inclusão. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data da Exclusão. | OPERACIONAL | — |
| CODUSURINCLUSAO | NUMBER(8,0) | Código do Usuário que Cadastrou o NCM. | OPERACIONAL | — |
| CODUSUREXCLUSAO | NUMBER(8,0) | Código do Usuário que Inativou o NCM. | OPERACIONAL | — |
| CODNCMEX | VARCHAR2(20) | Código NCM de exceção. | CHAVE PRIMÁRIA (PK) | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |
| OBRIGARECEITUARIOAGRICOLA | VARCHAR2(1) | Obrigar receituario agricola | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
