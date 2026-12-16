# 📊 Tabela: PCHISTGERENCIADORBOLETO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ACAO | VARCHAR2(15) | Ação do usuário | OPERACIONAL | — |
| ENTIDADE | VARCHAR2(50) | Entidade modificada | OPERACIONAL | — |
| MATRICULAUSUARIO | NUMBER(8,0) | Código da matricula do usuario | OPERACIONAL | — |
| ANTIGO | CLOB | Dados antigos | OPERACIONAL | — |
| NOVO | CLOB | Dados novos | OPERACIONAL | — |
| OBS | VARCHAR2(255) | Observações | OPERACIONAL | — |
| DATA | DATE | Data do evento | OPERACIONAL | — |
| CODIGOENTIDADE | VARCHAR2(15) | Identificação da entidade | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
