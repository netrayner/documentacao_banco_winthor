# 📊 Tabela: PCNVE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| CODNVE | VARCHAR2(8) | Código NVE (NCM) | OPERACIONAL | — |
| CODNIVEL | VARCHAR2(10) | Nível | OPERACIONAL | — |
| CODATRIBUTO | VARCHAR2(10) | Código do atributo | OPERACIONAL | — |
| DESCATRIBUTO | VARCHAR2(100) | Descrição do atributo | OPERACIONAL | — |
| CODESPECIFICACAO | VARCHAR2(10) | Código da especificação | OPERACIONAL | — |
| DESCESPECIFICACAO | VARCHAR2(100) | Descrição da especificação | OPERACIONAL | — |
| UNIDADENVE | VARCHAR2(10) | Unidade de medida do NVE | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
