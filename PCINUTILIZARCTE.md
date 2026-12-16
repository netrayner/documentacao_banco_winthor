# 📊 Tabela: PCINUTILIZARCTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SERIE | VARCHAR2(3) | Sério do CTE sem retorno SEFAZ. | CHAVE PRIMÁRIA (PK) | — |
| NUMCTE | NUMBER(9,0) | Número do CTE sem retorno SEFAZ. | CHAVE PRIMÁRIA (PK) | — |
| TIPOMOV | VARCHAR2(2) | Tipo da movimentação | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(10,0) | Número da transação | OPERACIONAL | — |
| DTLANC | DATE | Data de lançamento | OPERACIONAL | — |
| DTINUTILIZACAO | DATE | Data de inutilização na SEFAZ | OPERACIONAL | — |
| CHAVECTE | VARCHAR2(45) | Chave de acesso do CTE | OPERACIONAL | — |
| RECIBOCTE | VARCHAR2(20) | Número do recibo SEFAZ | OPERACIONAL | — |
| NUMLOTECTE | VARCHAR2(15) | Número do lote | OPERACIONAL | — |
| NUMTRANSACAONOVA | NUMBER(10,0) | Transação da nota inserida | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(1000) | Mensagem de orientação | OPERACIONAL | — |
| NUMTENTATIVAS | NUMBER(10,0) | Número de tentativas de processamento pelo DocFiscal, para evitar loop e consumo indevido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
