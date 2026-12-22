# 📊 Tabela: PCDOCFISCAL_WS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ESTADO | VARCHAR2(5) | Unidade Federada Emissão Documento | CHAVE PRIMÁRIA (PK) | [PCDOCFISCAL_ESTADOS](PCDOCFISCAL_ESTADOS.md) |
| AMBIENTE | NUMBER(5,0) | Ambiente de trabalho do DocFiscal | CHAVE PRIMÁRIA (PK) | [PCDOCFISCAL_AMBIENTE](PCDOCFISCAL_AMBIENTE.md) |
| SERVICO | NUMBER(5,0) | Serviço ofertado pelo DocFiscal | CHAVE PRIMÁRIA (PK) | [PCDOCFISCAL_SERVICOS](PCDOCFISCAL_SERVICOS.md) |
| RECEPCAO | VARCHAR2(500) | WS de recepção de documento | OPERACIONAL | — |
| RET_RECEPCAO | VARCHAR2(500) | WS de retorno da recepção | OPERACIONAL | — |
| AUTORIZACAO | VARCHAR2(500) | WS de autorização de documento | OPERACIONAL | — |
| RET_AUTORIZACAO | VARCHAR2(500) | WS de retorno da autorização do documento | OPERACIONAL | — |
| RECEPCAO_EVENTO | VARCHAR2(500) | WS de recepção de eventos de documento | OPERACIONAL | — |
| INUTILIZACAO | VARCHAR2(500) | WS de Inutilização de documento | OPERACIONAL | — |
| CONS_PROTOCOLO | VARCHAR2(500) | WS de consulta de protocolo de documento | OPERACIONAL | — |
| STATUS_SERVICO | VARCHAR2(500) | WS de verificação de status do serviço | OPERACIONAL | — |
| QRCODE | VARCHAR2(500) | Link para geração do QRCODE do documento | OPERACIONAL | — |
| CANCELAMENTO | VARCHAR2(500) | WS para cancelamento de documento | OPERACIONAL | — |
| CONS_CADASTRO | VARCHAR2(500) | WS de consulta cadastro de contribuinte | OPERACIONAL | — |
| DOWNLOAD | VARCHAR2(500) | WS para download de documento | OPERACIONAL | — |
| CONS_DESTINATARIO | VARCHAR2(500) | WS de consulta contribuinte destinatário | OPERACIONAL | — |
| RECEPCAO_SINCRONO | VARCHAR2(500) | WS de recepção síncrono | OPERACIONAL | — |
| CONSULTA_NAO_ENCERRADOS | VARCHAR2(500) | WS para consultar mdfe não encerrados | OPERACIONAL | — |
| RECEPCAO_SIMPLIFICADO | VARCHAR2(500) | WS de recepção simplificado síncrono | OPERACIONAL | — |
| DISTRIBUICAO_DFE | VARCHAR2(500) | WS de distribuição do DFe | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
