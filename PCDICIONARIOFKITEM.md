# 📊 Tabela: PCDICIONARIOFKITEM

> **Descrição (Oracle):** Relacionamento entre os campos para composição do relacionamento de tabelas

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NOMEOBJETOPAI | VARCHAR2(100) | Nome da tabela principal | CHAVE PRIMÁRIA (PK) | — |
| NOMECAMPOPAI | VARCHAR2(100) | Nome do campo da tabela principal | CHAVE PRIMÁRIA (PK) | — |
| NOMEOBJETOFILHO | VARCHAR2(100) | Nome da tabela secundária | CHAVE PRIMÁRIA (PK) | — |
| NOMECAMPOFILHO | VARCHAR2(100) | Nome do campo da tabela secundária | CHAVE PRIMÁRIA (PK) | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
