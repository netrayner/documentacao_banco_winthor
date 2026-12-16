# 📊 Tabela: PCSUPPLIRETSOLICITACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| BAIRRO | VARCHAR2(100) | Bairro do cliente | OPERACIONAL | — |
| CEP | VARCHAR2(8) | CEP do cliente | OPERACIONAL | — |
| CHAVEACESSONF | VARCHAR2(50) | Chave de acesso da Nota Fiscal | OPERACIONAL | — |
| CIDADE | VARCHAR2(20) | Cidade do cliente | OPERACIONAL | — |
| CNPJCPF | VARCHAR2(14) | CNPJ/CPF do cliente | OPERACIONAL | — |
| CODIGOAUTORIZACAO | VARCHAR2(14) | Código de autorização | OPERACIONAL | — |
| CODIGOEMPRESA | VARCHAR2(2) | Código da empresa | OPERACIONAL | — |
| COMPLEMENTO | VARCHAR2(15) | Complemento do endereço | OPERACIONAL | — |
| CONDICAOFINANCIAMENTO | VARCHAR2(9) | Condição de financiamento | OPERACIONAL | — |
| DATAFATURAMENTOPARCEIRO | DATE | Data de faturamento no cliente | OPERACIONAL | — |
| DATARETORNO | DATE | Data de retorno do arquivo | OPERACIONAL | — |
| DDD | VARCHAR2(3) | DDD do telefone do cliente | OPERACIONAL | — |
| DDDCELULAR | VARCHAR2(3) | DDD do celular do cliente | OPERACIONAL | — |
| DIASPRORROGACAO | NUMBER(22,0) | Dias de prorrogação | OPERACIONAL | — |
| EMAIL | VARCHAR2(50) | Email do cliente | OPERACIONAL | — |
| ID | NUMBER(22,0) | Chave da tabela | CHAVE PRIMÁRIA (PK) | — |
| MOTIVORETORNO | VARCHAR2(3) | Motivo do retorno do arquivo | OPERACIONAL | — |
| NOMEFANTASIA | VARCHAR2(25) | Nome fantasia do cliente | OPERACIONAL | — |
| NOSSONUMEROIMPRESSOBOLETO | VARCHAR2(14) | Nosso número do boleto | OPERACIONAL | — |
| NOVADATAVENCIMENTO | DATE | Nova data de vencimento | OPERACIONAL | — |
| NUMERO | VARCHAR2(5) | Número do endereço do cliente | OPERACIONAL | — |
| NUMEROCELULAR | VARCHAR2(8) | Número do celular do cliente | OPERACIONAL | — |
| NUMEROPARCELAPRORROGADA | NUMBER(22,0) | Número da parcela prorrogada | OPERACIONAL | — |
| NUMEROTRANSACAO | VARCHAR2(14) | Número da transação | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(100) | Observação | OPERACIONAL | — |
| ORIGEMALTERACAOCADASTRAL | NUMBER(1,0) | Podendo ser 0-Parceiro 1-Central de Atendimento Suppliercard | OPERACIONAL | — |
| QUANTIDADEPARCELAS | NUMBER(2,0) | Quantidade de parcelas | OPERACIONAL | — |
| RAZAOSOCIAL | VARCHAR2(40) | Razão social do cliente | OPERACIONAL | — |
| RETORNO | VARCHAR2(30) | Podendo ser 01-Atendida, 02-Encaminhada e 03-Rejeitada | OPERACIONAL | — |
| RUA | VARCHAR2(40) | Rua do cliente | OPERACIONAL | — |
| TELEFONE | VARCHAR2(15) | Telefone comercial do cliente | OPERACIONAL | — |
| TIPOCLIENTE | VARCHAR2(5) | Chave estrangeira da tabela PCSUPPLITIPOCLIENTE | OPERACIONAL | — |
| TIPOREQUISICAO | VARCHAR2(2) | Tipo de requisição do arquivo | OPERACIONAL | — |
| TIPORETORNO | VARCHAR2(2) | Podendo ser 02-Retorno de concessão de cartão e 03-Retorno de alteração de limites | OPERACIONAL | — |
| UF | VARCHAR2(2) | UF do cliente | OPERACIONAL | — |
| VALORFINANCIADO | NUMBER(16,4) | Valor financiado | OPERACIONAL | — |
| VALORLANCAMENTO | NUMBER(16,4) | Valor do lançamento | OPERACIONAL | — |
| VALORPAGOCLIENTE | NUMBER(16,4) | Valor pago pelo cliente | OPERACIONAL | — |
| VALORPARCELA | NUMBER(16,4) | Valor da parcela | OPERACIONAL | — |
| VALORSALDOEMABERTO | NUMBER(16,4) | Valor do saldo em aberto | OPERACIONAL | — |
| VALORTARIFA | NUMBER(16,4) | Valor da tarifa | OPERACIONAL | — |
| VENCIMENTOPRIMEIRAPARCELA | DATE | Data de vencimento da primeira parcela | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
