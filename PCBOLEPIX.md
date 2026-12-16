# 📊 Tabela: PCBOLEPIX

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial do titulo a receber | OPERACIONAL | — |
| CODCLI | NUMBER(9,0) | Código do cliente do titulo a receber | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação da nota de saída vinculada ao titulo a receber | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Número da prestação do titulo a receber | OPERACIONAL | — |
| QRCODEPIX | CLOB | QrCode gerado pelo bolepix | OPERACIONAL | — |
| COPIAECOLA | CLOB | Copia e Cola gerado pelo bolepix em base64 | OPERACIONAL | — |
| NUMTRANSBOLEPIX | VARCHAR2(50) | Número de transação única do bolepix junto a API | OPERACIONAL | — |
| NUMTRANSSHIPAY | VARCHAR2(50) | Número de transação único vinculado a SHIPAY com a API | OPERACIONAL | — |
| DTBOLEPIX | TIMESTAMP(6) | Data de geração e atualização do bolepix | OPERACIONAL | — |
| STATUSBOLEPIX | VARCHAR2(30) | Status do bolepix: ENVIADO, GERADO, IMPRESSO | OPERACIONAL | — |
| ARQUIVOB64 | CLOB | PDF gerado do bolepix em base64 | OPERACIONAL | — |
| NOSSONUMBOLEPIX | NUMBER(14,0) | Nosso número gerado no bolepix | CHAVE PRIMÁRIA (PK) | — |
| LINHADIG | VARCHAR2(100) | Linha digitável gerado no bolepix | OPERACIONAL | — |
| CODBARRA | VARCHAR2(44) | Código de barra gerado no bolepix | OPERACIONAL | — |
| LOGGERACAO | CLOB | Log com a informação do processo de geração do bolepix | OPERACIONAL | — |
| STATUSRETORNO | VARCHAR2(30) | Status do bolepix gerado | OPERACIONAL | — |
| LOGBAIXA | CLOB | Mensagem de log ao executar a baixa do bolepix | OPERACIONAL | — |
| FORMARECEBIMENTO | VARCHAR2(30) | Forma de recebimento do bolepix | OPERACIONAL | — |
| MENSAGEMPROCESSADORA | CLOB | Mensagem recebida da processadora do bolepix | OPERACIONAL | — |
| MENSAGEMTECHFIN | CLOB | Mensagem recebida da techfin | OPERACIONAL | — |
| VPAGO | NUMBER(14,2) | Valor pago do bolepix | OPERACIONAL | — |
| DTPAG | DATE | Data do pagamento do bolepix | OPERACIONAL | — |
| DATAEXPIRACAO | TIMESTAMP(6) | Data de expiração do bolepix | OPERACIONAL | — |
| NSUBOLEPIX | VARCHAR2(100) | Numero sequencial do bolepix | OPERACIONAL | — |
| NOSSONUMEROBCO | VARCHAR2(30) | Descrição coluna NOSSONUMBCO | OPERACIONAL | — |
| REFERENCENUMBER | VARCHAR2(100) | Descricao coluna REFERENCENUMBER | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento do Bolepix | OPERACIONAL | — |
| LOGCANCELAMENTO | CLOB | Grava a o resultado do processo de cancelamento. | OPERACIONAL | — |
| CODCOBPIX | VARCHAR2(4) | Código de cobrança da geração do bolepix | OPERACIONAL | — |
| CODBANCOPIX | NUMBER(4,0) | Código do banco gerado no bolepix | OPERACIONAL | — |
| TXJUROS | NUMBER(6,2) | Taxa de juros obtida da cobrança no momento da geração do bolepix | OPERACIONAL | — |
| PERCMULTA | NUMBER(7,4) | Taxa de multa obtida da cobrança no momento da geração do bolepix | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
