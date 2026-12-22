# 📊 Tabela: PCDICIONARIOCHECKLIST

> **Descrição (Oracle):** Checklist por tabela do dicionário de dados

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCHECKLIST | NUMBER(6,0) | Código do checklist | CHAVE PRIMÁRIA (PK) | — |
| NOMEOBJETO | VARCHAR2(100) | Nome da tabela relacionada ao rótulo | CHAVE PRIMÁRIA (PK) | — |
| SEQUENCIA | NUMBER(6,0) | Sequência de execução do checklist | OPERACIONAL | — |
| TITULO | VARCHAR2(150) | Título do checklist | OPERACIONAL | — |
| CODROTINACAD | NUMBER(4,0) | Código da rotina de necessário para complementar o checklist | OPERACIONAL | — |
| PROCESSAMENTO | VARCHAR2(1) | Informar se o checklist e de processamento | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Informar se o checklist esta ativo | OPERACIONAL | — |
| SQLVALIDACAO | CLOB | Script de validação | OPERACIONAL | — |
| SQLGERACAO | CLOB | Script de geração de informação | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro do checklist | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
