# 📊 Tabela: PCEMAILDFEENVIADO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Número de transação do DFe | CHAVE PRIMÁRIA (PK) | — |
| TIPOMOV | VARCHAR2(1) | Flag de Entrada ou Saída(E e S) | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial do DFe | OPERACIONAL | — |
| TIPODOC | VARCHAR2(4) | Tipo do documento(NFe, CTe, CCe, MDFe) | OPERACIONAL | — |
| TIPOENVIO | VARCHAR2(1) | Tipo do envio (E - Emissão / C - Cancelamento) do DFe | CHAVE PRIMÁRIA (PK) | — |
| EMAIL | VARCHAR2(80) | E-mail do destinatário | CHAVE PRIMÁRIA (PK) | — |
| NUMNOTA | VARCHAR2(10) | Número do DFe | OPERACIONAL | — |
| CHAVEDFE | VARCHAR2(55) | Chave do DFe | OPERACIONAL | — |
| DESTINATARIO | VARCHAR2(100) | Nome do destinatário do e-mail | OPERACIONAL | — |
| ORIGEM | VARCHAR2(60) | Origem do e-mail (Cliente, Transportadora, Redespacho) | OPERACIONAL | — |
| PROCESSADO | VARCHAR2(1) | Utilizado para controle de envio de e-mail (S - PROCESSANDO, N - REGISTRO LIVRE PARA ENVIO) | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(1000) | Mensagem sobre o envio do e-mail | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data da inclusão do e-mail na fila | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
