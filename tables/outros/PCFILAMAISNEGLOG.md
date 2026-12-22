# 📊 Tabela: PCFILAMAISNEGLOG

> **Descrição (Oracle):** Representa as informações de posição do pedido e nota fiscal pela integração com Mais Negócios

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTRETORNODEVNF | TIMESTAMP(6) | Indica a data e hora de confirmação da devolução da NF pela Supplier (Atualizado pela API) | OPERACIONAL | — |
| ID | VARCHAR2(240) | Chave da tabela | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Indica o número do pedido da PCPEDC | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Indica o número da transação de entrada da PCNFENT, para o processo de devolução de mercadoria. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Indica o número da transação da nota fiscal da PCNFSAID | OPERACIONAL | — |
| DTHORAINCLUSAO | TIMESTAMP(6) | Indica a data e hora da inclusão do registro nesta tabela (inclusão pela 316) | OPERACIONAL | — |
| DTHORAENVIOPED | TIMESTAMP(6) | Indica a data e hora de envio da pré autorização de pedido (envio API) | OPERACIONAL | — |
| DTHORARETORNOPED | TIMESTAMP(6) | Indica a data e hora do processamento do retorno do pedido (atualizado pela API) | OPERACIONAL | — |
| APROVADOPED | VARCHAR2(1) | Indica se o pedido foi aprovado ou não pelo Mais Negócios (atualizado pela API) | OPERACIONAL | — |
| DTVALIDADEAPROVPED | DATE | Indica a data de vigência da aprovação do pedido pelo Mais Negócios | OPERACIONAL | — |
| DTHORAENVIONOTA | TIMESTAMP(6) | Indica a data e hora de envio da pré autorização de pedido (atualizado pela API) | OPERACIONAL | — |
| DTHORARETORNONOTA | TIMESTAMP(6) | Indica a data e hora do retorno da antecipação da nota fiscal pelo Mais Negócios (atualizado pela API) | OPERACIONAL | — |
| MOTIVOREJEICAO | VARCHAR2(500) | Indica a descrição retornada do motivo da rejeição do pedido | OPERACIONAL | — |
| IDCREDITTICKET | VARCHAR2(240) | ID(Código) da pré-autorização do pedido pela Supplier | OPERACIONAL | — |
| PERCENTUALMARGEMACRESCIMO | NUMBER(16,3) | Representa o valor de acréscimo no valor total do pedido, no envio da pré-autorização do pedido | OPERACIONAL | — |
| CONCILIACAOANTECIPACAONF | TIMESTAMP(6) | Indica a data e hora que a Conciliação de Antecipação da NF foi executada (Atualizado pela API). | OPERACIONAL | — |
| CODIGOTRANSACAOAPROVACAONF | VARCHAR2(20) | Código de transação de autorização do faturamento gerado pela Supplier para a Nota Fiscal (Atualizado pela API) | OPERACIONAL | — |
| CODAUTORIZACAOPEDIDORETORNONF | VARCHAR2(20) | Código de autorização do PEDIDO de VENDA utilizado pela Supplier no momento da Aprovação da NF | OPERACIONAL | — |
| ERPIDNOTAFISCALMAISNEG | VARCHAR2(20) | ErpId retornado da solicitação do pedido de faturamento | OPERACIONAL | — |
| ERPIDPEDIDOMAISNEG | VARCHAR2(20) | ErpId retornado da solicitação do pedido de venda | OPERACIONAL | — |
| NFAPROVADOSUPPLI | VARCHAR2(1) | Indica se a nota fiscal foi aprovada pela Supplier (Atualizado pela API) | OPERACIONAL | — |
| PEDIDOCANCWINTHOR | VARCHAR2(1) | Identifica que o pedido foi cancelado no Winthor (Atualizado pela rotina 336 ou 329) | OPERACIONAL | — |
| IDINVOICEMAISNEG | VARCHAR2(50) | ID retornado da solicitação do pedido de faturamento (Atualizado pela API) | OPERACIONAL | — |
| CANCELADOWINTHOR | NUMBER(2,0) | Indica os status do processo de cancelamento da NF no winthor, com os valores: 1 - Aguardando SEFAZ, 2 - Aprovado SEFAZ, 3 - Rejeitado SEFAZ | OPERACIONAL | — |
| CANCELADOMAISNEG | VARCHAR2(1) | Retorna o Status de Cancelamento da NF dentro da plataforma da Mais Negócios: 2 - APROVADO, 3 - NEGADO, 4 - REJEITADO | OPERACIONAL | — |
| DTENVIOCANCNF | TIMESTAMP(6) | Indica a data e hora que foi enviado o cancelamento NF para o Mais Negócios (Atualizado pela API) | OPERACIONAL | — |
| DTRETORNOCANCPED | TIMESTAMP(6) | Indica a data e hora de recebimento da integração do cancelamento de Pedido no Mais Negócios (Atualizado pela API) | OPERACIONAL | — |
| IDCREDITTICKETMAISNEG | VARCHAR2(50) | ID retornado da solicitação do pedido de venda. Representa o código de identificação do pedido de venda no mais negócios | OPERACIONAL | — |
| DTHORAENVIOCANCPED | TIMESTAMP(6) | Indica a data e hora de envio da pré autorização de cancelamento do pedido de venda (Atualizado pela API) | OPERACIONAL | — |
| DTCANCELAMENTONF | TIMESTAMP(6) | Indica a data e hora que foi registrado o cancelamento da NF pela rotina 1409, quando o cancelamento foi aprovado pela SEFAZ | OPERACIONAL | — |
| IMPRIMIUDANFESEMBOLETO | VARCHAR2(1) | Indica que no momento da impressão da DANFE pela rotina 1452, ainda não tinha recebido o boleto do mais negócios pela integração | OPERACIONAL | — |
| MOTIVOREJEICAONF | VARCHAR2(255) | Indica a descrição retornada pelo Mais Negócios do motivo da rejeição da NF (Atualizada pela API) | OPERACIONAL | — |
| DTSOLICITACAODEVNF | TIMESTAMP(6) | Indica a data que foi incluída a solicitação de devolução da nota fiscal pela rotina 1303 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
