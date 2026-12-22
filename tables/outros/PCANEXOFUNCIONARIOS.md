# 📊 Tabela: PCANEXOFUNCIONARIOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODANEXO | NUMBER(10,0) | Código identificador do anexo | CHAVE PRIMÁRIA (PK) | — |
| DATAHORAARQUIVO | DATE | Data e hora da gravação do arquivo | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matrícula do funcionário associado ao arquivo | OPERACIONAL | — |
| NOMEANEXO | VARCHAR2(200) | Nome do arquivo | OPERACIONAL | — |
| OBSANEXO | VARCHAR2(200) | Observação do anexo | OPERACIONAL | — |
| ANEXO | BLOB | Anexo que será salvo vinculado ao funcionário | OPERACIONAL | — |
| MATRICULAINCLUSAO | NUMBER(8,0) | Matricula usuário inclusão anexo | OPERACIONAL | — |
| CAMINHOARQUIVO | VARCHAR2(1000) | Caminho absoluto do arquivo selecionado no momento do upload | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
