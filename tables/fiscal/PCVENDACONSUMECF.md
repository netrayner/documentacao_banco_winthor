# 📊 Tabela: PCVENDACONSUMECF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMPEDECF | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCCX | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXA | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMCUPOM | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| SERIEECF | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CLIENTE | VARCHAR2(60) | Descricao coluna CLIENTE | OPERACIONAL | — |
| CGCENT | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| ENDERENT | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| BAIRROENT | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TELENT | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| MUNICENT | VARCHAR2(16) | Sem descrição | OPERACIONAL | — |
| ESTENT | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CEPENT | VARCHAR2(9) | Sem descrição | OPERACIONAL | — |
| IEENT | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| NOMECONTATO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TELEFONECONTATO | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| OBSCONTATO | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Flag se a exportação ocorreu. | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data em que a exportação do BD local ocorreu. | OPERACIONAL | — |
| NUMEROENT | VARCHAR2(6) | Número do endereço | OPERACIONAL | — |
| RG | VARCHAR2(20) | Caso haja bebida alcoolica na venda será necessário infomar o RG do cliente. | OPERACIONAL | — |
| DTNASC | DATE | Caso haja bebida alcoolica na venda será necessário informar a data de nascimento do cliente. | OPERACIONAL | — |
| IDENTIFICACAO_ESTRANGEIRO | VARCHAR2(20) | Identificação de estrangeiros na venda. | OPERACIONAL | — |
| CONSUMIDORFINAL | VARCHAR2(1) | Indica se cliente é consumidor final | OPERACIONAL | — |
| CONTRIBUINTE | VARCHAR2(1) | Indica se cliente é contribuinte | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(256) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
