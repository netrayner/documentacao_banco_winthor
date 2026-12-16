# 📊 Tabela: PCDEPARATRIBUTACAOC5

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SEQCENARIO | NUMBER(11,0) | Campo sequencial dos cenarios | CHAVE PRIMÁRIA (PK) | — |
| CODIGO_TRIBUTACAO | NUMBER(10,0) | Código referente a tabela PCTRIBUTACAO | CHAVE PRIMÁRIA (PK) | — |
| TIPO_IMPOSTO | VARCHAR2(3) | Tipo do imposto CBS,IBS ou IS | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Indica se a linha esta ativa ou não | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
