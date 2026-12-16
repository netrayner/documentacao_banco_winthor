# 📊 Tabela: PCINT_ENVIO_FATURAMENTODET

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGOINTERNO | VARCHAR2(20) | Número da Nota Fiscal | OPERACIONAL | — |
| NUMPEDIDO | VARCHAR2(20) | Número do Pedido | OPERACIONAL | — |
| CNPJ_DEPOSITANTE | VARCHAR2(20) | CNPJ Depositante | OPERACIONAL | — |
| CNPJ_EMITENTE | VARCHAR2(20) | Saída=CNPJ Depositante / Entrada=CNPJ Fornecedor | OPERACIONAL | — |
| SEQUENCIA | VARCHAR2(20) | Série da Nota Fiscal | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Entrada = E / Saida = S | OPERACIONAL | — |
| IDSEQ | NUMBER(12,0) | Sequencia do Item (Ordem de impressão dos itens) | OPERACIONAL | — |
| BARRA | VARCHAR2(20) | Código de Barras do Produto | OPERACIONAL | — |
| QTDE | NUMBER(12,0) | Quantidade | OPERACIONAL | — |
| QTDEATENDIDA | NUMBER(12,0) | Quantidade Atendida para este Item na Liberação para Roteirização. | OPERACIONAL | — |
| IDENFICADORPEDIDO | VARCHAR2(12) | Identificador do Pedido do Packing | OPERACIONAL | — |
| CODIGOPRODUTO | VARCHAR2(20) | Código do Produto - Sistema Corporativo | OPERACIONAL | — |
| NUMSERIE | VARCHAR2(20) | Para informar qual foi o número de série separado. | OPERACIONAL | — |
| QTDECORTEFISICO | NUMBER(20,0) | Indica a quantidade que foi reportado falta do item da nota durante a separação | OPERACIONAL | — |
| VOLUMES | VARCHAR2(200) | Indica em qual ou em quais volumes está o produto da nota fiscal | OPERACIONAL | — |
| NUMEROLOTE | VARCHAR2(20) | Identificador do lote do produto | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Determina se o status da linha de registro, podendo o status definir se houve integração, se houve erro na tentativa de integração ou se está aguardando integração. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Observação a ser gravada quando a integração resultar em erro. | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade do lote | OPERACIONAL | — |
| DTFABRICACAO | DATE | Data de fabricação do lote | OPERACIONAL | — |
| IDENTIFICADOR | VARCHAR2(60) | Identificador interno do registro | OPERACIONAL | — |
| QTAVARIA | NUMBER(22,6) | Quantidade de item avariado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
