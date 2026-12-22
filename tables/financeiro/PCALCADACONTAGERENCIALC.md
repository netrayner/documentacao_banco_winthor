# 📊 Tabela: PCALCADACONTAGERENCIALC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODCONTA | NUMBER(10,0) | Código da conta gerencial | CHAVE PRIMÁRIA (PK) | — |
| CODAUTOR | NUMBER(8,0) | Código do autorizante principal | CHAVE PRIMÁRIA (PK) | — |
| VLLIMITE | NUMBER(22,6) | Valor de limite autorizado | CHAVE PRIMÁRIA (PK) | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que incluiu | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do lançamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
