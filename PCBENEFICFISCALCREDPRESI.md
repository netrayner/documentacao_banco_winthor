# 📊 Tabela: PCBENEFICFISCALCREDPRESI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBENEFICIOFISCAL | VARCHAR2(10) | Código Benefício Fiscal | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Código da Figura Tributária rotina 514 | OPERACIONAL | — |
| ALIQICMSNF | NUMBER(12,4) | Alíquota ICMS da NF | CHAVE PRIMÁRIA (PK) | — |
| ALIQCREDPRESUMIDO | NUMBER(12,4) | Alíquota Crédito Presumido | OPERACIONAL | — |
| IDPRES | NUMBER(10,0) | ID Crédito Presumido | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
