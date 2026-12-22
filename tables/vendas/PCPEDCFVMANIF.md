# 📊 Tabela: PCPEDCFVMANIF

> **Descrição (Oracle):** Tabela de Cabeçalho da nota fiscal de manifesto (Força de Vendas)

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CGCENT | VARCHAR2(18) | CPF/CNPJ do Cliente. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do RCA. | CHAVE PRIMÁRIA (PK) | — |
| DTINCLUSAO | DATE | Data de Inclusão do Pedido. | OPERACIONAL | — |
| NUMPEDRCA | NUMBER(10,0) | Numero do Pedido RCA. | CHAVE PRIMÁRIA (PK) | — |
| OBSERVACAO | VARCHAR2(100) | Observações sobre o pedido. | OPERACIONAL | — |
| CLIENTE | VARCHAR2(60) | Razão Social do Cliente. | OPERACIONAL | — |
| ENDERECO | VARCHAR2(40) | Endereço de entrega. | OPERACIONAL | — |
| BAIRRO | VARCHAR2(40) | Bairro de entrega. | OPERACIONAL | — |
| MUNICIPIO | VARCHAR2(15) | Município de entrega. | OPERACIONAL | — |
| CEP | VARCHAR2(9) | Cep. | OPERACIONAL | — |
| TELEFONE | VARCHAR2(13) | Telefone de Contato. | OPERACIONAL | — |
| IEENT | VARCHAR2(15) | Inscrição estadual. | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código de cobrança. | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código plano de pagamento. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código de Filial. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Numero da nota fiscal. | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Série da nota fiscal. | OPERACIONAL | — |
| ESTADO | VARCHAR2(3) | Estado. | OPERACIONAL | — |
| NUMCARMANIF | NUMBER(8,0) | Número do carregamento da Nota Mãe (Nota fiscal emitida pelo Winthor).. | OPERACIONAL | — |
| CANCELADA | VARCHAR2(1) | Informação sobre cancelamento. | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(4000) | Observações do processamento. Este campo será alimentado pela PC Sistemas com críticas sobre a importação deste registro. | OPERACIONAL | — |
| IMPORTADO | NUMBER(1,0) | Se pedido foi importado ou não. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Codigo do cliente que será usado em conjunto com o campo cnpj para identificar o cliente no caso de ter no cadastro mais de um cliente com mesmo cnpj | OPERACIONAL | — |
| DATA | DATE | Data de emissão do pedido TV14 | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de Alteração no registro | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numero da transação | OPERACIONAL | — |
| SITUACAONFE | NUMBER(10,0) | Situação da Nfe | OPERACIONAL | — |
| GERARNFE | VARCHAR2(1) | Flag para infomrar se vai ou gerar a NFE | OPERACIONAL | — |
| RETORNO | NUMBER(4,0) | Informa se o registro foi alterado. | OPERACIONAL | — |
| POSICAO_ATUAL | VARCHAR2(1) | Informa posição atual do pedido. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Informa numped gerado pela package. | OPERACIONAL | — |
| VLENTRADA | NUMBER(16,3) | Valor de entrada. | OPERACIONAL | — |
| TURNOENTREGA | VARCHAR2(5) | Turno de entrega do pedido | OPERACIONAL | — |
| DTABERTURAPEDPALM | DATE | Data de Abertura do pedido. | OPERACIONAL | — |
| DTFECHAMENTOPEDPALM | DATE | Data de Fechamento do pedido. | OPERACIONAL | — |
| TIPOEMISSAO | VARCHAR2(1) | Tipo de emissão | OPERACIONAL | — |
| CONTINGENCIATV14 | VARCHAR2(1) | Indica contingência | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(45) | Chave NFE | OPERACIONAL | — |
| NUMPEDTV14 | NUMBER(10,0) | Número do pedido original que gerou a bonificação | OPERACIONAL | — |
| CODCLIRECEBEDOR | NUMBER(6,0) | Código do cliente recebedor. | OPERACIONAL | — |
| JUSTIFICATIVACONTIGENCIA | VARCHAR2(256) | Informa para a Sefaz o motivo da não emissão da NFE em modo normal. | OPERACIONAL | — |
| DTAHORAENTRADACONTIGENCIA | DATE | Data que o força de vendas precisou emitir a DANFE em contingência. | OPERACIONAL | — |
| GERARBOLETOAUTOVENDAMANIF | VARCHAR2(1) | Flag que indica se irá gerar boleto | OPERACIONAL | — |
| NUMFORMULARIO | NUMBER(10,0) | Número do formulário da nota fiscal | OPERACIONAL | — |
| NUMSELO | VARCHAR2(20) | Número do Selo da Sefaz | OPERACIONAL | — |
| CODBANCOCM | NUMBER(4,0) | Código do banco da CM. | OPERACIONAL | — |
| VLOUTROS | NUMBER(18,6) | Valor de outras despesas | OPERACIONAL | — |
| UIDREGISTRO | NUMBER(10,0) | Id único do registro de assinatura | OPERACIONAL | — |
| IDPARCEIRO | VARCHAR2(15) | Id do parceiro da assinatura do registro | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(100) | Assinatura do registro | OPERACIONAL | — |
| GERABRINDE | VARCHAR2(1) | Indica se o pedido de venda irá passar pelas validações para gerar ou não um brinde | OPERACIONAL | — |
| DADOSPED | CLOB | Sem descrição | OPERACIONAL | — |
| ENVIADONV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| IDPEDIDONV | NUMBER | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
