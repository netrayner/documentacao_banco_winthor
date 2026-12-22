# 📊 Tabela: PCPEDIVOLUME

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Numero do pedido | OPERACIONAL | — |
| VOLUME | NUMBER(4,0) | Volume montado | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Numero da nota referente ao volume | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numero da transação referente ao volume | OPERACIONAL | — |
| VOLUMECAIXA | VARCHAR2(14) | Volume da caixa montada | OPERACIONAL | — |
| AGRUPADO | VARCHAR2(1) | Determina se o Volume foi agrupado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
