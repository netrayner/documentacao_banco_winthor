# 📊 Tabela: PCSECAOWEB

> **Descrição (Oracle):** Cadastro de Seção para WEB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSECAO | NUMBER(10,0) | Codigo da Seção | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição da Seção | OPERACIONAL | — |
| CODDEPTO | NUMBER(10,0) | Codigo do Departamento | OPERACIONAL | — |
| QTDIASESTSEGURANCA | NUMBER(18,2) | Valor Estoque Segurança | OPERACIONAL | — |
| SITUACAOWEB | VARCHAR2(1) | VARCHAR2(1) | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| DTULTALTER | DATE | Data de ultima alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
