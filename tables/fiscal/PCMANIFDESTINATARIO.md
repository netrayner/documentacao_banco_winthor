# 📊 Tabela: PCMANIFDESTINATARIO

> **Descrição (Oracle):** Tebela de Manisfestação do destinatário.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| TIPODOCUMENTO | NUMBER(1,0) | 0-NF-e 1-Cancelamento 2-Evento de CC-e | OPERACIONAL | — |
| DATARECEBDOCUMENTO | DATE | Data recebimento do Documento | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| UF | VARCHAR2(2) | UF | OPERACIONAL | — |
| CNPJCPF | VARCHAR2(18) | CNPJ ou CPF | OPERACIONAL | — |
| IE | VARCHAR2(14) | Inscricao Estadual | OPERACIONAL | — |
| NOME | VARCHAR2(60) | Nome/ Razão social | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(44) | Chave Nfe | OPERACIONAL | — |
| DATAENTRADA | DATE | Data de entrada da mercadoria | OPERACIONAL | — |
| DATAEMISSAO | DATE | Data de emissão Nfe e CCe | OPERACIONAL | — |
| TIPONOTA | NUMBER(1,0) | 0=Entrada 1=Saída | OPERACIONAL | — |
| FINALIDADENFE | NUMBER(1,0) | 1=NF-e Normal 2=NF-e Complementar 3=NF-e Ajuste | OPERACIONAL | — |
| DIGESTVALUE | VARCHAR2(28) | DigestValue da NF-e Autorizada | OPERACIONAL | — |
| SITUACAONFE | NUMBER(1,0) | 1=Autorizada 2=Cancelada 3=Denegada | OPERACIONAL | — |
| SITCONFIRMACAODEST | NUMBER(1,0) | Confirmação Destinatário: | OPERACIONAL | — |
| DATAAUTORIZACAOSEFAZ | DATE | Data e Hora de autorização de uso da NF-e | OPERACIONAL | — |
| VLTOTALNFE | NUMBER(13,2) | Valor total da NF-e | OPERACIONAL | — |
| TIPOEVENTO | NUMBER(6,0) | Código do de evento | OPERACIONAL | — |
| SEQEVENTO | NUMBER(2,0) | Sequencial do evento | OPERACIONAL | — |
| DESCRICAOEVENTO | VARCHAR2(60) | Descrição do Evento | OPERACIONAL | — |
| CORRECAO | VARCHAR2(1000) | Descrição da Correção | OPERACIONAL | — |
| FEZDOWNLOADXML | VARCHAR2(1) | Ralização do download | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(1) | Ambiente NFe. | OPERACIONAL | — |
| NSU | NUMBER(15,0) | Numero de Sequencia Unica. | OPERACIONAL | — |
| JUSTIFICATIVA | VARCHAR2(255) | Justificativa da operação não realizada. | OPERACIONAL | — |
| CODSTATUS | NUMBER(10,0) | Codigo do Status. | OPERACIONAL | — |
| DESCSTATUS | VARCHAR2(255) | Descrição do Status | OPERACIONAL | — |
| NUMEROLOTE | NUMBER(10,0) | Numero de lote | OPERACIONAL | — |
| SITCONFIRMACAODESTANT | NUMBER(1,0) | Situacao de confirmação destinatario Atual. | OPERACIONAL | — |
| IDREMESSA | NUMBER(10,0) | Id de remessa manifestação | OPERACIONAL | — |
| IDREMESSADOWNLOAD | NUMBER(10,0) | Id de remessa download | OPERACIONAL | — |
| CODSTATUSDOWNLOAD | NUMBER(10,0) | Código do Status Download | OPERACIONAL | — |
| DESCSTATUSDOWNLOAD | VARCHAR2(255) | Descrição do Status Download | OPERACIONAL | — |
| MAQUINA | VARCHAR2(64) | Maquina que realizou o evento | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(64) | Programa ou rotina que realizou o evento | OPERACIONAL | — |
| USUARIO | VARCHAR2(30) | Usuário do SO que realizou o evento | OPERACIONAL | — |
| QTDEREPROCDOCE | NUMBER(6,0) | Quantidade vezes que o documento foi reprocessado | OPERACIONAL | — |
| PROTOCOLOEVENTO | VARCHAR2(20) | Protocolo do evento na Sefaz | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
