# 📊 Tabela: PCEVENTOSC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID_EVENTO | NUMBER(10,0) | ID Sequencial do Evento | CHAVE PRIMÁRIA (PK) | — |
| CODIGOEVENTO | VARCHAR2(6) | Código evento SEFAZ | OPERACIONAL | — |
| DATAEVENTO | DATE | Data geração do Evento | OPERACIONAL | — |
| PROTOCOLOEVENTO | VARCHAR2(17) | Número do Protocolo | OPERACIONAL | — |
| CHAVE | VARCHAR2(44) | Chave do documento | OPERACIONAL | — |
| CSTAT | VARCHAR2(4) | Código retorno evento da SEFAZ | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(10,0) | Nº Transação da NF | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| TIPOMOV | VARCHAR2(1) | Tipo de Movimentação | OPERACIONAL | — |
| DTCANCEL | DATE | Data do Cancelamento | OPERACIONAL | — |
| MOTIVO | VARCHAR2(200) | Histórico do Evento | OPERACIONAL | — |
| AUTOR | VARCHAR2(10) | Autor do evento | OPERACIONAL | — |
| CODFUNCALT | NUMBER(8,0) | Código usuário | OPERACIONAL | — |
| VERSAOAPLICATIVO | VARCHAR2(10) | Versão do Aplicativo | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status do Evento | OPERACIONAL | — |
| NUMSEQEVENTO | NUMBER(3,0) | Número Sequencia do Evento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
