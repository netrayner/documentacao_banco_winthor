# 📊 Tabela: PCROTDESCONTINUADAS

> **Descrição (Oracle):** Tabela de rotinas que foram descontinuadas

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Código sequencial do registro. | CHAVE PRIMÁRIA (PK) | — |
| CODROTINA | NUMBER(6,0) | Código da rotina descontinuada. | OPERACIONAL | — |
| NOME | VARCHAR2(40) | Nome da rotina descontinuada. | OPERACIONAL | — |
| MOTIVO | CLOB | Motivo pela qual a rotina foi descontinuada. | OPERACIONAL | — |
| ACAO | CLOB | Ações que o usuário deve realizar. | OPERACIONAL | — |
| DATA | DATE | Data da descontinuação da rotina. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
