# 📊 Tabela: PCRATEIOCONTAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| RECNUM | NUMBER(8,0) | RECNUM do título na PCLANC | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da conta gerencial | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Valor rateado de acordo com o percentual usado | OPERACIONAL | — |
| PERCRATEIO | NUMBER(10,6) | Percentual usado no rateio | OPERACIONAL | — |
| DTLANC | DATE | Data de lançamento do rateio | OPERACIONAL | — |
| CONTRAPARTIDA | VARCHAR2(1) | Indica se houve a contra-partida | OPERACIONAL | — |
| RECNUMPRINC | NUMBER(10,0) | RECNUM do título principal na PCLANC | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial pra qual foi gerado o rateio | OPERACIONAL | — |
| CODRATEIOCONTA | NUMBER(10,0) | Código do rateio de contas padrão | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Numero de transação de entrada | OPERACIONAL | — |
| RECNUMREF | NUMBER(10,0) | Recnum ao que o imposto pertence | OPERACIONAL | — |
| LANCIMPRETIDO | VARCHAR2(1) | Indica se é um lançamento de imposto retido | OPERACIONAL | — |
| TIPOTRIB | VARCHAR2(20) | Tipo do tributo | OPERACIONAL | — |
| NUMTRANSPISCOFINS | NUMBER(10,0) | Numero de transação do PISCONFINS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
