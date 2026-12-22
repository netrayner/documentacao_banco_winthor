# 📊 Tabela: PCECOMMERCEB2BLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODIGO | VARCHAR2(10) | Código do erro | OPERACIONAL | — |
| ROTINA | VARCHAR2(50) | Nome da rotina que gerou o erro | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(500) | Mensagem do erro | OPERACIONAL | — |
| COMPUTADOR | VARCHAR2(50) | Nome do computador que gerou o erro | OPERACIONAL | — |
| USUARIOSO | VARCHAR2(50) | Usuário do sistema operacional | OPERACIONAL | — |
| DTEVENTO | TIMESTAMP(6) | Data e Hora do Evento | OPERACIONAL | — |
| EVENTO | VARCHAR2(15) | Descrição do Evento | OPERACIONAL | — |
| ENTIDADE | VARCHAR2(25) | Descrição da Entidade | OPERACIONAL | — |
| STATUS | VARCHAR2(20) | Estado do Evento | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| TIPOINTEGRACAO | NUMBER(4,0) | Tipo da Integração | OPERACIONAL | — |
| ID | VARCHAR2(25) | Identificador da Entidade | OPERACIONAL | — |
| DADOS | CLOB | Estrutura XML do Evento | OPERACIONAL | — |
| FILAID | VARCHAR2(25) | Identificador da Fila | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
