# 📊 Tabela: PCIMPORTCOMPACTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SEQUENCIA | NUMBER(20,0) | Sequência da tabela | CHAVE PRIMÁRIA (PK) | — |
| TIPOIMPOSTO | VARCHAR2(20) | Tipo de Imposto (ICMS, PIS, COFINS ou IPI | OPERACIONAL | — |
| IDENTIFICARTRIB | VARCHAR2(200) | Identificação de tributação | OPERACIONAL | — |
| DESTINACAO | VARCHAR2(50) | Destinação que vem no arquivo importado | OPERACIONAL | — |
| ICMS_ALIQ | NUMBER(18,4) | Alíquota de ICMS | OPERACIONAL | — |
| ICMS_ST_ALIQ | NUMBER(18,4) | Alíquota de ICMS ST | OPERACIONAL | — |
| ICMS_ST_MVA | NUMBER(18,4) | Alíquota de ICMS ST MVA | OPERACIONAL | — |
| ICMS_ST_MVA_AJ | NUMBER(18,4) | Alíquota de ICMS ST MVA Ajustado | OPERACIONAL | — |
| PIS_ALIQ | NUMBER(18,4) | Alíquota do PIS | OPERACIONAL | — |
| COFINS_ALIQ | NUMBER(18,4) | Alíquota da COFINS | OPERACIONAL | — |
| PIS_CST | NUMBER(18,4) | Código Situação Tributária do PIS | OPERACIONAL | — |
| COFINS_CST | NUMBER(18,4) | Código Situação Tributária da COFINS | OPERACIONAL | — |
| PIS_P_RED_BC | NUMBER(18,4) | Alíquota da Base Cálc. Da Redução do PIS | OPERACIONAL | — |
| COFINS_P_RED_BC | NUMBER(18,4) | Alíquota da Base Cálc. Da Redução da COFINS | OPERACIONAL | — |
| IPI_ALIQ | NUMBER(18,4) | Alíquota do IPI | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
