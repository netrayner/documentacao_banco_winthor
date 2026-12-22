# 📊 Tabela: PCINT_PEDIDODET

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGOINTERNO | VARCHAR2(20) | Número da Nota Fiscal | OPERACIONAL | — |
| NUMPEDIDO | VARCHAR2(20) | Número do Pedido | OPERACIONAL | — |
| CNPJ_DEPOSITANTE | VARCHAR2(20) | CNPJ Depositante | OPERACIONAL | — |
| CNPJ_EMITENTE | VARCHAR2(20) | Saída=CNPJ Depositante / Entrada=CNPJ Fornecedor | OPERACIONAL | — |
| SERIE | VARCHAR2(20) | Série da Nota Fiscal | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Entrada = E / Saida = S | OPERACIONAL | — |
| IDSEQ | NUMBER(12,0) | Sequencia do Item (Ordem de impressão dos itens) | OPERACIONAL | — |
| CODIGOINDUSTRIA | VARCHAR2(20) | Código Interno do Produto - Depositante | OPERACIONAL | — |
| DESCR_PROD | VARCHAR2(80) | Descrição do Produto | OPERACIONAL | — |
| BARRA | VARCHAR2(20) | Código de Barras do Produto | OPERACIONAL | — |
| CLASSIFICACAOFISCAL | VARCHAR2(5) | Classificação Fiscal do Produto | OPERACIONAL | — |
| ST | VARCHAR2(2) | Situação Tributária | OPERACIONAL | — |
| QTDE | NUMBER(12,0) | Quantidade | OPERACIONAL | — |
| VLRUNIT | NUMBER(12,0) | Valor Unitário Liquido | OPERACIONAL | — |
| VLRTOTAL | NUMBER(12,0) | Valor Total Bruto | OPERACIONAL | — |
| ALIQICMS | NUMBER(6,0) | Aliquota ICMS | OPERACIONAL | — |
| ALIQIPI | NUMBER(6,0) | Aliquota IPI | OPERACIONAL | — |
| IPI | NUMBER(12,0) | IPI | OPERACIONAL | — |
| VLRDESC | NUMBER(12,0) | Valor do Desconto por Item | OPERACIONAL | — |
| PORCDESCONTO | NUMBER(6,0) | Desconto - % | OPERACIONAL | — |
| DESCONTO | NUMBER(12,0) | Valor Total do Desconto | OPERACIONAL | — |
| TOTALLIQUIDO | NUMBER(12,0) | Valor Total Líquido | OPERACIONAL | — |
| TIPOPRODUTO | VARCHAR2(1) | Produto = P / Serviço = S | OPERACIONAL | — |
| QTDEATENDIDA | NUMBER(12,0) | Quantidade Atendida para este Item Caso haja corte o valor retornado será ZERO | OPERACIONAL | — |
| IDNOTAFISCAL | NUMBER(12,0) | Identificado da Notafiscal - Corporativo | OPERACIONAL | — |
| NUMSERIE | VARCHAR2(20) | Para saída de um produto com número de série especifico, deve ser informado o número. | OPERACIONAL | — |
| TIPOMATERIAL | NUMBER(12,0) | Identifica o tipo do produto : Lote, patrimonio, etc | OPERACIONAL | — |
| ST_3 | VARCHAR2(3) | Situação Tributária com 3 dígitos | OPERACIONAL | — |
| NUMEROLOTE | VARCHAR2(20) | Identificador do lote do produto | OPERACIONAL | — |
| STATUS | VARCHAR2(2) | Determina se o status da linha de registro, podendo o status definir se houve integração, se houve erro na tentativa de integração ou se está aguardando integração. | OPERACIONAL | — |
| CANCELAMENTO | VARCHAR2(1) | Determina se o pedido foi cancelado no WinThor | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Observação a ser gravada quando a integração resultar em erro. | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade do lote | OPERACIONAL | — |
| DTFABRICACAO | DATE | Data de fabricação do lote | OPERACIONAL | — |
| IDENTIFICADOR | VARCHAR2(60) | Identificador interno do registro | OPERACIONAL | — |
| DTINICIOPROMOLOTE | DATE | Data de inicio da promoção do lote | OPERACIONAL | — |
| DTFINALPROMOLOTE | DATE | Data de final da promoção do lote | OPERACIONAL | — |
| QTAVARIA | NUMBER(22,6) | Quantidade de item avariado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
