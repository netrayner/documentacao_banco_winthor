# 📊 Tabela: PCCONHECITEMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| PROTOCOLO | VARCHAR2(50) | Número do protocolo indentificador do conhecimento de frete | CHAVE PRIMÁRIA (PK) | — |
| CGCEMBARCADORA | VARCHAR2(18) | CNPJ da empresa embardadora | CHAVE PRIMÁRIA (PK) | — |
| CIDADEEMBARCADORA | VARCHAR2(50) | Cidade onde está localizada a empresa embarcadora | OPERACIONAL | — |
| NOMEEMBARCADORA | VARCHAR2(70) | Nome da empresa embarcadora | OPERACIONAL | — |
| CGCDESTINATARIO | VARCHAR2(18) | CNPJ do destinatário | OPERACIONAL | — |
| NOMEDESTINATARIO | VARCHAR2(50) | Nome da empresa destinatário | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota de conhecimento | CHAVE PRIMÁRIA (PK) | — |
| SERIE | VARCHAR2(2) | Série da nota de conhecimento | OPERACIONAL | — |
| ESPECIE | VARCHAR2(2) | Espécia da nota de conhecimento | OPERACIONAL | — |
| NATUREZA | VARCHAR2(40) | Naturaza da nota de conhecimento | OPERACIONAL | — |
| QTITENS | NUMBER(9,0) | Quantidade de itens da nota de conhecimento | OPERACIONAL | — |
| PESO | NUMBER(18,6) | Peso informado na nota de conhecimento | OPERACIONAL | — |
| VOLUME | NUMBER(18,6) | Volume informado na nota de conhecimento | OPERACIONAL | — |
| VLTOTAL | NUMBER(18,6) | Valor total da nota de conhecimento | OPERACIONAL | — |
| PROCESSADO | VARCHAR2(1) | Indica se na nota de conhecimento foi processada ou não | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Código fiscal / CFOP da nota de conhecimento | OPERACIONAL | — |
| TIPOFRETE | VARCHAR2(1) | Tipo de frete CIF / FOB | OPERACIONAL | — |
| VLFRETE | NUMBER(18,6) | Valor do frete de cada conhecimento | OPERACIONAL | — |
| VLTOTFRETE | NUMBER(18,6) | Valor total do frete | OPERACIONAL | — |
| VLBASEICMS | NUMBER(18,6) | Valor base de icms | OPERACIONAL | — |
| VLICMS | NUMBER(18,6) | Valor de ICMS | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Valor do seguro | OPERACIONAL | — |
| ALIQUOTA | NUMBER(7,2) | Grava informação da aliquota de icms | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
