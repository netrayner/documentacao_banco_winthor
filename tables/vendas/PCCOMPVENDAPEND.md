# 📊 Tabela: PCCOMPVENDAPEND

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCRASTREABILIDADE](../fiscal/PCRASTREABILIDADE.md) |
| NUMSEQVENDA | NUMBER(20,0) | Número sequencia pedido venda | CHAVE ESTRANGEIRA (FK) | [PCRASTREABILIDADE](../fiscal/PCRASTREABILIDADE.md) |
| NUMSEQ | NUMBER(6,0) | Número sequencia pedido compra | CHAVE PRIMÁRIA (PK) | — |
| QTDE | NUMBER(20,6) | Qtde Atendida | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido de compra | CHAVE PRIMÁRIA (PK) | — |
| NUMPEDVENDA | NUMBER(10,0) | Número do pedido de venda | CHAVE ESTRANGEIRA (FK) | [PCRASTREABILIDADE](../fiscal/PCRASTREABILIDADE.md) |
| NUMPEDPAI | NUMBER(10,0) | Número do pedido de compra Master | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número transação NF entrada | CHAVE PRIMÁRIA (PK) | — |
| LIBERADOVENDA | VARCHAR2(1) | Entrada liberada para venda | OPERACIONAL | — |
| DTCANCEL | DATE | Data cancelamento Entrada | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | Rotina Lançamento | OPERACIONAL | — |
| VERSAO | VARCHAR2(20) | Versão rotina | OPERACIONAL | — |
| NUMSEQENT | NUMBER(6,0) | Número Sequencia Entrada | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
