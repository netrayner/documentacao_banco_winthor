# 📊 Tabela: PCHISTORICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODHISTORICO | NUMBER(4,0) | Indica o código do histórico. | CHAVE PRIMÁRIA (PK) | — |
| NOME_HISTORICO | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| PERMITIR_INFOCOMPL | CHAR(1) | Sem descrição | OPERACIONAL | — |
| COMPOE_DMPL_DLPA | VARCHAR2(1) | Opção no cadastro de histórico para que esse histórico seja definido se compõe DMPL ou DLPA. | OPERACIONAL | — |
| LOTEIMPORTACAO | NUMBER(10,0) | Campo usando para rastrear um lote de importação feito pela rotina 2127, este valor vem da DFSEQ_IMPCONTABIL | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
