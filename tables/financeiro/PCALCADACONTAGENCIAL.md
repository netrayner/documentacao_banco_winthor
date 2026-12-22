# 📊 Tabela: PCALCADACONTAGENCIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODCONTA | NUMBER(6,0) | Código da conta gerencial | CHAVE PRIMÁRIA (PK) | — |
| CODAUTOR1 | NUMBER(8,0) | Código do autorizante 1 | CHAVE PRIMÁRIA (PK) | — |
| CODAUTOR2 | NUMBER(8,0) | Código do autorizante 2 | CHAVE PRIMÁRIA (PK) | — |
| VLLIMITE | NUMBER(22,6) | Valor do limite | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que incluiu | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do lançamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
