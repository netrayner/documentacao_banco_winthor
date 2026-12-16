# 📊 Tabela: PCINT_ENVIO_FATURAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGOINTERNO | VARCHAR2(20) | Número da Nota Fiscal | OPERACIONAL | — |
| NUMPEDIDO | VARCHAR2(20) | Número do Pedido | OPERACIONAL | — |
| CNPJ_DEPOSITANTE | VARCHAR2(20) | CNPJ Depositante | OPERACIONAL | — |
| CNPJ_EMITENTE | VARCHAR2(20) | Saída=CNPJ Depositante / Entrada=CNPJ Fornecedor | OPERACIONAL | — |
| SEQUENCIA | VARCHAR2(20) | Série da Nota Fiscal | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Entrada = E / Saida = S | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Estornar, Cancelar | OPERACIONAL | — |
| ORIGEM | VARCHAR2(1) | Origem Wms ou Corporativo | OPERACIONAL | — |
| MOTIVOCANCELAMENTO | VARCHAR2(100) | Motivo do Estorno/Cancelamento | OPERACIONAL | — |
| CAMPO_C | VARCHAR2(1) | Cancelado (sim ou não) | OPERACIONAL | — |
| IDMOVIMENTO | NUMBER(12,0) | Número da OR nas Entradas/ Saídas IDRomaneio | OPERACIONAL | — |
| IDENFICADORPEDIDO | VARCHAR2(12) | Identificador do Pedido do Packing | OPERACIONAL | — |
| NPALET | VARCHAR2(40) | Numero dos Paletes na Entrega | OPERACIONAL | — |
| SEQ_ENTREGA | NUMBER(20,0) | Seqüência da Entrega | OPERACIONAL | — |
| PAGINAGEOMAPA | VARCHAR2(10) | Setor do Cliente ou Rota do Cliente | OPERACIONAL | — |
| DESCRROMANEIO | VARCHAR2(80) | Descrição do Romaneio de Separação | OPERACIONAL | — |
| PLACA | VARCHAR2(10) | Placa do Veículo | OPERACIONAL | — |
| MOTORISTA | VARCHAR2(80) | Motorista do Veículo | OPERACIONAL | — |
| CNPJ_MOTORISTA | VARCHAR2(20) | CNPJ Motorista | OPERACIONAL | — |
| DATAEMISSAO | DATE | Data Emissão do Pedido | OPERACIONAL | — |
| QTDEVOLUME | NUMBER(12,0) | Qtde de volumes da nota fiscal | OPERACIONAL | — |
| TOTALPESOVOLUME | NUMBER(12,0) | Total do peso dos volumes da nota fiscal | OPERACIONAL | — |
| TOTALCUBAGEMVOLUME | NUMBER(12,0) | Total da cubagem dos volumes da nota fiscal (metros cúbicos) | OPERACIONAL | — |
| CNPJ_DEST | VARCHAR2(20) | CNPJ Destinatario | OPERACIONAL | — |
| DATA | VARCHAR2(20) | Data e Hora de Envio para Faturamento | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Determina se o status da linha de registro, podendo o status definir se houve integração, se houve erro na tentativa de integração ou se está aguardando integração. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Observação a ser gravada quando a integração resultar em erro. | OPERACIONAL | — |
| IDENTIFICADOR | VARCHAR2(60) | Identificador interno do registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
