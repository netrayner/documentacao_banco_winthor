# 📊 Tabela: PCCONCILIACARTAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DUPLIC | NUMBER(10,0) | Campo para armazenar o número da duplicata. | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Campo para armazenar a prestação da duplicata. | CHAVE PRIMÁRIA (PK) | — |
| DTEMISSAO | DATE | Campo para armazenar a data de emissão. | OPERACIONAL | — |
| DTVENC | DATE | Campo para armazenar a data de vencimento. | OPERACIONAL | — |
| VALOR | NUMBER(10,2) | Campo para armazenar o valor do título. | OPERACIONAL | — |
| NSU | VARCHAR2(15) | Campo para armazenar o NSU do título. | CHAVE PRIMÁRIA (PK) | — |
| CODAUTORIZTEF | NUMBER(6,0) | Campo para armazenar o código de autorização da venda TEF. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Campo para armazenar o código da filial. | CHAVE PRIMÁRIA (PK) | — |
| CODADMCARTAO | VARCHAR2(3) | Campo para armazenar o código da administradora de cartão. | OPERACIONAL | — |
| NUMCARTAO | VARCHAR2(30) | Campo para armazenar o número do cartão. | OPERACIONAL | — |
| NUMLOTECARTAOTEF | VARCHAR2(40) | Campo para armazenar o número do lote gerado para conciliação de cartões. | OPERACIONAL | — |
| DTVENCANT | DATE | Campo para armazenar a data de do contas a receber antes de realizar a conciliação. | OPERACIONAL | — |
| CODFUNCCONCILVENC | NUMBER(8,0) | Campo para armazenar o código do funcionário que realizou a conciliação de vencimento. | OPERACIONAL | — |
| DTCONCILVENC | DATE | Campo para armazenar a data e hora de conciliação do vencimento. | OPERACIONAL | — |
| NSUANT | VARCHAR2(15) | Campo para armazenar a data de do contas a receber antes de realizar a conciliação. | OPERACIONAL | — |
| CODFUNCCONCIL | NUMBER(8,0) | Campo para armazenar o código do funcionário que realizou a conciliação dos títulos. | OPERACIONAL | — |
| DTCONCIL | DATE | Campo para armazenar a data e hora de conciliação dos títulos. | OPERACIONAL | — |
| DTEMISSAOANT | DATE | Campo para armazenar a data de emissão anterior à conciliação dos títulos. | OPERACIONAL | — |
| CODAUTORIZTEFANT | NUMBER(6,0) | Campo para armazenar o código de autorização da venda TEF anterior à conciliação dos títulos. | OPERACIONAL | — |
| TIPOREGISTRO | VARCHAR2(6) | Campo para identificar o tipo da operação do registro. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
