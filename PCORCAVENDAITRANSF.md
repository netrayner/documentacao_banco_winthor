# 📊 Tabela: PCORCAVENDAITRANSF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMORCA | NUMBER(10,0) | Número do orçamento de origem | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto transferido | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número sequencial do produto no orçamento | OPERACIONAL | — |
| PVENDA | NUMBER(19,6) | Preço de venda do produto | OPERACIONAL | — |
| PTABELA | NUMBER(19,6) | Preço de tabela do produto | OPERACIONAL | — |
| QT | NUMBER(26,6) | Quantidade Transferida | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(16,0) | Código de barra do produto | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Código do ST do produto | OPERACIONAL | — |
| DTABERTURA | DATE | Data de Abertura da mesa | OPERACIONAL | — |
| NUMFICHAORIG | NUMBER(10,0) | Número da ficha de origem | OPERACIONAL | — |
| NUMFICHADEST | NUMBER(10,0) | Número da ficha de destino | OPERACIONAL | — |
| NUMORCADEST | NUMBER(10,0) | Número do orçamento de destino | OPERACIONAL | — |
| DATATRANSF | DATE | Data da transferencia do produto | OPERACIONAL | — |
| CODFUNCTRANSF | NUMBER(8,0) | Código do funcionario transferencia | OPERACIONAL | — |
| CODSUPERVLIBTRANSF | NUMBER(8,0) | Código do supervisor que liberou a transferencia | OPERACIONAL | — |
| IMPRIMERESTAURANTE | VARCHAR2(1) | Imprime produto no restaurante | OPERACIONAL | — |
| IMPRESSORESTAURANTE | VARCHAR2(1) | Produto impresso no restaurante | OPERACIONAL | — |
| CODGARCOMTRANSF | NUMBER(8,0) | Código do Garçom que solicitou a transferencia | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| CODIMP | NUMBER(6,0) | Código da impressora que imprime o produto | OPERACIONAL | — |
| NUMSEQIMPRESSAO | NUMBER(6,0) | Número sequencial de impressão do produto | OPERACIONAL | — |
| MOTIVOTRANSF | VARCHAR2(120) | Motivo transferencia | OPERACIONAL | — |
| ROTINATRANSF | VARCHAR2(48) | Rotina que fez o lançamento na tabela | OPERACIONAL | — |
| TIPOTRANSF | VARCHAR2(1) | TIpo de transferencia Total ou Parcial | OPERACIONAL | — |
| DTENVIOSERVCARGA | DATE | Data de envio para o servidor de carga | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
