# 📊 Tabela: PCALCADACONTAGERENCIALI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODCONTA | NUMBER(10,0) | Código da conta gerencial | CHAVE PRIMÁRIA (PK) | — |
| CODAUTOR | NUMBER(8,0) | Código do autorizante principal | CHAVE PRIMÁRIA (PK) | — |
| CODAUTORSECUNDARIO | NUMBER(8,0) | Código do autorizante secundário | CHAVE PRIMÁRIA (PK) | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que incluiu | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do lançamento | OPERACIONAL | — |
| VLIMITE | NUMBER(22,6) | Valor do limite | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
