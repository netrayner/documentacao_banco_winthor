# 📊 Tabela: PCVERBACONTRATOF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCONTRATO | NUMBER(12,0) | Número do contrato. | CHAVE PRIMÁRIA (PK) | [PCVERBACONTRATOC](PCVERBACONTRATOC.md) |
| CODFILIAL | VARCHAR2(2) | Código da filial. | CHAVE PRIMÁRIA (PK) | — |
| DTINCLUSAO | DATE | Data de inclusão do contrato no sistema. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data exclusão do contrato. | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(6,0) | Código do usuário que incluiu o contrato. | OPERACIONAL | — |
| CODUSUARIOEXC | NUMBER(6,0) | Código do usuário que excluiu o contrato. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
