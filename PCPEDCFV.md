# 📊 Tabela: PCPEDCFV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IMPORTADO | NUMBER(1,0) | Sem descrição | OPERACIONAL | — |
| NUMPEDRCA | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CGCCLI | VARCHAR2(18) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DTABERTURAPEDPALM | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DTFECHAMENTOPEDPALM | DATE | Sem descrição | OPERACIONAL | — |
| NUMPEDCLI | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| DTENTREGA | DATE | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| VLFRETE | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CONDVENDA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| OBS1 | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| OBS2 | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| OBSENTREGA1 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| OBSENTREGA2 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| OBSENTREGA3 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| OBSENTREGA4 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| FRETEDESPACHO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| FRETEREDESPACHO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODFORNECFRETE | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| PRAZO1 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO2 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO3 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO4 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO5 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO6 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO7 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO8 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO9 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO10 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO11 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO12 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMPEDCOMP | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| RETORNO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| POSICAO_ATUAL | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| SALDOATUALRCA | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| DTINCLUSAO | DATE | Grava Data e Hora da Última Importação. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido gravado na pcpedc. Será retornado pela package | OPERACIONAL | — |
| NUMPEDORIGEM | NUMBER(10,0) | Indica se o pedido é complementar. | OPERACIONAL | — |
| CODCLINF | NUMBER(6,0) | Neste campo será inserido o código do cliente para gravação nos dados fiscais/impressão de cupons e notas fiscais. | OPERACIONAL | — |
| TIPODOCUMENTO | VARCHAR2(1) | Este campo pode ser: C - cupom fiscal, N - Nota Fiscal, A - ambos. Determina como o pedido poderá ser faturado. | OPERACIONAL | — |
| CONTAORDEM | VARCHAR2(1) | Este campo determina se a Integradora validará o processo de Conta Ordem da Venda Futura | OPERACIONAL | — |
| CODCLITV8 | NUMBER(6,0) | Código do cliente que será usado para o pedido TV8 | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Codigo do cliente que será usado em conjunto com o campo cnpj para identificar o cliente no caso de ter no cadastro mais de um cliente com mesmo cnpj | OPERACIONAL | — |
| CODPLPAGETICO | NUMBER(4,0) | Plano de pagamento para medicamentos eticos | OPERACIONAL | — |
| CODPLPAGGENERICO | NUMBER(4,0) | Plano de pagamento para medicamentos genericos | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | É gravado por uma trigger quando o pedido é montado. | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de Alteração no registro | OPERACIONAL | — |
| TIPOPRIORIDADEENTREGA | VARCHAR2(1) | Tipo de Prioridade de entrega | OPERACIONAL | — |
| TIPOFV | VARCHAR2(2) | Tipo de Força de Vendas | OPERACIONAL | — |
| CODMOTIVONAOATEND | NUMBER(3,0) | Código do Motivo de Não Atendimento | OPERACIONAL | — |
| LOCALDESEMBARACO | VARCHAR2(30) | Local Desembaraço | OPERACIONAL | — |
| UFDESEMBARACO | VARCHAR2(2) | UF Desembaraço | OPERACIONAL | — |
| GEROUBRINDE | VARCHAR2(1) | Informa se o pedido gerou brinde | OPERACIONAL | — |
| ATENDIDO | VARCHAR2(1) | Informa se o pedido foi atendido Total ou Parcial | OPERACIONAL | — |
| PERCDESCABATIMENTO | NUMBER(18,6) | Per centual de abatimento | OPERACIONAL | — |
| NUMPEDTV1 | NUMBER(10,0) | Número do pedido TV1 | OPERACIONAL | — |
| CODROTA | NUMBER(3,0) | Codigo da Rota | OPERACIONAL | — |
| CUSTOBONIFICACAO | VARCHAR2(1) | Tipo de custo da bonificacao | OPERACIONAL | — |
| CODFORNECBONIFIC | NUMBER(6,0) | Codigo do fornecedor da bonificacao | OPERACIONAL | — |
| CODBNF | NUMBER(4,0) | codigo da bonificacao | OPERACIONAL | — |
| AGRUPAMENTO | VARCHAR2(1) | Informa de pedido será agrupado ou não | OPERACIONAL | — |
| TURNOENTREGA | VARCHAR2(5) | Turno de entrega do pedido | OPERACIONAL | — |
| CODENDENT | NUMBER(6,0) | Código do Endereço de entrega | OPERACIONAL | — |
| VLENTRADA | NUMBER(16,3) | Valor de entrada. | OPERACIONAL | — |
| ORCAMENTO | VARCHAR2(1) | Indica se é orçamento. | OPERACIONAL | — |
| NUMPEDVANXML | VARCHAR2(20) | Num. Pedido VAN para gravar no XML da NF-e. | OPERACIONAL | — |
| CODENDENTCLI | NUMBER(6,0) | Código de endereço do cliente. | OPERACIONAL | — |
| PVENDASEMIMPOSTO | VARCHAR2(1) | Indica se preço enviado está sem imposto. | OPERACIONAL | — |
| CODCLIRECEBEDOR | NUMBER(6,0) | Codigo do cliente recebedor. | OPERACIONAL | — |
| VLDESCABATIMENTO | NUMBER(18,6) | Valor de desconto de abatimento. | OPERACIONAL | — |
| NUMREGIAOBROKER | NUMBER(4,0) | Número da região utilizada para esta venda. | OPERACIONAL | — |
| CODUSUR2 | NUMBER(4,0) | Codigo do rca profissional 2 | OPERACIONAL | — |
| CODUSUR3 | NUMBER(4,0) | Codigo do rca profissional 3 | OPERACIONAL | — |
| CODUSUR4 | NUMBER(4,0) | Codigo do rca profissional 4 | OPERACIONAL | — |
| VERSAOPKG | VARCHAR2(20) | Versão da Package que Processou o Pedido | OPERACIONAL | — |
| VENDAASSISTIDA | VARCHAR2(1) | Campo indica se o pedido é referênte a uma venda assisitda. (Processo utilizado por BH) | OPERACIONAL | — |
| GERARDADOSNFPAULISTA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PRECOCOMPARTILHA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| UIDREGISTRO | NUMBER(10,0) | Id único do registro de assinatura | OPERACIONAL | — |
| IDPARCEIRO | VARCHAR2(15) | Id do parceiro da assinatura do registro | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(100) | Assinatura do registro | OPERACIONAL | — |
| VENDATRIANGULAR | VARCHAR2(1) | Define se a venda é venda triangular | OPERACIONAL | — |
| CONDFINANC | VARCHAR2(9) | Condição de financiamento suppliercard. | OPERACIONAL | — |
| PLANOSUPPLI | NUMBER(2,0) | Plano de quantidade de parcelas suppliercard. | OPERACIONAL | — |
| PAGCHEQUEMORADIA | VARCHAR2(1) | Define se o cliente faz pagamento usando cheque moradia | OPERACIONAL | — |
| CODBREX | NUMBER(6,0) | Código da campanha de brinde | OPERACIONAL | — |
| CODEMITENTE | NUMBER(10,0) | Matrícula do usuário que digitou o pedido no força de vendas | OPERACIONAL | — |
| INTEGRADORA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| GERABRINDE | VARCHAR2(1) | Indica se o pedido de venda irá passar pelas validações para gerar ou não um brinde | OPERACIONAL | — |
| APLICARPERREDCOMISS | VARCHAR2(1) | Percentual de redução comissão. | OPERACIONAL | — |
| DESCINTERMEDIADOR | VARCHAR2(60) | Razão Social do marketplace ou e-commerce | OPERACIONAL | — |
| CNPJINTERMEDIADOR | VARCHAR2(20) | CNPJ do marketplace ou e-commerce | OPERACIONAL | — |
| OPERVENDAEXPINDIRETA | VARCHAR2(1) | Indica que é uma venda para exportação indireta | OPERACIONAL | — |
| DADOSPED | CLOB | Sem descrição | OPERACIONAL | — |
| ENVIADONV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| IDPEDIDONV | NUMBER | Sem descrição | OPERACIONAL | — |
| PRECOFVSEMFIGURAEXC | VARCHAR2(1) | Define se o preço de venda vindo do FV esta considerando a Figura de exceção | OPERACIONAL | — |
| GERACP | VARCHAR2(1) | Indica se o pedido de transferencia de mercadoria gera contas a pagar | OPERACIONAL | — |
| IDFV | VARCHAR2(60) | Campo que identifica o pedido do força de vendas | OPERACIONAL | — |
| NUMPEDENTFUT | NUMBER(10,0) | Numero do pedido TV7 que o pedido TV8 pertence | OPERACIONAL | — |
| PERMITIRFILIALNFNULA | VARCHAR2(1) | Igualar a Filial à Filial NF e priorizar a tabela de preços da rotina 3314 | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(16,3) | Valor de outras despesas | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
