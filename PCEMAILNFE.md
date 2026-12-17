# 📊 Tabela: PCEMAILNFE

> **Descrição (Oracle):** Tabela de fila de e-mails NF-e

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Códifo da filial da NF | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(44) | Chave NF-e da nota fiscal | OPERACIONAL | — |
| TIPOENVIO | VARCHAR2(1) | Tipo do envio (E - Emissão / C - Cancelamento) da NF | OPERACIONAL | — |
| EMAIL | VARCHAR2(200) | E-mail a ser enviado | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data da inclusão do email na fila | OPERACIONAL | — |
| TIPOMOV | VARCHAR2(1) | Entrada ou Saida | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(10,0) | Número da transação da nota no banco de dados | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota no banco de dados | OPERACIONAL | — |
| DESTINATARIO | VARCHAR2(60) | Nome do destinatário do email | OPERACIONAL | — |
| ORIGEM | VARCHAR2(60) | Origem do email (Cliente, Transportadora, Redespacho) | OPERACIONAL | — |
| PROCESSADO | VARCHAR2(1) | Utilizado para controle de envio de email (S - PROCESSANDO, N - REGISTRO LIVRE PARA ENVIO) | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(1000) | Mensagem sobre o envio do email | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
