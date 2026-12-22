# 📊 Tabela: PCPEDIETIQUETA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Indica o número do pedido. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto. | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Indica o número da sequência do produto no pedido. | CHAVE PRIMÁRIA (PK) | — |
| NUMETIQUETA | NUMBER(6,0) | Indica o número da etiqueta do produto. | CHAVE PRIMÁRIA (PK) | — |
| QTPEDIDA | NUMBER(20,6) | Indica a quantidade pedida. | OPERACIONAL | — |
| QTSEPARADA | NUMBER(20,6) | Indica a quantidade seperada. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
