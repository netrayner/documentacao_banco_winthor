# 📊 Tabela: PCNFENTFRETE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENT | NUMBER(10,0) | Número de transação de entrada. | OPERACIONAL | — |
| NUMTRANSENTNF | NUMBER(10,0) | Número de transação de entrada da nota fiscal. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota. | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Série. | OPERACIONAL | — |
| VLTOTALNF | NUMBER(12,2) | Valor da nota. | OPERACIONAL | — |
| VLTOTALFRETE | NUMBER(12,2) | Valor total do frete. | OPERACIONAL | — |
| CODROTINA | VARCHAR2(40) | Rotina. | OPERACIONAL | — |
| PESOFRETE | NUMBER(18,6) | Indica o peso do frete. | OPERACIONAL | — |
| VLTOTALIPI | NUMBER(18,6) | Valor total do IPI de todas as notas fiscais que compõe o conhecimento de frete | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Valor total do IPI de todas as notas fiscais que compõe o conhecimento de frete | OPERACIONAL | — |
| CALCICMSFRETEFOBCSTPROD | VARCHAR2(1) | CST ICMS Frete FOB | OPERACIONAL | — |
| CALCPISCOFINSFRETEFOBCSTPROD | VARCHAR2(1) | CST PIS/COFINS Frete FOB | OPERACIONAL | — |
| CODCONT | NUMBER(10,0) | Código conta de Frete FOB/NF Serviço | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
