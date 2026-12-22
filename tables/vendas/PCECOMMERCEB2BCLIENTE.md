# 📊 Tabela: PCECOMMERCEB2BCLIENTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial da integração B2B | CHAVE PRIMÁRIA (PK) | — |
| TIPOINTEGRACAO | NUMBER(4,0) | Tipo de integração do B2B | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Código do cliente | CHAVE PRIMÁRIA (PK) | — |
| DTINCLUSAO | DATE | Data inclusão | OPERACIONAL | — |
| SITUACAOECOMMERCEB2B | VARCHAR2(3) | Situação do cliente no e-commerce B2B | OPERACIONAL | — |
| DTAPROVACAO | DATE | Data de aprovação do limite de crédito | OPERACIONAL | — |
| CODFUNCAPROVACAO | NUMBER(10,0) | Responsável pela aprovação do limite de crédito | OPERACIONAL | — |
| DTREPROVACAO | DATE | Data da reprovação do limite de crédito | OPERACIONAL | — |
| CODFUNCREPROVACAO | NUMBER(10,0) | Responsável pela reprovação do limite de crédito | OPERACIONAL | — |
| ROWIDCLI | VARCHAR2(50) | ROWID do registro na PCCLIENT | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
