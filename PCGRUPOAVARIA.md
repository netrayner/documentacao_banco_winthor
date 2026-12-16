# 📊 Tabela: PCGRUPOAVARIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGRUPO | NUMBER(6,0) | Cód. Grupo avaria. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Numero do pedido | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(40) | Numero do lote | OPERACIONAL | — |
| QT | NUMBER(20,6) | Qt. Avariado | OPERACIONAL | — |
| NUMVERBA | NUMBER(6,0) | Numero da verba | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Cód. Do produto | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Cód. Filial | OPERACIONAL | — |
| VALORDOGRUPO | NUMBER(16,3) | Valor do grupo | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Cód. Do fornecedor | OPERACIONAL | — |
| CODTIPOAVARIA | NUMBER(2,0) | Cód. Do tipo de avaria. | OPERACIONAL | — |
| TIPOAVARIA | VARCHAR2(40) | Des. Tipo avaria | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status do grupo | OPERACIONAL | — |
| EMITENF | VARCHAR2(1) | Valida se o grupo emite ou não nf | OPERACIONAL | — |
| DATAGRUPO | DATE | Data de geração do Grupo | OPERACIONAL | — |
| DATABAIXAGRUPO | DATE | Data de baixa do Grupo | OPERACIONAL | — |
| CODPRODTROCA | NUMBER(6,0) | Produto para troca | OPERACIONAL | — |
| NUMSEQPED | NUMBER(6,0) | Sequencia do pedido | OPERACIONAL | — |
| QTORIGINAL | NUMBER(20,6) | Qtde. original do grupo | OPERACIONAL | — |
| VLVERBA | NUMBER(16,3) | Vlr. Verba associada | OPERACIONAL | — |
| CODUSUARIOGER | NUMBER(8,0) | Código do usuario gerador do grupo. | OPERACIONAL | — |
| CODMOTIVOAVARIA | NUMBER(4,0) | Código de motivo o qual os produtos do grupo estão sendo avariados. | OPERACIONAL | — |
| CODAVARIA | NUMBER(8,0) | Código da entrada de avaria | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(20,0) | Número de transação da Nota Fiscal de Entrada. | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código do Depósito | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
