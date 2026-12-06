# 📊 Tabela: PCPRESTANTECIPADA

### Estrutura de Colunas e Restrições

           Tabela                Coluna Tipo/Tamanho                                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRESTANTECIPADA  NUMTRANSPAGADIANTADO NUMBER(10,0)                                               TRANSAÇÃO DE PAGAMENTO ANTECIPADO    CHAVE PRIMÁRIA (PK)                        —
PCPRESTANTECIPADA                CODCLI  NUMBER(9,0)             CAMPO QUE IDENTIFICA COM QUAL CLIENTE ESSE PAGAMENTO ESTÁ VINCULADO            OPERACIONAL                        —
PCPRESTANTECIPADA             CODFILIAL  VARCHAR2(2)                                               CAMPO QUE FILIAL É ESSE PAGAMENTO            OPERACIONAL                        —
PCPRESTANTECIPADA                NUMPED NUMBER(10,0)    CAMPO QUE IDENTIFICA COM QUAL PEDIDO DA PCPEDC ESSE PAGAMENTO ESTÁ VINCULADO            OPERACIONAL                        —
PCPRESTANTECIPADA               NUMORCA NUMBER(10,0) CAMPO QUE IDENTIFICA COM QUAL ORÇAMENTO DA PCPEDC ESSE PAGAMENTO ESTÁ VINCULADO            OPERACIONAL                        —
PCPRESTANTECIPADA         COBANTECIPADA  VARCHAR2(1)               CAMPO QUE IDENTIFICA SE A COBRANÇA É DO TIPO PAGAMENTO ANTECIPADO            OPERACIONAL                        —
PCPRESTANTECIPADA          QUITAPCPREST  VARCHAR2(1)      CAMPO QUE IDENTIFICA SE A PCPREST DEVERÁ SER QUITADA NO ATO DO FATURAMENTO            OPERACIONAL                        —
PCPRESTANTECIPADA                 VALOR NUMBER(10,2)                                                              VALOR DO PAGAMENTO            OPERACIONAL                        —
PCPRESTANTECIPADA     VLRCREDITOABATIDO NUMBER(10,2)                              VALOR DOS CRÉDITOS UTILIZADOS AO GERAR O PAGAMENTO            OPERACIONAL                        —
PCPRESTANTECIPADA           VALORPEDIDO NUMBER(10,2)                                                     VALOR DO PEDIDO / ORÇAMENTO            OPERACIONAL                        —
PCPRESTANTECIPADA            CODCOBPGTO  VARCHAR2(4)                                                           COBRANÇA DO PAGAMENTO            OPERACIONAL                        —
PCPRESTANTECIPADA            STATUSPGTO VARCHAR2(50)                                                             STATUS DO PAGAMENTO            OPERACIONAL                        —
PCPRESTANTECIPADA          DTEMISSAOPED         DATE                                             DATA DA EMISSÃO DO PEDIDO/ORÇAMENTO            OPERACIONAL                        —
PCPRESTANTECIPADA         DTGERACAOPGTO         DATE                                         DATA DA GERAÇÃO DO PAGAMENTO ANTECIPADO            OPERACIONAL                        —
PCPRESTANTECIPADA     DTCONFIRMACAOPGTO         DATE                                                DATA DA CONFIRMAÇÃO DO PAGAMENTO            OPERACIONAL                        —
PCPRESTANTECIPADA                DTPGTO         DATE                                              DATA DO PAGAMENTO INFORMADO NA API            OPERACIONAL                        —
PCPRESTANTECIPADA             DTESTORNO         DATE                                                                 DATA DO ESTORNO            OPERACIONAL                        —
PCPRESTANTECIPADA       NUMTRANSESTORNO NUMBER(10,0)                                                            TRANSAÇÃO DE ESTORNO            OPERACIONAL                        —
PCPRESTANTECIPADA      MATRICULAGERACAO  NUMBER(8,0)                                      MATRÍCULA DO USUÁRIO QUE GEROU O PAGAMENTO            OPERACIONAL                        —
PCPRESTANTECIPADA  MATRICULACONFIRMACAO  NUMBER(8,0)                                  MATRÍCULA DO USUÁRIO QUE CONFIRMOU O PAGAMENTO            OPERACIONAL                        —
PCPRESTANTECIPADA      MATRICULAESTORNO  NUMBER(8,0)                                   MATRÍCULA DO USUÁRIO QUE ESTORNOU O PAGAMENTO            OPERACIONAL                        —
PCPRESTANTECIPADA              NUMTRANS NUMBER(10,0)                                                             Número de Transação            OPERACIONAL                        —
PCPRESTANTECIPADA                NSUTEF VARCHAR2(20)                                                           Número sequencial TEF            OPERACIONAL                        —
PCPRESTANTECIPADA               NSUHOST VARCHAR2(20)                                                       Identificador do host TEF            OPERACIONAL                        —
PCPRESTANTECIPADA               CODREDE VARCHAR2(10)                                                   Código da rede de adquirência            OPERACIONAL                        —
PCPRESTANTECIPADA         QTDPARCELATEF  NUMBER(2,0)                                                      Quantidade de parcelas TEF            OPERACIONAL                        —
PCPRESTANTECIPADA NOME_CARTEIRA_DIGITAL VARCHAR2(50)                                              Nome da carteira digital utilizada            OPERACIONAL                        —
PCPRESTANTECIPADA     CODADMINISTRADORA VARCHAR2(10)                                              Código da administradora do cartão            OPERACIONAL                        —
PCPRESTANTECIPADA           CODBANDEIRA  VARCHAR2(5)                                                    Código da bandeira do cartão            OPERACIONAL                        —
PCPRESTANTECIPADA    NUMTRANSPAGDIGITAL VARCHAR2(50)                                 Identificador da transação de pagamento digital            OPERACIONAL                        —
PCPRESTANTECIPADA        NUMCAIXAFISCAL  NUMBER(4,0)                                                          NUMERO DO CAIXA FISCAL            OPERACIONAL                        —
PCPRESTANTECIPADA       CODFUNCCHECKOUT  NUMBER(8,0)                                               CÓDIGO DO FUNCIONÁRIO DO CHECKOUT            OPERACIONAL                        —
PCPRESTANTECIPADA              NUMCAIXA  NUMBER(4,0)                                                                 NÚMERO DO CAIXA            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*