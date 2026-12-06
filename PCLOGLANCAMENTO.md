# 📊 Tabela: PCLOGLANCAMENTO

### Estrutura de Colunas e Restrições

         Tabela             Coluna  Tipo/Tamanho                                                                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGLANCAMENTO       CODALTERACAO  NUMBER(10,0)                                                                                Indica o código da alteração.    CHAVE PRIMÁRIA (PK)                        —
PCLOGLANCAMENTO          CODFILIAL   VARCHAR2(2)                                                                               Indica a filial do lançamento.            OPERACIONAL                        —
PCLOGLANCAMENTO     NUMTRANSLANCTO  NUMBER(38,0)                                                                                Indica o código da transação.            OPERACIONAL                        —
PCLOGLANCAMENTO           OPERACAO   VARCHAR2(1)                                                                                  Indica o tipo de alteração.            OPERACIONAL                        —
PCLOGLANCAMENTO            USUARIO  VARCHAR2(50)                                                                                 Indica o usuário do Winthor.            OPERACIONAL                        —
PCLOGLANCAMENTO          NUMLANCTO  NUMBER(38,0)                                                                               Indica o número do lançamento.            OPERACIONAL                        —
PCLOGLANCAMENTO       DTHREXCLUSAO          DATE                                                                            Indica a data e hora de exclusão.            OPERACIONAL                        —
PCLOGLANCAMENTO             NUMSEQ  NUMBER(10,0)                                                                            Indica a sequência do lançamento.            OPERACIONAL                        —
PCLOGLANCAMENTO      DTHRALTERACAO          DATE                                                                              Indica a data e hora alteração.            OPERACIONAL                        —
PCLOGLANCAMENTO                MES   NUMBER(2,0)                                                                                  Indica o mês do lançamento.            OPERACIONAL                        —
PCLOGLANCAMENTO     CODREDUZIDO_PC  VARCHAR2(12)                                                                           Indica o código reduzido anterior.            OPERACIONAL                        —
PCLOGLANCAMENTO              VALOR  NUMBER(22,2)                                                                                              Indica o valor.            OPERACIONAL                        —
PCLOGLANCAMENTO           NATUREZA   VARCHAR2(1)                                                                                           Indica a natureza.            OPERACIONAL                        —
PCLOGLANCAMENTO       CODHISTORICO   NUMBER(4,0)                                                                                Indica o código do histórico.            OPERACIONAL                        —
PCLOGLANCAMENTO    HISTORICO_COMPL VARCHAR2(200)                                                                             Indica o histórico complementar.            OPERACIONAL                        —
PCLOGLANCAMENTO          DOCUMENTO  VARCHAR2(60)                                                                                          Indica o documento.            OPERACIONAL                        —
PCLOGLANCAMENTO               LOTE  VARCHAR2(38)                                                                                    Indica o número do lote .            OPERACIONAL                        —
PCLOGLANCAMENTO             DTLANC          DATE                                                                        Indica a data do lançamento contábil.            OPERACIONAL                        —
PCLOGLANCAMENTO         TIPOLANCTO   VARCHAR2(1)                                                                                 Indica o tipo de lançamento.            OPERACIONAL                        —
PCLOGLANCAMENTO CODREGRAINTEGRACAO  NUMBER(10,0)                                                                      Indica o código da regra de integração.            OPERACIONAL                        —
PCLOGLANCAMENTO            MAQUINA  VARCHAR2(64)                                                                                          Máquina que excluiu            OPERACIONAL                        —
PCLOGLANCAMENTO           PROGRAMA  VARCHAR2(64)                                                                                         Programa que excluiu            OPERACIONAL                        —
PCLOGLANCAMENTO        USUARIOREDE  VARCHAR2(30)                                                                                                          Sem descrição            OPERACIONAL                        —
PCLOGLANCAMENTO                ANO   NUMBER(4,0)                                                                                            Ano do lançamento            OPERACIONAL                        —
PCLOGLANCAMENTO    CODFILIALIMPORT   VARCHAR2(2)                                                       Filial de Importação pela 2123. Lançamentos Contábeis.            OPERACIONAL                        —
PCLOGLANCAMENTO   CODFUNCALTERACAO   NUMBER(8,0)                                                                                           Código funcionário            OPERACIONAL                        —
PCLOGLANCAMENTO  CODFUNCINTEGRACAO   NUMBER(8,0)                                                                                 Cód. Funcionário integração.            OPERACIONAL                        —
PCLOGLANCAMENTO        CODGRUPOBEM   NUMBER(6,0)                                      Campo usando para rastrear o código do grupo do bem, ativo imobilizado.            OPERACIONAL                        —
PCLOGLANCAMENTO   CODLOGINTEGRACAO  NUMBER(38,0)                                                                                        Código log integração            OPERACIONAL                        —
PCLOGLANCAMENTO        CODPARCEIRO   NUMBER(8,0)                                                     Código do parceiro que foi feito o lançamento financeiro            OPERACIONAL                        —
PCLOGLANCAMENTO      CODPLANOCONTA   NUMBER(5,0)                                                                                    Código do plano de contas            OPERACIONAL                        —
PCLOGLANCAMENTO        COMPORFCONT   VARCHAR2(2)                                                                                     Lançamento compõe FCONT.            OPERACIONAL                        —
PCLOGLANCAMENTO         CONCILIADO   VARCHAR2(1)                                                               Indica se o lançamento esta ou não conciliado.            OPERACIONAL                        —
PCLOGLANCAMENTO     DATAINTEGRACAO          DATE                                                                                             Data integração.            OPERACIONAL                        —
PCLOGLANCAMENTO          ENCERRADO       CHAR(1)                                                                                     Indica se esta encerrado            OPERACIONAL                        —
PCLOGLANCAMENTO           EXCLUIDO       CHAR(1)                                                                                      Indica se esta excluido            OPERACIONAL                        —
PCLOGLANCAMENTO     LOTEIMPORTACAO  NUMBER(10,0) Campo usando para rastrear um lote de importação feito pela rotina 2127, este valor vem da DFSEQ_IMPCONTABIL            OPERACIONAL                        —
PCLOGLANCAMENTO     LOTEINTEGRACAO  NUMBER(22,0) Campo usando para rastrear um lote de importação feito pela rotina 2127, este valor vem da DFSEQ_IMPCONTABIL            OPERACIONAL                        —
PCLOGLANCAMENTO        MULTIFILIAL   VARCHAR2(1)                                                                                 Lançamento em multi-filiais.            OPERACIONAL                        —
PCLOGLANCAMENTO       TIPOPARCEIRO   VARCHAR2(2)                                                       Tipo do parceiro que foi feito o lançamento financeiro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*