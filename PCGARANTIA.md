# 📊 Tabela: PCGARANTIA

### Estrutura de Colunas e Restrições

    Tabela                      Coluna  Tipo/Tamanho                                                                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGARANTIA                 NUMGARANTIA  NUMBER(10,0)                                                                                     Número da garantia    CHAVE PRIMÁRIA (PK)                        —
PCGARANTIA                NUMTRANSITEM  NUMBER(10,0)                                                               Chave estrangeira NUMTRANSITEM da PCMOV.            OPERACIONAL                        —
PCGARANTIA                    DATALANC          DATE                                                                        Data de lançamento do registro.            OPERACIONAL                        —
PCGARANTIA            DATAENCERRAMENTO          DATE                                                                      Data de encerramento da garantia.            OPERACIONAL                        —
PCGARANTIA                      CODCLI  NUMBER(10,0)                                                                         Cliente envolvido na garantia.            OPERACIONAL                        —
PCGARANTIA                     CODPROD  NUMBER(10,0)                                                                         Produto envolvido na garantia.            OPERACIONAL                        —
PCGARANTIA              ACEITAGARANTIA   VARCHAR2(1)                                                                                        Aceita Garantia            OPERACIONAL                        —
PCGARANTIA              STATUSANTERIOR   VARCHAR2(3)                                                                                        Status Anterior            OPERACIONAL                        —
PCGARANTIA                      STATUS   VARCHAR2(3)                                                                                                 Status            OPERACIONAL                        —
PCGARANTIA                AGUARDALAUDO   VARCHAR2(1)                                                                                          Aguarda Laudo            OPERACIONAL                        —
PCGARANTIA           REPOSICAOIMEDIATA   VARCHAR2(1)                                                                                     Reposição Imediata            OPERACIONAL                        —
PCGARANTIA              RESULTADOLAUDO   VARCHAR2(1)                                                                                        Resultado Laudo            OPERACIONAL                        —
PCGARANTIA                PAGOUCLIENTE   VARCHAR2(1)                                                                                            Status. S/N            OPERACIONAL                        —
PCGARANTIA                  NUMREMESSA  NUMBER(10,0)                                                                                     Número de remessa.            OPERACIONAL                        —
PCGARANTIA      NUMTRANSVENDAAOCLIENTE  NUMBER(10,0)                                                               Número de transação de Venda ao cliente             OPERACIONAL                        —
PCGARANTIA        NUMTRANSENTDOCLIENTE  NUMBER(10,0)                                                   Número de transação de entrada p/Garantia do cliente            OPERACIONAL                        —
PCGARANTIA         NUMTRANSVENDAFORNEC  NUMBER(10,0)                                                             Número de transação de saída ao Fornecedor            OPERACIONAL                        —
PCGARANTIA         NUMTRANSENTDOFORNEC  NUMBER(10,0)                                                           Número de transação de entrada ao Fornecedor            OPERACIONAL                        —
PCGARANTIA    NUMTRANSVENDAPAGGARANTIA  NUMBER(10,0)           Número de transação de saída para atender garantia ao cliente (1322 - Saída Simples remessa)            OPERACIONAL                        —
PCGARANTIA NUMTRANSVENDAPRODDEFEITUOSO  NUMBER(10,0) Número de transação de saída para devolver produto velho ou defeituoso ( 1322 - saída simples remessa)            OPERACIONAL                        —
PCGARANTIA                    NUMSERIE  VARCHAR2(30)                                                               Número de serie que identifica cada peça            OPERACIONAL                        —
PCGARANTIA                         OBS VARCHAR2(300)                                                                                           Observações.            OPERACIONAL                        —
PCGARANTIA                CODFILIALDEV   VARCHAR2(2)                                                                          Código de Filial de Devolução            OPERACIONAL                        —
PCGARANTIA                   CODFORNEC   NUMBER(6,0)                                     Código do Fornecedor do Produto que Entrou no Processo de Garantia            OPERACIONAL                        —
PCGARANTIA                    NUMBONUS  NUMBER(10,0)                                                                                        Número do Bônus            OPERACIONAL                        —
PCGARANTIA                  DTEXCLUSAO          DATE                                                                          Data de exclusão da garantia.            OPERACIONAL                        —
PCGARANTIA                  NUMCREDITO  NUMBER(10,0)                                                                Número de crédito gerado pela peça nova            OPERACIONAL                        —
PCGARANTIA     RESULTADOLAUDOALTMANUAL   VARCHAR2(1)                                            Identifica se o Resultado do Laudo foi alterado manualmente            OPERACIONAL                        —
PCGARANTIA             CODFUNCULTALTER   NUMBER(8,0)                                              Código do Funcionário que fez a última edição no registro            OPERACIONAL                        —
PCGARANTIA                   FORMAPGTO   VARCHAR2(1)                                                                                     Forma de pagamento            OPERACIONAL                        —
PCGARANTIA                  ROTINAPGTO  VARCHAR2(15)                                                                         Rotina que efetuou o pagamento            OPERACIONAL                        —
PCGARANTIA                ENVIARFORNEC   VARCHAR2(1)                                        Define se o item de garantia será enviado ou não ao fornecedor.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*