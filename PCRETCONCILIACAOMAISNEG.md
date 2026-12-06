# 📊 Tabela: PCRETCONCILIACAOMAISNEG

### Estrutura de Colunas e Restrições

                 Tabela                     Coluna  Tipo/Tamanho                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRETCONCILIACAOMAISNEG              CONCILIACAOID  NUMBER(10,0)                                    Identificação da Conciliação    CHAVE PRIMÁRIA (PK)                        —
PCRETCONCILIACAOMAISNEG            DTPROCESSAMENTO  TIMESTAMP(6)                     Data e hora de processamento da Conciliação            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG               LANCAMENTOID VARCHAR2(200)                                     Identificador do lançamento            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG                       TIPO  VARCHAR2(10)                                              Tipo de Lançamento            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG                 TIPOEVENTO  VARCHAR2(10)                                                  Tipo de evento            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG               DTLANCAMENTO  TIMESTAMP(6)                                               Data da transação            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG               VLLANCAMENTO  NUMBER(12,2)                                      Valor líquido da transação            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG                   DTEVENTO  TIMESTAMP(6)                                                    Data da nota            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG                CNPJCLIENTE  VARCHAR2(20)                                                 CNPJ do cliente            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG               CNPJPARCEIRO  VARCHAR2(20)                                                CNPJ do Parceiro            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG                    NUMNOTA  NUMBER(10,0)                                                Número da nota\t            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG CODIGOTRANSACAOAPROVACAONF  VARCHAR2(20)        Código de transação gerado na aprovação NF pela Supplier            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG           VLTOTALTRANSACAO  NUMBER(12,2)                                             Valor Total da Nota            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG             NUMTOTPARCELAS   VARCHAR2(2)                                         Número total da parcela            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG                   PRESTAPI   VARCHAR2(2)                                        Número da parcela do API            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG               VLTOTPARCELA  NUMBER(12,2)                                          Valor total da parcela            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG                 DTVENCORIG  TIMESTAMP(6)                                  Vencimento original da parcela            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG                     VLTAXA  NUMBER(10,2)                                        Valor da taxa / deduções            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG                VLTRANSACAO  NUMBER(12,2)                                        Valor Bruto da Transação            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG              NUMTRANSVENDA  NUMBER(10,0)                                                   Numtransvenda            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG                     STATUS   VARCHAR2(1)        Informa se o titulo da conciliação consta baixado ou não            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG                     MOTIVO          CLOB                          Descrição do motivo da não conciliação            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG     TENTATIVAPROCESSAMENTO   NUMBER(6,0) Quantidade de tentativas para processar a conciliação do título            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG                 DTULTALTER  TIMESTAMP(6)                                      Data e hora da atualização            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG                 VLPROVISAO  NUMBER(12,2)                                            Valor bruto provisão            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG             VLTAXAPROVISAO  NUMBER(10,2)                                             Valor Taxa provisão            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG              VLPROVISAOLIQ  NUMBER(12,2)                                          Valor Liquido Provisão            OPERACIONAL                        —
PCRETCONCILIACAOMAISNEG                  CODFILIAL   VARCHAR2(2)                                                             Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*