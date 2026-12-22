# 📊 Tabela: PCRATEIOCENTROCUSTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| RECNUM | NUMBER(8,0) | Número do lançamento. | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da Conta Gerencial. | OPERACIONAL | — |
| CODCENTROCUSTO | NUMBER(10,0) | Código do Centro de Custo. | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Valor do lançamento. | OPERACIONAL | — |
| PERCRATEIO | NUMBER(10,6) | Percentual de Rateio do lançamento. | OPERACIONAL | — |
| DTLANC | DATE | Data do lançamento. | OPERACIONAL | — |
| CONTRAPARTIDA | VARCHAR2(1) | Lançamento teve contra-partida | OPERACIONAL | — |
| RECNUMPRINC | NUMBER(10,0) | Número do lançamento principal | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial do centro de custo | OPERACIONAL | — |
| CODIGOCENTROCUSTO | VARCHAR2(40) | Código do centro de custo | OPERACIONAL | — |
| ROTINAUPDATE | VARCHAR2(100) | Campo usado pela trigger TRG_LOG_PCRATEIOCENTROCUSTO para acompanhar alterações na tabela | OPERACIONAL | — |
| ROTINAINSERT | VARCHAR2(100) | Campo usado pela trigger TRG_LOG_PCRATEIOCENTROCUSTO para acompanhar alterações na tabela | OPERACIONAL | — |
| CODFUNCAUTSUPLORC | NUMBER(8,0) | CODIGO FUNCIONARIO AUTORIZACAO SUPLEMENTACAO ORCAMENTARIA | OPERACIONAL | — |
| DATAAUTSUPLORC | DATE | DATA AUTORIZACAO SUPLEMENTACAO ORCAMENTARIA | OPERACIONAL | — |
| ORCAMENTOEXCEDIDO | VARCHAR2(1) | IDENTIFICA QUAL CENTRO DE CUSTO DO RATEIO EXCEDEU O ORÇAMENTO | OPERACIONAL | — |
| NUMTRANSPISCOFINS | NUMBER(10,0) | Numero de transação do PISCONFINS | OPERACIONAL | — |
| RECNUMREF | NUMBER(10,0) | Recnum ao que o imposto pertence | OPERACIONAL | — |
| PERCRATCONTREF | NUMBER(10,6) | Percentual da conta ao que o imposto pertence | OPERACIONAL | — |
| TIPOTRIB | VARCHAR2(20) | Tipo do tributo | OPERACIONAL | — |
| LANCIMPRETIDO | VARCHAR2(1) | Indica se é um lançamento de imposto retido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
