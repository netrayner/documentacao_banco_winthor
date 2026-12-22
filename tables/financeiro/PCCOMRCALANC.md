# 📊 Tabela: PCCOMRCALANC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSEQ | NUMBER(18,0) | Vínculo com PCCOMRCA | OPERACIONAL | — |
| RECNUM | NUMBER(8,0) | Vínculo com PCLANC | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | P - Pagamento, I - Imposto, C - Contrapartida | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(100) | Observação | OPERACIONAL | — |
| DTLANC | DATE | Data Lançamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
