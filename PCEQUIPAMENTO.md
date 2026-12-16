# 📊 Tabela: PCEQUIPAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODEQUIPAMENTO | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| IDPATRIMONIO | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| DTFABRICACAO | DATE | Sem descrição | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Sem descrição | OPERACIONAL | — |
| VOLTAGEM | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| VIDAUTIL | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| FATORDEPRECIACAO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| OBS1 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| OBS2 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| OBS3 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| CODFUNCEXCLUSAO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCALTERACAO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCINCLUSAO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTINCLUSAO | DATE | Sem descrição | OPERACIONAL | — |
| DTDEVOLUCAO | DATE | Sem descrição | OPERACIONAL | — |
| DTALTERACAO | DATE | Sem descrição | OPERACIONAL | — |
| MARCA | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| MODELO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| DTVENCIMENTO | DATE | Data de vencimento do comodato. | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Indica a situação atual do equipamento. | OPERACIONAL | — |
| VLAQUISICAO | NUMBER(18,6) | Valor unitário da aquisição do equipamento. | OPERACIONAL | — |
| DTAQUISICAO | DATE | Data da aquisição do equipamento. | OPERACIONAL | — |
| STATUS_DMS | VARCHAR2(5) | Status DMS - Unilever | OPERACIONAL | — |
| CODLOCCLI_DMS | VARCHAR2(5) | Código de Localização da conservadora no cliente | OPERACIONAL | — |
| CODMODELO | VARCHAR2(20) | Código do modelo do equipamento | OPERACIONAL | — |
| PROPRIO | VARCHAR2(1) | Equipamento proprio ? | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
