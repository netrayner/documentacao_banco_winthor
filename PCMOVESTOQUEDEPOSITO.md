# 📊 Tabela: PCMOVESTOQUEDEPOSITO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Código agrupador dos itens de uma transação entre depósitos(DEFSEQ_NUMTRANS_MOVDEP) | OPERACIONAL | — |
| CODREQUISICAO | NUMBER(10,0) | Código agrupador dos itens de uma requisição entre depósitos(DEFSEQ_CODREQUISICAO) | OPERACIONAL | — |
| DATA | DATE | Data da efetiva transação | OPERACIONAL | — |
| DTGERACAO | DATE | Data e hora da inserção dos dados na tabela | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CODDEPOSITOORIG | NUMBER(10,0) | Código do depósito de origem da transação | OPERACIONAL | — |
| CODAUXILIARORIG | NUMBER(20,0) | Código de barras da embalagem de origem da transação | OPERACIONAL | — |
| NUMLOTEORIG | VARCHAR2(15) | Nr. Do lote de origem do item da transação | OPERACIONAL | — |
| CODDEPOSITODEST | NUMBER(10,0) | Código do depósito de destino da transação | OPERACIONAL | — |
| CODAUXILIARDEST | NUMBER(20,0) | Código de barras da embalagem de destino da transação | OPERACIONAL | — |
| NUMLOTEDEST | VARCHAR2(15) | Nr. Do lote de destino do item da transação | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Códigoda operação da transação requisitada | OPERACIONAL | — |
| QT | NUMBER(22,8) | Quantidade da movimentação do item | OPERACIONAL | — |
| OBS | VARCHAR2(1000) | Observações gerais sobre esta movimentação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
