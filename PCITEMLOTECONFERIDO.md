# 📊 Tabela: PCITEMLOTECONFERIDO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMPED | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMLOTE | VARCHAR2(15) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QTCONF | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| CODFUNCCONF | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCSEP | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DATACONF | DATE | Sem descrição | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| PAGTOANTECIPADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMVOLUMESCONFERENCIA | NUMBER(4,0) | Indica a quantidade de volumes confereido de itens. | OPERACIONAL | — |
| CODCERTIFIC | NUMBER(8,0) | Indica o código do certif que o lote em conferencia esta vinculado. | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do Carregamento. | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXA | VARCHAR2(10) | Número de caixas conferidas | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Número de sequencia. | CHAVE PRIMÁRIA (PK) | — |
| QTRESERV | NUMBER(21,8) | Quantidade reservada do lote na conferência do pedido. | OPERACIONAL | — |
| QTINDUZIDA | NUMBER(20,6) | Quantidade induzida no mapa de separação | OPERACIONAL | — |
| DTVALIDADE | DATE | data validade | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
