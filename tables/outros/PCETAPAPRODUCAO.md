# 📊 Tabela: PCETAPAPRODUCAO

> **Descrição (Oracle):** Cadastro de etapas de produção.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODETAPA | NUMBER(6,0) | código da etapa da produção. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Descrição da etapa de produção. | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status da etapa de produção. | OPERACIONAL | — |
| OBRIGATORIA | VARCHAR2(1) | Obrigatoriedade da etapa de produção. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
