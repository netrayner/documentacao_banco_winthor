# 📊 Tabela: PCESTCOM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENT | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| VLDEVOLUCAO | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLESTORNO | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| DTESTORNO | DATE | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| HISTORICO | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| DTLANC | DATE | Sem descrição | OPERACIONAL | — |
| VLESTORNOCMV | NUMBER(18,6) | Indica o valor estorno CMV. | OPERACIONAL | — |
| CODUSUR2 | NUMBER(6,0) | Indica o código do primeiro profissional. | OPERACIONAL | — |
| CODUSUR3 | NUMBER(6,0) | Indica o código do segundo profissional. | OPERACIONAL | — |
| CODUSUR4 | NUMBER(6,0) | Indica o código do terceiro profissional. | OPERACIONAL | — |
| VLESTORNO2 | NUMBER(14,2) | Data de pagamento comisão do primeiro profissional. | OPERACIONAL | — |
| VLESTORNO3 | NUMBER(14,2) | Data de pagamento comisão do segundo profissional. | OPERACIONAL | — |
| VLESTORNO4 | NUMBER(14,2) | Data de pagamento comisão do segundo profissional. | OPERACIONAL | — |
| DTPAGCOMISSAO | DATE | Data de pagamento da comissão referente a devolução | OPERACIONAL | — |
| DTPAGCOMISSAOOP | DATE | Fechamento de comissão do Operador | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
