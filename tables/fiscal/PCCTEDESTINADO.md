# 📊 Tabela: PCCTEDESTINADO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código sequencial da tabela | CHAVE PRIMÁRIA (PK) | — |
| DATARECEBDOCUMENTO | DATE | Data de recebimento do documento | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| NSU | NUMBER(15,0) | Numero sequencial único do CTe | OPERACIONAL | — |
| NUMEROLOTE | NUMBER(10,0) | Número do lote | OPERACIONAL | — |
| CHAVECTE | VARCHAR2(44) | Chave do CTe | OPERACIONAL | — |
| DATAEMISSAO | DATE | Data de emissão | OPERACIONAL | — |
| DATAAUTORIZACAOSEFAZ | DATE | Data de autorização na Sefaz | OPERACIONAL | — |
| DATAENTRADA | DATE | Data de entrada do CTe | OPERACIONAL | — |
| VLTOTALCTE | NUMBER(13,2) | Valor total do CTe | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(1) | Ambiente do CTe | OPERACIONAL | — |
| UFEMITENTE | VARCHAR2(2) | UF do emitente do CTe | OPERACIONAL | — |
| CNPJCPFEMITENTE | VARCHAR2(18) | CNPJ/CPF do emitente | OPERACIONAL | — |
| IEEMITENTE | VARCHAR2(14) | IE do emitente do CTe | OPERACIONAL | — |
| NOMEEMITENTE | VARCHAR2(60) | Nome do emitente do CTe | OPERACIONAL | — |
| CNPJCPFREMETENTE | VARCHAR2(18) | CNPJ/CPF do Remetente do CTe | OPERACIONAL | — |
| IEREMETENTE | VARCHAR2(14) | IE do remetente do CTe | OPERACIONAL | — |
| NOMEREMETENTE | VARCHAR2(60) | Nome do remetente do CTe | OPERACIONAL | — |
| CNPJCPFEXPEDIDOR | VARCHAR2(18) | CNPJ/CPF do expedidor do CTe | OPERACIONAL | — |
| IEEXPEDIDOR | VARCHAR2(14) | IE do expedidor do CTe | OPERACIONAL | — |
| NOMEEXPEDIDOR | VARCHAR2(60) | Nome do expedidor do CTe | OPERACIONAL | — |
| CNPJCPFRECEBEDOR | VARCHAR2(18) | CNPJ/CPF do recebedor do CTe | OPERACIONAL | — |
| IERECEBEDOR | VARCHAR2(14) | IE do recebedor do CTe | OPERACIONAL | — |
| NOMEERECEBEDOR | VARCHAR2(60) | Nome do recebedor do CTe | OPERACIONAL | — |
| CNPJCPFDESTINATARIO | VARCHAR2(18) | CNPJ/CPF do destinatário do CTe | OPERACIONAL | — |
| IEDESTINATARIO | VARCHAR2(14) | IE do destinatário do CTe | OPERACIONAL | — |
| NOMEDESTINATARIO | VARCHAR2(60) | Nome do destinatário do CTe | OPERACIONAL | — |
| CNPJCPFTOMADOROUTRO | VARCHAR2(18) | CNPJ/CPF do tomador outro do CTe | OPERACIONAL | — |
| IETOMADOROUTRO | VARCHAR2(14) | IE do tomador outro do CTe | OPERACIONAL | — |
| NOMETOMADOROUTRO | VARCHAR2(60) | Nome do tomador outro do CTe | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
