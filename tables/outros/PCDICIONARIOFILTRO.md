# 📊 Tabela: PCDICIONARIOFILTRO

> **Descrição (Oracle):** Cadastro de Filtros

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | NUMBER(22,0) | Código da rotina que utiliza o filtro | OPERACIONAL | — |
| NOMEOBJETOPAI | VARCHAR2(100) | Nome da tabela pai | CHAVE PRIMÁRIA (PK) | — |
| NOMEOBJETOFILHO | VARCHAR2(100) | Nome da tabela filho | CHAVE PRIMÁRIA (PK) | — |
| NOMECAMPOFILHO | VARCHAR2(100) | Nome do campo filho utilizando no filtro | CHAVE PRIMÁRIA (PK) | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
