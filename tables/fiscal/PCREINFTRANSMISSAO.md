# 📊 Tabela: PCREINFTRANSMISSAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| GRUPOID | NUMBER(8,0) | Grupo identificador | OPERACIONAL | — |
| MES | NUMBER(8,0) | Mês de referência | OPERACIONAL | — |
| ANO | NUMBER(8,0) | Ano de referência | OPERACIONAL | — |
| DATAHORA | DATE | Data e hora | OPERACIONAL | — |
| EVENTO | VARCHAR2(6) | Evento | OPERACIONAL | — |
| IDREGEVENTO | NUMBER(8,0) | Identificador do registro evento | OPERACIONAL | — |
| STATUS | CHAR(2) | EC=erro comunicacao, ER=erro resposta da Receita, EN=enviado, EX=excluido | OPERACIONAL | — |
| MSGERRO | VARCHAR2(4000) | Mensagem de erro de retorno | OPERACIONAL | — |
| RECIBOENTREGA | VARCHAR2(100) | Numero do recibo de entrega | OPERACIONAL | — |
| TIPOTRANSMISSAO | VARCHAR2(50) | Tipo de transmissão | OPERACIONAL | — |
| PERIODOAPURACAO | VARCHAR2(10) | Período usado na transmissão. Pode ser AAAA-MM-DD p/ R-3010 E AAAA-MM p/ os outros eventos. Não pode ser maior que o ano/mês corrente. Use os campos Mes e Ano nos selects. | OPERACIONAL | — |
| NOMEXMLENVIO | VARCHAR2(1000) | Nome do arquivo xml de envio | OPERACIONAL | — |
| NOMEXMLRETORNO | VARCHAR2(1000) | Nome do arquivo xml de retorno | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| ID_XML | VARCHAR2(100) | Id do XML de envio | OPERACIONAL | — |
| PROTOCOLOENVIO | VARCHAR2(100) | Número do protocolo de envio modo assíncrono | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
