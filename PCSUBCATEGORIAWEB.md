# 📊 Tabela: PCSUBCATEGORIAWEB

> **Descrição (Oracle):** Cadastro de Sub - Categoria para WEB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSUBCATEGORIA | NUMBER(15,0) | Codigo Sub categoria | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição Sub categoria | OPERACIONAL | — |
| CODSECAO | NUMBER(10,0) | Codigo da Secao | CHAVE PRIMÁRIA (PK) | — |
| CODCATEGORIA | NUMBER(10,0) | Codigo da Categoria | CHAVE PRIMÁRIA (PK) | — |
| SITUACAOWEB | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| DTULTALTER | DATE | Data de ultima alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
