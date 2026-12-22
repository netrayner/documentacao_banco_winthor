# 📊 Tabela: PCECOMMERCEUNILEVER

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial que trabalha com o E-Commerce | CHAVE PRIMÁRIA (PK) | — |
| HOMOLOGACAO | VARCHAR2(1) | Define se o sistema irá rodar em homologação ou produção | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matricula do usuário responsável pela inserção dos registros | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código de RCA para novos clientes | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Código de praça para novos clientes | OPERACIONAL | — |
| CODATIVI | NUMBER(4,0) | Código de ramo de atividade | OPERACIONAL | — |
| CODCONTABCLIENTE | VARCHAR2(12) | Código da conta contábil | OPERACIONAL | — |
| HOMOLOGAWSDLPRECO | VARCHAR2(200) | Endereço WSDL do serviço de preço | OPERACIONAL | — |
| HOMOLOGAWSDLESTOQUE | VARCHAR2(200) | Endereço WSDL do serviço de estoque | OPERACIONAL | — |
| HOMOLOGAWSDLLIMITE | VARCHAR2(200) | Endereço WSDL do serviço de limite de crédito | OPERACIONAL | — |
| HOMOLOGAWSDLCLIENTE | VARCHAR2(200) | Endereço WSDL do serviço de cliente | OPERACIONAL | — |
| HOMOLOGAWSDLPOSICAO | VARCHAR2(200) | Endereço WSDL do serviço de posição de pedido | OPERACIONAL | — |
| HOMOLOGAUSUARIO | VARCHAR2(50) | Usuário de conexão aos WSDL de serviço do InfraCommerce | OPERACIONAL | — |
| HOMOLOGASENHA | VARCHAR2(50) | Senha do usuário dos WSDL | OPERACIONAL | — |
| PRODUCAOWSDLPRECO | VARCHAR2(200) | Endereço WSDL do serviço de preço | OPERACIONAL | — |
| PRODUCAOWSDLESTOQUE | VARCHAR2(200) | Endereço WSDL do serviço de estoque | OPERACIONAL | — |
| PRODUCAOWSDLLIMITE | VARCHAR2(200) | Endereço WSDL do serviço de limite de crédito | OPERACIONAL | — |
| PRODUCAOWSDLCLIENTE | VARCHAR2(200) | Endereço WSDL do serviço de cliente | OPERACIONAL | — |
| PRODUCAOWSDLPOSICAO | VARCHAR2(200) | Endereço WSDL do serviço de posição de pedido | OPERACIONAL | — |
| PRODUCAOUSUARIO | VARCHAR2(50) | Usuário de conexão aos WSDL de serviço do InfraCommerce | OPERACIONAL | — |
| PRODUCAOSENHA | VARCHAR2(50) | Senha do usuário dos WSDL | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Numero da região para obter o preço de venda, caso NULL pegar a região padrão da filial | OPERACIONAL | — |
| NUMDIASESTOQUE | NUMBER(4,0) | Número de dias com base no giro dia para dizer se tem ou não estoque | OPERACIONAL | — |
| PRCESTOQUE | NUMBER(12,4) | Percentual de estoque necessário para dizer se tem ou não | OPERACIONAL | — |
| NUMTABELA_AVISTA | NUMBER(1,0) | Número da tabela de preço de venda a vista | OPERACIONAL | — |
| NUMTABELA_07DIAS | NUMBER(1,0) | Número da tabela de preço de venda para 07 dias | OPERACIONAL | — |
| NUMTABELA_14DIAS | NUMBER(1,0) | Número da tabela de preço de venda para 14 dias | OPERACIONAL | — |
| NUMTABELA_21DIAS | NUMBER(1,0) | Número da tabela de preço de venda para 21 dias | OPERACIONAL | — |
| NUMTABELA_28DIAS | NUMBER(1,0) | Número da tabela de preço de venda para 28 dias | OPERACIONAL | — |
| NUMTABELA_CARTAO | NUMBER(1,0) | Número da tabela de preço de venda para cartão | OPERACIONAL | — |
| CODPLPAG_AVISTA | NUMBER(6,0) | Código do plano de pagamento a vista | OPERACIONAL | — |
| CODPLPAG_07DIAS | NUMBER(6,0) | Código do plano de pagamento para 07 dias | OPERACIONAL | — |
| CODPLPAG_14DIAS | NUMBER(6,0) | Código do plano de pagamento para 14 dias | OPERACIONAL | — |
| CODPLPAG_21DIAS | NUMBER(6,0) | Código do plano de pagamento para 21 dias | OPERACIONAL | — |
| CODPLPAG_28DIAS | NUMBER(6,0) | Código do plano de pagamento para 28 dias | OPERACIONAL | — |
| CODPLPAG_CARTAO | NUMBER(6,0) | Código do plano de pagamento para cartão | OPERACIONAL | — |
| CODPLPAG_TROCA | NUMBER(6,0) | Código do plano de pagamento para troca | OPERACIONAL | — |
| CODCOB_AVISTA | VARCHAR2(4) | Coidgo da cobrança a vista | OPERACIONAL | — |
| CODCOB_07DIAS | VARCHAR2(4) | Coidgo da cobrança para 07 dias | OPERACIONAL | — |
| CODCOB_14DIAS | VARCHAR2(4) | Coidgo da cobrança para 14 dias | OPERACIONAL | — |
| CODCOB_21DIAS | VARCHAR2(4) | Coidgo da cobrança para 21 dias | OPERACIONAL | — |
| CODCOB_28DIAS | VARCHAR2(4) | Coidgo da cobrança para 28 dias | OPERACIONAL | — |
| CODCOB_CARTAO | VARCHAR2(4) | Coidgo da cobrança para cartão | OPERACIONAL | — |
| CODCOB_TROCA | VARCHAR2(4) | Coidgo da cobrança para troca | OPERACIONAL | — |
| CODMOTBLOQUEIO_AVISTA | NUMBER(6,0) | Coidgo do motivo de desbloqueio para pagamento autorizado - boleto | OPERACIONAL | — |
| CODMOTBLOQUEIO_CARTAO | NUMBER(6,0) | Coidgo do motivo de desbloqueio para pagamento autorizado - cartão | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do registro | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração do registro | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que incluiu | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |
| SENHA | VARCHAR2(15) | Senha do webservice | OPERACIONAL | — |
| CODFILIALPRINC | VARCHAR2(2) | Código da filial principal | OPERACIONAL | — |
| CODPLPAG_BONIFICACAO | NUMBER(6,0) | Plano de pagamento para bonificação | CHAVE ESTRANGEIRA (FK) | [PCPLPAG](../core/PCPLPAG.md) |
| CODCOB_BONIFICACAO | VARCHAR2(4) | Cobrança para bonificação | CHAVE ESTRANGEIRA (FK) | [PCCOB](../core/PCCOB.md) |
| PRODUTO_DISTRIB | VARCHAR2(1) | Produto por distribuição | OPERACIONAL | — |
| CODDISTRIB | VARCHAR2(4) | Distribuição | OPERACIONAL | — |
| INTERMEDIADOR | VARCHAR2(60) | Descrição do Intermediador | OPERACIONAL | — |
| CNPJ_INTERMEDIADOR | VARCHAR2(14) | CNPJ do Intermediador | OPERACIONAL | — |
| USAFILIALNF | VARCHAR2(1) | Utiliza Filial NF do Cliente | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
