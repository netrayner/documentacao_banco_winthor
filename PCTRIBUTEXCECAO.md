# 📊 Tabela: PCTRIBUTEXCECAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODST | NUMBER(4,0) | Código da tributação de origem | CHAVE PRIMÁRIA (PK) | — |
| CODSTEXCECAO | NUMBER(4,0) | Código da tributação da exceção | CHAVE PRIMÁRIA (PK) | — |
| CODREGRA | NUMBER(6,0) | Código da regra de exceção | CHAVE PRIMÁRIA (PK) | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código o usuário que cadastrou | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(400) | Descrição da Exceção | OPERACIONAL | — |
| ORDEMPRIORIDADE | NUMBER(4,0) | Ordem de Prioridade de Aplicação da Exceção | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
