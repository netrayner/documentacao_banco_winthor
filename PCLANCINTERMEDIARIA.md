# 📊 Tabela: PCLANCINTERMEDIARIA

### Estrutura de Colunas e Restrições

             Tabela               Coluna   Tipo/Tamanho                                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLANCINTERMEDIARIA            CODFILIAL    VARCHAR2(2)                                                          Código Filial.    CHAVE PRIMÁRIA (PK)                        —
PCLANCINTERMEDIARIA       NUMTRANSLANCTO   NUMBER(38,0)                                                       Número transação.    CHAVE PRIMÁRIA (PK)                        —
PCLANCINTERMEDIARIA               NUMSEQ   NUMBER(10,0)                                                     Indica a sequência.    CHAVE PRIMÁRIA (PK)                        —
PCLANCINTERMEDIARIA           DATALANCTO           DATE                                            Indica a data do lançamento.            OPERACIONAL                        —
PCLANCINTERMEDIARIA            DOCUMENTO   VARCHAR2(60)                                                     Indica o documento.            OPERACIONAL                        —
PCLANCINTERMEDIARIA         CODHISTORICO    NUMBER(4,0)                                           Indica o código do histórico.            OPERACIONAL                        —
PCLANCINTERMEDIARIA      HISTORICO_COMPL  VARCHAR2(200)                                        Indica o histórico complementar.            OPERACIONAL                        —
PCLANCINTERMEDIARIA        CODPLANOCONTA    NUMBER(5,0)                                        Indica o código plano de contas.            OPERACIONAL                        —
PCLANCINTERMEDIARIA       CODREDUZIDO_PC   VARCHAR2(12)                                            Indica o código reduzido PC.            OPERACIONAL                        —
PCLANCINTERMEDIARIA             NATUREZA    VARCHAR2(1)                     Indica a natureza de ser C (crédito) ou D (débito).            OPERACIONAL                        —
PCLANCINTERMEDIARIA                VALOR   NUMBER(22,2)                                                         Indica o valor.            OPERACIONAL                        —
PCLANCINTERMEDIARIA          NUMLOTECONT   NUMBER(38,0)                                                Indica o número do lote.            OPERACIONAL                        —
PCLANCINTERMEDIARIA             CODREGRA   NUMBER(10,0)                                               Indica o código da regra.            OPERACIONAL                        —
PCLANCINTERMEDIARIA             OPERACAO    VARCHAR2(2)                                                      Indica a operação.            OPERACIONAL                        —
PCLANCINTERMEDIARIA     NUMTRANSOPERACAO   NUMBER(12,0)                                            Indica o número da operação.            OPERACIONAL                        —
PCLANCINTERMEDIARIA               STATUS    VARCHAR2(1)                                                        Indica o status.            OPERACIONAL                        —
PCLANCINTERMEDIARIA        DATAALTERACAO           DATE                                             Indica a data da alteração.            OPERACIONAL                        —
PCLANCINTERMEDIARIA     USUARIOALTERACAO   VARCHAR2(60)                                          Indica o usuário da alteração.            OPERACIONAL                        —
PCLANCINTERMEDIARIA       INCONSISTENCIA    VARCHAR2(2)                                                Indica a inconsistência.            OPERACIONAL                        —
PCLANCINTERMEDIARIA    NUMLANCTOCONTABIL   NUMBER(38,0)                                    Indica o número lançamento contábil.            OPERACIONAL                        —
PCLANCINTERMEDIARIA       DATAINTEGRACAO           DATE                                            Indica a data de integração.            OPERACIONAL                        —
PCLANCINTERMEDIARIA                 CFOP    NUMBER(8,0)                                            Indica o CFOP do lançamento.            OPERACIONAL                        —
PCLANCINTERMEDIARIA             CODBANCO    NUMBER(4,0)                                 Indica o código do banco do lançamento.            OPERACIONAL                        —
PCLANCINTERMEDIARIA             CODMOEDA    VARCHAR2(4)                                 Indica o código da moeda do lançamento.            OPERACIONAL                        —
PCLANCINTERMEDIARIA         CONTABILIZAR    VARCHAR2(1)                           Indica se o lançamento deve ser contabilizado            OPERACIONAL                        —
PCLANCINTERMEDIARIA  NUMTRANSCENTROCUSTO   NUMBER(12,0)                                                Núm. Trans. Centro custo            OPERACIONAL                        —
PCLANCINTERMEDIARIA   DATAINTEGRACAOAUTO           DATE     Campo mostra a data que o lançamento foi integrado automaticamente.            OPERACIONAL                        —
PCLANCINTERMEDIARIA          CODPARCEIRO    NUMBER(8,0)                Código do parceiro que foi feito o lançamento financeiro            OPERACIONAL                        —
PCLANCINTERMEDIARIA         TIPOPARCEIRO    VARCHAR2(2)                  Tipo do parceiro que foi feito o lançamento financeiro            OPERACIONAL                        —
PCLANCINTERMEDIARIA          CODGRUPOBEM    NUMBER(6,0) Campo usando para rastrear o código do grupo do bem, ativo imobilizado.            OPERACIONAL                        —
PCLANCINTERMEDIARIA          CHAVEGESTAO   NUMBER(18,0)                                                  Chave principal gestão            OPERACIONAL                        —
PCLANCINTERMEDIARIA       CHAVEGESTAOAUX   VARCHAR2(20)                                                 Chave secundaria gestão            OPERACIONAL                        —
PCLANCINTERMEDIARIA              FORMULA VARCHAR2(1000)                                     Formula utilizada na contabilização            OPERACIONAL                        —
PCLANCINTERMEDIARIA                CONTA   VARCHAR2(50)                                    Conta prametrizada na contabilização            OPERACIONAL                        —
PCLANCINTERMEDIARIA NUMTRANSPCLANCAMENTO   NUMBER(38,0)                                                   Chave da PCLANCAMENTO            OPERACIONAL                        —
PCLANCINTERMEDIARIA         TABELAGESTAO   VARCHAR2(50)                                                Nome da tabela da gestão            OPERACIONAL                        —
PCLANCINTERMEDIARIA     TIPOMOVIMENTACAO  VARCHAR2(100)                                          Tipo da movimentação da gestão            OPERACIONAL                        —
PCLANCINTERMEDIARIA        REGRATOTALIZA    VARCHAR2(2)                                                   Totalizador de regras            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*