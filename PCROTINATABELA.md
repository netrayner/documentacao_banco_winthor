# 📊 Tabela: PCROTINATABELA

> **Descrição (Oracle):** Relacionamento entre as rotinas e tabelas do dicionário de dados

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | NUMBER(4,0) | Código da rotina | CHAVE PRIMÁRIA (PK) | — |
| NOMEOBJETO | VARCHAR2(40) | Nome da tabela vinculado a rotina | CHAVE PRIMÁRIA (PK) | — |
| USARCADGENERICO | CHAR(1) | Verifica se aceita usar cadastro generico | OPERACIONAL | — |
| WHEREADICIONALPESQ | VARCHAR2(250) | Clausula adiciona no select de pesquisa | OPERACIONAL | — |
| TITULOROTINA | VARCHAR2(150) | Sem descrição | OPERACIONAL | — |
| PERMITEINCLUIR | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERMITEALTERAR | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERMITEEXCLUIR | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTCADASTRO | DATE | Sem descrição | OPERACIONAL | — |
| ATUALIZARPERMISSAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
