# 📊 Tabela: PCUEPSSALDOENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSENT | NUMBER(10,0) | Número de Transação da entrada | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data da nota de entrada | OPERACIONAL | — |
| QTCONT | NUMBER(20,6) | Quantidade do produto da nota de entrada | OPERACIONAL | — |
| SALDO | NUMBER(20,6) | Saldo Disponível do produto na entrada | OPERACIONAL | — |
| CHAVENFEULTENT | VARCHAR2(44) | Chave da nfe da última entrada | OPERACIONAL | — |
| NUMTRANSENTULTENT | NUMBER(10,0) | Número da transação da última entrada | OPERACIONAL | — |
| NUMNFULTENT | NUMBER(10,0) | Número da nota da última entrada | OPERACIONAL | — |
| CODFORNECULTENT | NUMBER(6,0) | Código do fornecedor da última filial origem | OPERACIONAL | — |
| SERIEULTENT | VARCHAR2(3) | Série da nota da última filial origem | OPERACIONAL | — |
| NUMSEQENTULTENT | NUMBER(5,0) | Número seqencial de entrada do item da filial origem | OPERACIONAL | — |
| CODFILIALULTENT | VARCHAR2(2) | Código da filial origem informado na tela para consulta | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
