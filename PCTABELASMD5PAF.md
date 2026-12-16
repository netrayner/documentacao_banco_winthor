# 📊 Tabela: PCTABELASMD5PAF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TABELA | VARCHAR2(50) | Tabela que a linha registra | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data dos dados | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXA | NUMBER(4,0) | Numero do caixa | CHAVE PRIMÁRIA (PK) | — |
| MD5PAF | VARCHAR2(100) | Md5 da quantidade de registros | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Define se o registro foi exportado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
