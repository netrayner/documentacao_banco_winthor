# 📊 Tabela: PCCONTROLENUMSERIE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSERIE | VARCHAR2(30) | Indica o número de série. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSENT | NUMBER(10,0) | Indica o número da transação de entrada. | OPERACIONAL | — |
| DTSAIDA | DATE | Indica a data de saída. | OPERACIONAL | — |
| DTDEVOL | DATE | Indica a data da devolução. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Indica o número da transação de venda. | CHAVE PRIMÁRIA (PK) | — |
| PRAZOGARANTIA | NUMBER(5,0) | Indica o prazo de grantia do produto. | OPERACIONAL | — |
| DTTERMINOGARANTIA | DATE | Indica a data de término da garantia. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Campo para identificar o pedido que está vinculado a atribuição do número de série ao produto. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da Nota | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número Sequêncial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
