# 📊 Tabela: PCORCAVENDAPREST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCOB | VARCHAR2(4) | Código de cobranaça | OPERACIONAL | — |
| NUMORCA | NUMBER(10,0) | Número do orçamento | CHAVE PRIMÁRIA (PK) | — |
| DTPAGAMENTO | DATE | Data de pagamento | CHAVE PRIMÁRIA (PK) | — |
| CARTAO | VARCHAR2(30) | Número do cartão de crédito / débito | OPERACIONAL | — |
| CAPTURA | VARCHAR2(10) | Captura | OPERACIONAL | — |
| CODAUTORIZACAO | VARCHAR2(20) | Código de autorização a operadora de cartão | OPERACIONAL | — |
| CODPRODUTOMATRIZ | VARCHAR2(10) | Código do produto junto a operadora - Matriz | OPERACIONAL | — |
| CODPRODUTOSECUNDARIO | VARCHAR2(10) | Código do produto junto a operadora - Secundário | OPERACIONAL | — |
| CODRESPOSTA | VARCHAR2(10) | Codigo da reposta da operadora de cartão | OPERACIONAL | — |
| COMPROVANTECLIENTE | CLOB | Comprovante do cliente | OPERACIONAL | — |
| COMPROVANTEVENDEDOR | CLOB | Comprovante do vendedor | OPERACIONAL | — |
| DTREQUISICAO | DATE | Data de requisicão de pagamento junto a operadora do cartão | OPERACIONAL | — |
| DTSERVIDOR | DATE | Data do servidor da operadora de cartão | OPERACIONAL | — |
| ESTACQUIRER | VARCHAR2(30) | Estabelecimento Acquirer | OPERACIONAL | — |
| ESTVENDA | VARCHAR2(30) | Estabelecimento venda | OPERACIONAL | — |
| FLUXO | VARCHAR2(10) | Descrição do Fluxo | OPERACIONAL | — |
| IDAPLICACAO | VARCHAR2(30) | ID do aplicativo da operadora | OPERACIONAL | — |
| IDTRANSACAO | VARCHAR2(10) | ID da transação de pagamento com a operadora | OPERACIONAL | — |
| NSU | VARCHAR2(20) | NSU da operação | OPERACIONAL | — |
| CODAID | VARCHAR2(30) | Codigo AID | OPERACIONAL | — |
| PARCELAS | NUMBER(4,0) | Quantidade parcelas | OPERACIONAL | — |
| REFERENCIA | VARCHAR2(30) | Referências | OPERACIONAL | — |
| RETORNOAPLICACAO | VARCHAR2(30) | Retorno do aplicativo | OPERACIONAL | — |
| TIPOTRANSACAO | VARCHAR2(1) | Tipo de transação realizada | OPERACIONAL | — |
| VALOR | NUMBER(22,6) | Valor do pagamento realizado | OPERACIONAL | — |
| VERSAOAPPFINANCEIRA | VARCHAR2(30) | Versão do aplicativo da operadora do cartão | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | E-mail do cliente | OPERACIONAL | — |
| NOMEBANDEIRA | VARCHAR2(30) | Nome da bandeira | OPERACIONAL | — |
| NOMEPRODUTOMATRIZ | VARCHAR2(30) | Nome do produto junto a operadora - Matriz | OPERACIONAL | — |
| NOMEPRODUTOSECUNDARIO | VARCHAR2(30) | Nome do produto junto a operadora - Secundário | OPERACIONAL | — |
| DTENVIOSERVCARGA | DATE | Data de envio para o servidor de carga | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(200) | Observação adicionada a pagamento de ficha/mesa | OPERACIONAL | — |
| HUBNUMCAIXAPADRAO | NUMBER(4,0) | Caixa padrão para Pagamento Digital | OPERACIONAL | — |
| CARTEIRADIGITAL | VARCHAR2(1) | Carteira Digital | OPERACIONAL | — |
| NOMECARTEIRADIGITAL | VARCHAR2(50) | Nome da Carteira Digital | OPERACIONAL | — |
| NSUPAGDIGITAL | VARCHAR2(50) | NSU transação | OPERACIONAL | — |
| NUMTRANSPAGDIGITAL | VARCHAR2(50) | Número identificador da transação | OPERACIONAL | — |
| PROCESSADORTRANSPAGDIGITAL | VARCHAR2(50) | ID de processamento da transação | OPERACIONAL | — |
| CNPJPAG | NUMBER(14,0) | CNPJ do estabelecimento onde o pagamento foi processado/transacionado/recebido quando a emissão do documento fiscal ocorrer em estabelecimento distinto. | OPERACIONAL | — |
| UFPAG | VARCHAR2(2) | UF do CNPJ do estabelecimento onde o pagamento foi processado/transacionado/recebido. | OPERACIONAL | — |
| CNPJRECEB | VARCHAR2(14) | CNPJ do beneficiário do pagamento | OPERACIONAL | — |
| IDTERMPAG | VARCHAR2(40) | Terminal em que foi realizado o pagamento | OPERACIONAL | — |
| NUMTRANSPAGADIANTADO | NUMBER(10,0) | CAMPO QUE IDENTIFICA COM QUAL TRANSAÇÃO DE PAGTO ADIANTADO ESSE PAGAMENTO ESTÁ VINCULADO | OPERACIONAL | — |
| CODCREDITO | NUMBER(10,0) | CAMPO QUE IDENTIFICA COM QUAL CRÉDITO DE CLIENTE ESSE PAGAMENTO ESTÁ VINCULADO | OPERACIONAL | — |
| CODCLI | NUMBER(9,0) | CAMPO QUE IDENTIFICA COM QUAL CLIENTE ESSE PAGAMENTO ESTÁ VINCULADO | OPERACIONAL | — |
| COBANTECIPADA | VARCHAR2(1) | CAMPO QUE IDENTIFICA SE A COBRANÇA É DO TIPO PAGAMENTO ANTECIPADO | OPERACIONAL | — |
| QUITAPCPREST | VARCHAR2(1) | CAMPO QUE IDENTIFICA SE A PCPREST DEVERÁ SER QUITADA NO ATO DO FATURAMENTO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
