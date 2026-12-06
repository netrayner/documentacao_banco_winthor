# 📊 Tabela: PCSUPPLIRETSOLICITACAO

### Estrutura de Colunas e Restrições

                Tabela                    Coluna  Tipo/Tamanho                                                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSUPPLIRETSOLICITACAO                    BAIRRO VARCHAR2(100)                                                                  Bairro do cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO                       CEP   VARCHAR2(8)                                                                     CEP do cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO             CHAVEACESSONF  VARCHAR2(50)                                                     Chave de acesso da Nota Fiscal            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO                    CIDADE  VARCHAR2(20)                                                                  Cidade do cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO                   CNPJCPF  VARCHAR2(14)                                                                CNPJ/CPF do cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO         CODIGOAUTORIZACAO  VARCHAR2(14)                                                              Código de autorização            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO             CODIGOEMPRESA   VARCHAR2(2)                                                                  Código da empresa            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO               COMPLEMENTO  VARCHAR2(15)                                                            Complemento do endereço            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO     CONDICAOFINANCIAMENTO   VARCHAR2(9)                                                          Condição de financiamento            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO   DATAFATURAMENTOPARCEIRO          DATE                                                     Data de faturamento no cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO               DATARETORNO          DATE                                                         Data de retorno do arquivo            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO                       DDD   VARCHAR2(3)                                                         DDD do telefone do cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO                DDDCELULAR   VARCHAR2(3)                                                          DDD do celular do cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO           DIASPRORROGACAO  NUMBER(22,0)                                                                Dias de prorrogação            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO                     EMAIL  VARCHAR2(50)                                                                   Email do cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO                        ID  NUMBER(22,0)                                                                    Chave da tabela    CHAVE PRIMÁRIA (PK)                        —
PCSUPPLIRETSOLICITACAO             MOTIVORETORNO   VARCHAR2(3)                                                       Motivo do retorno do arquivo            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO              NOMEFANTASIA  VARCHAR2(25)                                                           Nome fantasia do cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO NOSSONUMEROIMPRESSOBOLETO  VARCHAR2(14)                                                             Nosso número do boleto            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO        NOVADATAVENCIMENTO          DATE                                                            Nova data de vencimento            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO                    NUMERO   VARCHAR2(5)                                                      Número do endereço do cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO             NUMEROCELULAR   VARCHAR2(8)                                                       Número do celular do cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO   NUMEROPARCELAPRORROGADA  NUMBER(22,0)                                                       Número da parcela prorrogada            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO           NUMEROTRANSACAO  VARCHAR2(14)                                                                Número da transação            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO                OBSERVACAO VARCHAR2(100)                                                                         Observação            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO  ORIGEMALTERACAOCADASTRAL   NUMBER(1,0)                       Podendo ser 0-Parceiro 1-Central de Atendimento Suppliercard            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO        QUANTIDADEPARCELAS   NUMBER(2,0)                                                             Quantidade de parcelas            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO               RAZAOSOCIAL  VARCHAR2(40)                                                            Razão social do cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO                   RETORNO  VARCHAR2(30)                             Podendo ser 01-Atendida, 02-Encaminhada e 03-Rejeitada            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO                       RUA  VARCHAR2(40)                                                                     Rua do cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO                  TELEFONE  VARCHAR2(15)                                                      Telefone comercial do cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO               TIPOCLIENTE   VARCHAR2(5)                                    Chave estrangeira da tabela PCSUPPLITIPOCLIENTE            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO            TIPOREQUISICAO   VARCHAR2(2)                                                      Tipo de requisição do arquivo            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO               TIPORETORNO   VARCHAR2(2) Podendo ser 02-Retorno de concessão de cartão e 03-Retorno de alteração de limites            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO                        UF   VARCHAR2(2)                                                                      UF do cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO           VALORFINANCIADO  NUMBER(16,4)                                                                   Valor financiado            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO           VALORLANCAMENTO  NUMBER(16,4)                                                                Valor do lançamento            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO          VALORPAGOCLIENTE  NUMBER(16,4)                                                            Valor pago pelo cliente            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO              VALORPARCELA  NUMBER(16,4)                                                                   Valor da parcela            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO        VALORSALDOEMABERTO  NUMBER(16,4)                                                           Valor do saldo em aberto            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO               VALORTARIFA  NUMBER(16,4)                                                                    Valor da tarifa            OPERACIONAL                        —
PCSUPPLIRETSOLICITACAO VENCIMENTOPRIMEIRAPARCELA          DATE                                             Data de vencimento da primeira parcela            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*