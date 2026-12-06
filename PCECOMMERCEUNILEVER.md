# 📊 Tabela: PCECOMMERCEUNILEVER

### Estrutura de Colunas e Restrições

             Tabela                Coluna  Tipo/Tamanho                                                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCECOMMERCEUNILEVER             CODFILIAL   VARCHAR2(2)                                          Código da filial que trabalha com o E-Commerce    CHAVE PRIMÁRIA (PK)                        —
PCECOMMERCEUNILEVER           HOMOLOGACAO   VARCHAR2(1)                                Define se o sistema irá rodar em homologação ou produção            OPERACIONAL                        —
PCECOMMERCEUNILEVER             MATRICULA   NUMBER(8,0)                            Matricula do usuário responsável pela inserção dos registros            OPERACIONAL                        —
PCECOMMERCEUNILEVER               CODUSUR   NUMBER(4,0)                                                       Código de RCA para novos clientes            OPERACIONAL                        —
PCECOMMERCEUNILEVER              CODPRACA   NUMBER(4,0)                                                     Código de praça para novos clientes            OPERACIONAL                        —
PCECOMMERCEUNILEVER              CODATIVI   NUMBER(4,0)                                                             Código de ramo de atividade            OPERACIONAL                        —
PCECOMMERCEUNILEVER      CODCONTABCLIENTE  VARCHAR2(12)                                                                Código da conta contábil            OPERACIONAL                        —
PCECOMMERCEUNILEVER     HOMOLOGAWSDLPRECO VARCHAR2(200)                                                       Endereço WSDL do serviço de preço            OPERACIONAL                        —
PCECOMMERCEUNILEVER   HOMOLOGAWSDLESTOQUE VARCHAR2(200)                                                     Endereço WSDL do serviço de estoque            OPERACIONAL                        —
PCECOMMERCEUNILEVER    HOMOLOGAWSDLLIMITE VARCHAR2(200)                                           Endereço WSDL do serviço de limite de crédito            OPERACIONAL                        —
PCECOMMERCEUNILEVER   HOMOLOGAWSDLCLIENTE VARCHAR2(200)                                                     Endereço WSDL do serviço de cliente            OPERACIONAL                        —
PCECOMMERCEUNILEVER   HOMOLOGAWSDLPOSICAO VARCHAR2(200)                                           Endereço WSDL do serviço de posição de pedido            OPERACIONAL                        —
PCECOMMERCEUNILEVER       HOMOLOGAUSUARIO  VARCHAR2(50)                                 Usuário de conexão aos WSDL de serviço do InfraCommerce            OPERACIONAL                        —
PCECOMMERCEUNILEVER         HOMOLOGASENHA  VARCHAR2(50)                                                               Senha do usuário dos WSDL            OPERACIONAL                        —
PCECOMMERCEUNILEVER     PRODUCAOWSDLPRECO VARCHAR2(200)                                                       Endereço WSDL do serviço de preço            OPERACIONAL                        —
PCECOMMERCEUNILEVER   PRODUCAOWSDLESTOQUE VARCHAR2(200)                                                     Endereço WSDL do serviço de estoque            OPERACIONAL                        —
PCECOMMERCEUNILEVER    PRODUCAOWSDLLIMITE VARCHAR2(200)                                           Endereço WSDL do serviço de limite de crédito            OPERACIONAL                        —
PCECOMMERCEUNILEVER   PRODUCAOWSDLCLIENTE VARCHAR2(200)                                                     Endereço WSDL do serviço de cliente            OPERACIONAL                        —
PCECOMMERCEUNILEVER   PRODUCAOWSDLPOSICAO VARCHAR2(200)                                           Endereço WSDL do serviço de posição de pedido            OPERACIONAL                        —
PCECOMMERCEUNILEVER       PRODUCAOUSUARIO  VARCHAR2(50)                                 Usuário de conexão aos WSDL de serviço do InfraCommerce            OPERACIONAL                        —
PCECOMMERCEUNILEVER         PRODUCAOSENHA  VARCHAR2(50)                                                               Senha do usuário dos WSDL            OPERACIONAL                        —
PCECOMMERCEUNILEVER             NUMREGIAO   NUMBER(4,0) Numero da região para obter o preço de venda, caso NULL pegar a região padrão da filial            OPERACIONAL                        —
PCECOMMERCEUNILEVER        NUMDIASESTOQUE   NUMBER(4,0)                    Número de dias com base no giro dia para dizer se tem ou não estoque            OPERACIONAL                        —
PCECOMMERCEUNILEVER            PRCESTOQUE  NUMBER(12,4)                               Percentual de estoque necessário para dizer se tem ou não            OPERACIONAL                        —
PCECOMMERCEUNILEVER      NUMTABELA_AVISTA   NUMBER(1,0)                                              Número da tabela de preço de venda a vista            OPERACIONAL                        —
PCECOMMERCEUNILEVER      NUMTABELA_07DIAS   NUMBER(1,0)                                         Número da tabela de preço de venda para 07 dias            OPERACIONAL                        —
PCECOMMERCEUNILEVER      NUMTABELA_14DIAS   NUMBER(1,0)                                         Número da tabela de preço de venda para 14 dias            OPERACIONAL                        —
PCECOMMERCEUNILEVER      NUMTABELA_21DIAS   NUMBER(1,0)                                         Número da tabela de preço de venda para 21 dias            OPERACIONAL                        —
PCECOMMERCEUNILEVER      NUMTABELA_28DIAS   NUMBER(1,0)                                         Número da tabela de preço de venda para 28 dias            OPERACIONAL                        —
PCECOMMERCEUNILEVER      NUMTABELA_CARTAO   NUMBER(1,0)                                          Número da tabela de preço de venda para cartão            OPERACIONAL                        —
PCECOMMERCEUNILEVER       CODPLPAG_AVISTA   NUMBER(6,0)                                                    Código do plano de pagamento a vista            OPERACIONAL                        —
PCECOMMERCEUNILEVER       CODPLPAG_07DIAS   NUMBER(6,0)                                               Código do plano de pagamento para 07 dias            OPERACIONAL                        —
PCECOMMERCEUNILEVER       CODPLPAG_14DIAS   NUMBER(6,0)                                               Código do plano de pagamento para 14 dias            OPERACIONAL                        —
PCECOMMERCEUNILEVER       CODPLPAG_21DIAS   NUMBER(6,0)                                               Código do plano de pagamento para 21 dias            OPERACIONAL                        —
PCECOMMERCEUNILEVER       CODPLPAG_28DIAS   NUMBER(6,0)                                               Código do plano de pagamento para 28 dias            OPERACIONAL                        —
PCECOMMERCEUNILEVER       CODPLPAG_CARTAO   NUMBER(6,0)                                                Código do plano de pagamento para cartão            OPERACIONAL                        —
PCECOMMERCEUNILEVER        CODPLPAG_TROCA   NUMBER(6,0)                                                 Código do plano de pagamento para troca            OPERACIONAL                        —
PCECOMMERCEUNILEVER         CODCOB_AVISTA   VARCHAR2(4)                                                              Coidgo da cobrança a vista            OPERACIONAL                        —
PCECOMMERCEUNILEVER         CODCOB_07DIAS   VARCHAR2(4)                                                         Coidgo da cobrança para 07 dias            OPERACIONAL                        —
PCECOMMERCEUNILEVER         CODCOB_14DIAS   VARCHAR2(4)                                                         Coidgo da cobrança para 14 dias            OPERACIONAL                        —
PCECOMMERCEUNILEVER         CODCOB_21DIAS   VARCHAR2(4)                                                         Coidgo da cobrança para 21 dias            OPERACIONAL                        —
PCECOMMERCEUNILEVER         CODCOB_28DIAS   VARCHAR2(4)                                                         Coidgo da cobrança para 28 dias            OPERACIONAL                        —
PCECOMMERCEUNILEVER         CODCOB_CARTAO   VARCHAR2(4)                                                          Coidgo da cobrança para cartão            OPERACIONAL                        —
PCECOMMERCEUNILEVER          CODCOB_TROCA   VARCHAR2(4)                                                           Coidgo da cobrança para troca            OPERACIONAL                        —
PCECOMMERCEUNILEVER CODMOTBLOQUEIO_AVISTA   NUMBER(6,0)                      Coidgo do motivo de desbloqueio para pagamento autorizado - boleto            OPERACIONAL                        —
PCECOMMERCEUNILEVER CODMOTBLOQUEIO_CARTAO   NUMBER(6,0)                      Coidgo do motivo de desbloqueio para pagamento autorizado - cartão            OPERACIONAL                        —
PCECOMMERCEUNILEVER            DTINCLUSAO          DATE                                                            Data de inclusão do registro            OPERACIONAL                        —
PCECOMMERCEUNILEVER           DTALTERACAO          DATE                                                           Data de alteração do registro            OPERACIONAL                        —
PCECOMMERCEUNILEVER         CODUSUARIOINC   NUMBER(8,0)                                                           Código do usuário que incluiu            OPERACIONAL                        —
PCECOMMERCEUNILEVER         CODUSUARIOALT   NUMBER(8,0)                                                           Código do usuário que alterou            OPERACIONAL                        —
PCECOMMERCEUNILEVER                 SENHA  VARCHAR2(15)                                                                     Senha do webservice            OPERACIONAL                        —
PCECOMMERCEUNILEVER        CODFILIALPRINC   VARCHAR2(2)                                                              Código da filial principal            OPERACIONAL                        —
PCECOMMERCEUNILEVER  CODPLPAG_BONIFICACAO   NUMBER(6,0)                                                     Plano de pagamento para bonificação CHAVE ESTRANGEIRA (FK)                    PCPLPAG
PCECOMMERCEUNILEVER    CODCOB_BONIFICACAO   VARCHAR2(4)                                                               Cobrança para bonificação CHAVE ESTRANGEIRA (FK)                      PCCOB
PCECOMMERCEUNILEVER       PRODUTO_DISTRIB   VARCHAR2(1)                                                                Produto por distribuição            OPERACIONAL                        —
PCECOMMERCEUNILEVER            CODDISTRIB   VARCHAR2(4)                                                                            Distribuição            OPERACIONAL                        —
PCECOMMERCEUNILEVER         INTERMEDIADOR  VARCHAR2(60)                                                              Descrição do Intermediador            OPERACIONAL                        —
PCECOMMERCEUNILEVER    CNPJ_INTERMEDIADOR  VARCHAR2(14)                                                                   CNPJ do Intermediador            OPERACIONAL                        —
PCECOMMERCEUNILEVER           USAFILIALNF   VARCHAR2(1)                                                            Utiliza Filial NF do Cliente            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*