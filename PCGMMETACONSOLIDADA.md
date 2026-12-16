# 📊 Tabela: PCGMMETACONSOLIDADA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMETA | NUMBER(10,0) | Código da meta | CHAVE PRIMÁRIA (PK) | — |
| CODTIPOMETA | NUMBER(10,0) | Código do tipo de meta | CHAVE PRIMÁRIA (PK) | — |
| CODINDICADOR | NUMBER(10,0) | Código do indicador | CHAVE PRIMÁRIA (PK) | — |
| COLABORADOR | VARCHAR2(255) | Nome do colaborador da meta | OPERACIONAL | — |
| DTULTPROCESSAMENTO | DATE | Data do último processamento da meta | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
