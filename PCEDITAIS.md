# 📊 Tabela: PCEDITAIS

### Estrutura de Colunas e Restrições

   Tabela                    Coluna   Tipo/Tamanho                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEDITAIS                 CODEDITAL    NUMBER(9,0)                                     Código edital.    CHAVE PRIMÁRIA (PK)                        —
PCEDITAIS                  CODBANCO    NUMBER(4,0)                                      Código banco.            OPERACIONAL                        —
PCEDITAIS                    CODCLI    NUMBER(6,0)                                    Código cliente.            OPERACIONAL                        —
PCEDITAIS       CONDICOES_PAGAMENTO   VARCHAR2(50)                            Condições do pagamento.            OPERACIONAL                        —
PCEDITAIS   DATA_ABERTURA_LICITACAO           DATE                     Data da abertura da licitação.            OPERACIONAL                        —
PCEDITAIS    DATA_ENTREGA_ENVELOPES           DATE                     Data da entrega dos envelopes.            OPERACIONAL                        —
PCEDITAIS                  DECIMAIS    NUMBER(1,0)                                          Decimais.            OPERACIONAL                        —
PCEDITAIS DECLARACAO_CREDENCIAMENTO        CHAR(1)                      Declaração do credenciamento.            OPERACIONAL                        —
PCEDITAIS    DECLARACAO_HABILITACAO        CHAR(1)                         Declaração da habilitação.            OPERACIONAL                        —
PCEDITAIS   DECLARACAO_INEXISTENCIA        CHAR(1)                        Declaração da inexistencia.            OPERACIONAL                        —
PCEDITAIS        DECLARACAO_MENORES        CHAR(1)                            Declaração dos menores.            OPERACIONAL                        —
PCEDITAIS                   CODATIV    NUMBER(6,0)                                  Código atividade.            OPERACIONAL                        —
PCEDITAIS                 CODFILIAL    VARCHAR2(2)                                     Código Filial.            OPERACIONAL                        —
PCEDITAIS   HORA_ABERTURA_LICITACAO           DATE                     Hora da abertura da Licitacao.            OPERACIONAL                        —
PCEDITAIS    HORA_ENTREGA_ENVELOPES           DATE                     Hora da entrega dos envelopes.            OPERACIONAL                        —
PCEDITAIS             CODMODALIDADE    NUMBER(4,0)                                 Código modalidade.            OPERACIONAL                        —
PCEDITAIS              NUMERO_CONTA   VARCHAR2(20)                                   Numero da conta.            OPERACIONAL                        —
PCEDITAIS            NUMERO_EMPENHO   VARCHAR2(20)                                 Numero do empenho.            OPERACIONAL                        —
PCEDITAIS          NUMERO_LICITACAO   VARCHAR2(20)                                  Numero licitacao.            OPERACIONAL                        —
PCEDITAIS           NUMERO_PROCESSO   VARCHAR2(20)                                   Numero processo.            OPERACIONAL                        —
PCEDITAIS                    OBJETO  VARCHAR2(255)                                            Obejto.            OPERACIONAL                        —
PCEDITAIS                OBSERVACAO VARCHAR2(4000)                                        Observação.            OPERACIONAL                        —
PCEDITAIS        OBSERVACAO_EMPENHO  VARCHAR2(100)                             Observação do empenho.            OPERACIONAL                        —
PCEDITAIS    OBSERVACAO_MAPA_PRECOS  VARCHAR2(100)                        Observação mapa dos preços.            OPERACIONAL                        —
PCEDITAIS       OBSERVACAO_PROPOSTA  VARCHAR2(100)                            Observação da proposta.            OPERACIONAL                        —
PCEDITAIS      PERCENTUAL_ACRESCIMO   NUMBER(10,4)                           Percentual de acrescimo.            OPERACIONAL                        —
PCEDITAIS     PERCENTUAL_DECRESCIMO   NUMBER(10,4)                          Percentual de decrescimo.            OPERACIONAL                        —
PCEDITAIS             PRAZO_ENTREGA   VARCHAR2(50)                                  Prazo de entrega.            OPERACIONAL                        —
PCEDITAIS             PROPOSTA_ICMS        CHAR(1)                                  Proposta de ICMS.            OPERACIONAL                        —
PCEDITAIS                 MATRICULA    NUMBER(8,0)                                         Matricula.            OPERACIONAL                        —
PCEDITAIS                    STATUS        CHAR(2)                                            Status.            OPERACIONAL                        —
PCEDITAIS            STATUS_CLIENTE        CHAR(1)                                 Status do cliente.            OPERACIONAL                        —
PCEDITAIS             TIPO_PROPOSTA        CHAR(2)                                  Tipo da proposta.            OPERACIONAL                        —
PCEDITAIS         VALIDADE_PRODUTOS   VARCHAR2(50)                             Validade dos produtos.            OPERACIONAL                        —
PCEDITAIS         VALIDADE_PROPOSTA   VARCHAR2(50)                              Validade da proposta.            OPERACIONAL                        —
PCEDITAIS                VALOR_ICMS   NUMBER(10,4)                                     Valor do ICMS.            OPERACIONAL                        —
PCEDITAIS     VERIFICAR_CERTIFICADO        CHAR(1)                              Verifica certificado.            OPERACIONAL                        —
PCEDITAIS        VERIFICAR_REGISTRO        CHAR(1)                                 Verifica registro.            OPERACIONAL                        —
PCEDITAIS                  VIGENCIA   VARCHAR2(30)                                          Vigencia.            OPERACIONAL                        —
PCEDITAIS           DATA_VENCIMENTO           DATE Data de Vencimento do contrato vinculado ao edital            OPERACIONAL                        —
PCEDITAIS                  CONTRATO   VARCHAR2(20)                       Contrato vinculado ao Edital            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*