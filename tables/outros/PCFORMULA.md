# 📊 Tabela: PCFORMULA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORMULA | VARCHAR2(200) | Código da formula | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(300) | Descrição da formula | OPERACIONAL | — |
| FORMULA | CLOB | Formula | OPERACIONAL | — |
| CODTIPOFORMULA | NUMBER(8,0) | Código do tipo da fórmula | CHAVE ESTRANGEIRA (FK) | [PCFORMULATIPO](PCFORMULATIPO.md) |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário de inclusão | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuario que alterou | OPERACIONAL | — |
| CODIGO | NUMBER(4,0) | Indice para pesquisa | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
