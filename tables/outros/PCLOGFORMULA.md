# 📊 Tabela: PCLOGFORMULA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTLOG | DATE | Data de geração do log | OPERACIONAL | — |
| CODUSUARIOLOG | NUMBER(8,0) | Códigod o usuário alterou a registro | OPERACIONAL | — |
| CODFORMULA | VARCHAR2(200) | Código da formula | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(300) | Descrição da formula | OPERACIONAL | — |
| FORMULA | CLOB | Fórmula | OPERACIONAL | — |
| CODTIPOFORMULA | NUMBER(8,0) | Código tipo da fórmula | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código usuario inclusão | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código usuario alteração | OPERACIONAL | — |
| CODIGO | NUMBER(4,0) | Índice de pesquisa | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
