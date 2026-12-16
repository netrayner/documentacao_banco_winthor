# 📊 Tabela: PCUEPSSAIDUE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSENT | NUMBER(10,0) | Número de Transação da entrada | CHAVE PRIMÁRIA (PK) | — |
| DTENT | DATE | Data da nota de entrada | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de Transação da saída | CHAVE PRIMÁRIA (PK) | — |
| DTSAIDA | DATE | Data da transação de saida | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do Produto | CHAVE PRIMÁRIA (PK) | — |
| CHAVENFEULTENT | VARCHAR2(44) | Chave da nfe da última entrada filial origem | OPERACIONAL | — |
| NUMTRANSENTULTENT | NUMBER(10,0) | Número da transação da última entrada filial origem | OPERACIONAL | — |
| NUMNFULTENT | NUMBER(10,0) | Número da nota da última entrada filial origem | OPERACIONAL | — |
| CODFORNECULTENT | NUMBER(6,0) | Código do fornecedor da última filial origem | OPERACIONAL | — |
| SERIEULTENT | VARCHAR2(3) | Série da nota da última filial origem | OPERACIONAL | — |
| NUMSEQENTULTENT | NUMBER(5,0) | Número seqencial de entrada do item da filial origem | OPERACIONAL | — |
| CODFILIALULTENT | VARCHAR2(2) | Código da filial origem informado na tela para consulta | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Campo para replicar o numseq das notas de entrada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
