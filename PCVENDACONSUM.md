# 📊 Tabela: PCVENDACONSUM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CLIENTE | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| CGCENT | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| ENDERENT | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| BAIRROENT | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TELENT | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| MUNICENT | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| ESTENT | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CEPENT | VARCHAR2(9) | Sem descrição | OPERACIONAL | — |
| IEENT | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| NOMECONTATO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TELEFONECONTATO | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| OBSCONTATO | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Campo ncessário para relacionamento na tabela PCCIDADE, afim de obter a normalização de CIDADE, ESTADO e COD.IBGE. | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Sem descrição | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Sem descrição | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| NUMEROENT | VARCHAR2(6) | Número de entrega | OPERACIONAL | — |
| RG | VARCHAR2(20) | Caso haja bebida alcoolica na venda será necessário infomar o RG do cliente. | OPERACIONAL | — |
| DTNASC | DATE | Caso haja bebida alcoolica na venda será necessário informar a data de nascimento do cliente. | OPERACIONAL | — |
| IDENTIFICACAO_ESTRANGEIRO | VARCHAR2(20) | Identificação de estrangeiros na venda. | OPERACIONAL | — |
| CONSUMIDORFINAL | VARCHAR2(1) | Indica se cliente é consumidor final | OPERACIONAL | — |
| CONTRIBUINTE | VARCHAR2(1) | Indica se cliente é contribuinte | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
