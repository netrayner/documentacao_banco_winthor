# 📊 Tabela: PCINUTILIZARNFE

> **Descrição (Oracle):** Tabela de Número de NF-e para Inutilização .

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SERIE | VARCHAR2(3) | Série da NF-e inutilizada. | CHAVE PRIMÁRIA (PK) | — |
| NUMNOTA | NUMBER(9,0) | Número da nota fiscal eletrônica inutilizada. | CHAVE PRIMÁRIA (PK) | — |
| TIPOMOV | VARCHAR2(2) | Tipo da movimentação. | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(10,0) | Número da transação. | CHAVE PRIMÁRIA (PK) | — |
| DTLANC | DATE | Data de lançamento para inutilização. | OPERACIONAL | — |
| DTINUTILIZACAO | DATE | Data da inutilização efetiva. | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(45) | Chave de acesso da Nfe | OPERACIONAL | — |
| RECIBONFE | VARCHAR2(20) | Número do Recibo do Sefaz | OPERACIONAL | — |
| NUMLOTENFE | VARCHAR2(15) | Número do Lote | OPERACIONAL | — |
| NUMTRANSACAONOVA | NUMBER(10,0) | Transação da nota inserida | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(1000) | Mensagem de orientação | OPERACIONAL | — |
| NUMTENTATIVAS | NUMBER(10,0) | Número de tentativas de processamento pelo DocFiscal, para evitar loop e consumo indevido | OPERACIONAL | — |
| NUMTRANSCONTRAPARTIDA | NUMBER(10,0) | Transação da contrapartida gerada | OPERACIONAL | — |
| CSTAT | VARCHAR2(5) | Código retorno da SEFAZ | OPERACIONAL | — |
| DTHORAREQUISICAO | DATE | Data e hora da última requisição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
