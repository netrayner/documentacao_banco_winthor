# 📊 Tabela: PCTRIBUTEXCECAOREGRA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODREGRA | NUMBER(6,0) | Código da regra de exceção | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(2) | Tipo do objeto a ser validado para a exceção | CHAVE PRIMÁRIA (PK) | — |
| CODIGON | NUMBER(6,0) | Código do objeto a ser validado, quando numérico. | OPERACIONAL | — |
| CODIGOA | VARCHAR2(6) | Código do objeto a ser validado, quando Alfanumérico. | CHAVE PRIMÁRIA (PK) | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código o usuário que cadastrou | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
