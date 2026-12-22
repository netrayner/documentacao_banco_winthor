# 📊 Tabela: PCLISTAFALTAC

> **Descrição (Oracle):** Sugestão de produtos para compras

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMLISTA | NUMBER(6,0) | Numero da lista de compras | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| LISTA | VARCHAR2(40) | Nome da lista | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(6,0) | Código do funcionário | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do cadastro | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Data de exclusao do registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
