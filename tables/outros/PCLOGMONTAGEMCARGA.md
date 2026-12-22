# 📊 Tabela: PCLOGMONTAGEMCARGA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCARATUAL | NUMBER(10,0) | Número do carregamento atual em que o produto do pedido está vinculado. | OPERACIONAL | — |
| NUMCARANTERIOR | NUMBER(10,0) | Número do carregamento anterior em que o produto do pedido estava vinculado. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido do produto vinculado ao carregamento. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto que está vinculado ao carregamento. | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do funcionário que efetuou a montagem ou a manutenção no carregamento. | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status do produto no carregamento, podendo assumir três possiveis valor, "M" para Montado, "I" para Incluso e "R" para retirado. | OPERACIONAL | — |
| DATA | DATE | Data em que o carregamento foi montado ou que sofreu manutenção. | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade do item no pedido e no carregamento. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(200) | Observação do carregamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
