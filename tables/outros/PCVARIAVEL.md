# 📊 Tabela: PCVARIAVEL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TABELA | VARCHAR2(30) | Tabela | CHAVE PRIMÁRIA (PK) | — |
| CAMPO | VARCHAR2(30) | Coluna | CHAVE PRIMÁRIA (PK) | — |
| VALORDEFAULT | VARCHAR2(50) | Valor default | OPERACIONAL | — |
| CODTIPOFORMULA | NUMBER(8,0) | Código do tipo da fórmula | CHAVE PRIMÁRIA (PK) | [PCFORMULATIPO](PCFORMULATIPO.md) |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário de inclusão | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuario que alterou | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
