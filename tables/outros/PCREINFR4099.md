# 📊 Tabela: PCREINFR4099

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Chave da tabela | CHAVE PRIMÁRIA (PK) | — |
| GRUPOID | NUMBER(8,0) | Código do grupo de empresas | OPERACIONAL | — |
| MES | NUMBER(8,0) | Mês do período de competência | OPERACIONAL | — |
| ANO | NUMBER(8,0) | Ano do período de competência | OPERACIONAL | — |
| MARCO_COMPETENCIA | VARCHAR2(10) | Marco do período de competência. | OPERACIONAL | — |
| STATUS | VARCHAR2(100) | Status do processo de fechamento/abertura | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
