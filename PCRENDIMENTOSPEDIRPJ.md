# 📊 Tabela: PCRENDIMENTOSPEDIRPJ

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSERVICO | NUMBER(10,0) | Código do serviço | CHAVE PRIMÁRIA (PK) | — |
| CODTIPORENDIMENTO | NUMBER(10,0) | Código natureza do rendimento | OPERACIONAL | — |
| VALORBRUTONF | NUMBER(14,2) | Valor total da nota fiscal | OPERACIONAL | — |
| VALORBASERENTENCAO | NUMBER(14,2) | Valor base de retenção\t | OPERACIONAL | — |
| PERCRETENCAO | NUMBER(14,2) | Percentual alíquota retenção | OPERACIONAL | — |
| VALORRETENCAOIR | NUMBER(14,2) | Valor retenção IR | OPERACIONAL | — |
| VALORRETENCAOPIS | NUMBER(14,2) | Valor retenção PIS | OPERACIONAL | — |
| VALORRETENCAOCOFINS | NUMBER(14,2) | Valor retenção COFINS | OPERACIONAL | — |
| VALORRETENCAOCSLL | NUMBER(14,2) | Valor retenção CSLL | OPERACIONAL | — |
| OBSERVACOES | VARCHAR2(200) | Campo de observações | OPERACIONAL | — |
| PERCRETENCAOPCC | NUMBER(6,2) | Percentual alíquota retenção PCC | OPERACIONAL | — |
| VALORRETENCAOPCC | NUMBER(14,2) | Valor retenção PCC | OPERACIONAL | — |
| PERCRETENCAOIR | NUMBER(6,2) | Percentual alíquota retenção IR | OPERACIONAL | — |
| PERCRETENCAOPIS | NUMBER(6,2) | Percentual alíquota retenção PIS | OPERACIONAL | — |
| PERCRETENCAOCOFINS | NUMBER(6,2) | Percentual alíquota retenção COFINS | OPERACIONAL | — |
| PERCRETENCAOCSLL | NUMBER(6,2) | Percentual alíquota retenção CSLL | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
