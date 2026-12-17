# 📊 Tabela: PCMANIFDESTINATARIOLOG

> **Descrição (Oracle):** Tabela de log de manifestação de documentos eletrônicos.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código de identificação | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(10,0) | Código Func. realizou a operação | OPERACIONAL | — |
| MAQUINA | VARCHAR2(30) | Maquina que realizou a operação | OPERACIONAL | — |
| USUARIOSO | VARCHAR2(30) | Usuario do sistema operacional | OPERACIONAL | — |
| DATA | DATE | Data da operação | OPERACIONAL | — |
| OPCAOUTILIZADA | NUMBER(2,0) | Opção selecionada pelo usuário | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Filial utilizada na operação | OPERACIONAL | — |
| CONSULTOUNFTRANSF | VARCHAR2(1) | Indica se consultou notas de transferencias | OPERACIONAL | — |
| SITCONFIRMACAODEST | NUMBER(1,0) | Confirmação Destinatário | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(64) | Programa ou rotina que realizou o evento | OPERACIONAL | — |
| PROTOCOLOEVENTO | VARCHAR2(20) | Protocolo do evento na Sefaz | OPERACIONAL | — |
| DESCRICAOEVENTO | VARCHAR2(60) | Descrição do evento na Sefaz | OPERACIONAL | — |
| TIPOEVENTO | NUMBER(6,0) | Identificador do evento na Sefaz | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
