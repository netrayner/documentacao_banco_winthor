# 📊 Tabela: PCGIRODIAPERIODOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPERIODO | NUMBER(6,0) | Código do período | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição do período | OPERACIONAL | — |
| NUMDIAS | NUMBER(6,0) | Número de dias | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOCAD | NUMBER(8,0) | Código do usuário que cadastrou | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
