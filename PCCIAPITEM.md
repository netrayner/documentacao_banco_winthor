# 📊 Tabela: PCCIAPITEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODITEM | NUMBER(10,0) | Código do item de apuração. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Cód. filial do item apurado. | OPERACIONAL | — |
| MES | NUMBER(2,0) | Mês apuração. | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano apuração. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto. | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Numero de transação de entrada. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numero de transação de saida. | OPERACIONAL | — |
| FATOR | VARCHAR2(10) | Fator de aplicação. | OPERACIONAL | — |
| VLCREDITO | NUMBER(18,2) | Valor base do credito do CIAP. | OPERACIONAL | — |
| VLBASECREDITO | NUMBER(18,2) | Valor Credito do CIAP. | OPERACIONAL | — |
| APURADO | VARCHAR2(1) | Indica se o item ja foi apurado. | OPERACIONAL | — |
| CODSALDO | NUMBER(6,0) | Código do saldo inivial vinculado. | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(18,6) | Numero da Transação de Entrada ou Saída | OPERACIONAL | — |
| TIPOTRANSACAO | VARCHAR2(2) | Tipo da Transação do Ativo Imobilizado | OPERACIONAL | — |
| DATAINICIOCIAP | DATE | Data de Início do cálculo do CIAP | OPERACIONAL | — |
| DATAFINALCIAP | DATE | Data Final do Cálculo do CIAP | OPERACIONAL | — |
| DATABAIXA | DATE | Data Baixa CIAP | OPERACIONAL | — |
| CODPRODSEQ | VARCHAR2(17) | Esta coluna diferencia um produto que recebeu mais de uma entrada em uma mesma transação, quando esse campo estiver preenchido o  ITEMDUPLICADO deve estar com o valor S | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
