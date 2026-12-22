# 📊 Tabela: PCDICIONARIO

> **Descrição (Oracle):** Lista de tabelas que compõe o dicionário de dados

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NOMEOBJETO | VARCHAR2(100) | Nome da tabela | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(150) | Descrição da tabela | OPERACIONAL | — |
| SQLOBTEMREGEXCLUIDO | VARCHAR2(100) | SQL usado na pesquisa para obter os registros excluídos. Se vazio indica que os registros são excluídos fisicamente | OPERACIONAL | — |
| DATALANCAMENTO | DATE | Sem descrição | OPERACIONAL | — |
| SQLEXCLUSAO | VARCHAR2(1000) | Sem descrição | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| SQLOBTEMACESSO131 | VARCHAR2(500) | CONTEM SCRIPT DE ACESSO A DADOS DA ROTINA 131 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
