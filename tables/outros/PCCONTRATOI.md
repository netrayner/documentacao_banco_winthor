# 📊 Tabela: PCCONTRATOI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONTRATO | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODPRODCLI | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| PRAZOENTREGA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QTMIN | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| NUMSEQ | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PRODDESCRICAO | VARCHAR2(300) | Indica a descrição do produto no contrato. | OPERACIONAL | — |
| QTDEMINIMA | NUMBER(8,0) | Qtde mínima para venda do produto | OPERACIONAL | — |
| PRODDESCRICAODANFE | VARCHAR2(500) | Descrição produto Danfe | OPERACIONAL | — |
| CODEDITAL | NUMBER(9,0) | Código do edital | OPERACIONAL | — |
| LOTE | VARCHAR2(10) | Lote do edital | OPERACIONAL | — |
| NUMERO_ITEM | NUMBER(9,0) | Numero do item do Edital | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
