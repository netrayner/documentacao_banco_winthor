# 📊 Tabela: PCCOMPROVANTEENTREGACTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSEQ | NUMBER(3,0) | Número de sequencia dos eventos | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSACAO | NUMBER(16,0) | Número de transação do CTe | CHAVE PRIMÁRIA (PK) | — |
| CHAVENFE | VARCHAR2(45) | Chave de acesso da Nfe | OPERACIONAL | — |
| DTHORAENTREGA | DATE | Data e hora que foi realizada a entrega | OPERACIONAL | — |
| DOCRECEBEDOR | VARCHAR2(20) | Documento do recebedor da mercadoria | OPERACIONAL | — |
| NOMERECEBEDOR | VARCHAR2(60) | Nome do recebedor da mercadoria | OPERACIONAL | — |
| LATITUDE | VARCHAR2(20) | Latitude de onde foi realizada a entrega | OPERACIONAL | — |
| LONGITUDE | VARCHAR2(20) | Longitude de onde foi realizada a entrega | OPERACIONAL | — |
| IMAGEM | CLOB | Imagem do comprovante de entrega | OPERACIONAL | — |
| HASHENTREGA | CLOB | Hash do comprovante de entrega | OPERACIONAL | — |
| DTHASHENTREGA | DATE | Data e hora da geração do hash | OPERACIONAL | — |
| CODSTATUS | NUMBER(10,0) | Código do status do envio do evento | OPERACIONAL | — |
| DESCSTATUS | VARCHAR2(255) | Descrição do status do envio do evento | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Código do motorista da entrega | OPERACIONAL | — |
| IDENTIFICADOR | VARCHAR2(60) | Identificador único para o envio do evento | CHAVE PRIMÁRIA (PK) | — |
| PROTOCOLOCE | VARCHAR2(20) | Numero do protocolo do comprovante de entrega | OPERACIONAL | — |
| TIPOEVENTO | VARCHAR2(2) | Tipo de evento de entrega do CTe (SU e IN) | OPERACIONAL | — |
| NTENTATIVAENTREGA | NUMBER(3,0) | Número da tentativa de entrega | OPERACIONAL | — |
| MOTIVOINSUCESSO | VARCHAR2(1) | Motivo do insucesso: 1, 2, 3 ou 4. | OPERACIONAL | — |
| JUSTIFICATIVAINSUCESSO | VARCHAR2(250) | Justificativa da não entrega | OPERACIONAL | — |
| PROTOCOLOINSUCESSO | VARCHAR2(20) | Protocolo do evento de Insucesso. | OPERACIONAL | — |
| DTCANCELINSUCESSO | DATE | Data de cancelamento do evento de Insucesso | OPERACIONAL | — |
| PROTOCOLOCANCINSUCESSO | VARCHAR2(20) | Protocolo de cancelamento do evento de Insucesso | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
