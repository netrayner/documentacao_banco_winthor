# 📊 Tabela: PCSALDO

### Estrutura de Colunas e Restrições

 Tabela                   Coluna Tipo/Tamanho                                                                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSALDO                CODFILIAL  VARCHAR2(2)                                                                                   Indica o código da filial.    CHAVE PRIMÁRIA (PK)                        —
PCSALDO            CODPLANOCONTA  NUMBER(5,0)                                                                          Indica o código do plano de contas.    CHAVE PRIMÁRIA (PK)                        —
PCSALDO                      MES  NUMBER(2,0)                                                                                  Indica o mês do lançamento.    CHAVE PRIMÁRIA (PK)                        —
PCSALDO                      ANO  NUMBER(4,0)                                                                                  Indica o ano do lançamento.    CHAVE PRIMÁRIA (PK)                        —
PCSALDO           CODREDUZIDO_PC VARCHAR2(12)                                                                                    Indica o código reduzido.    CHAVE PRIMÁRIA (PK)                        —
PCSALDO              VALORDEBITO NUMBER(22,2)                                                                                    Indica o valor do débito.            OPERACIONAL                        —
PCSALDO             VALORCREDITO NUMBER(22,2)                                                                                   Indica o valor do crédito.            OPERACIONAL                        —
PCSALDO       VLRDEBENCERRAMENTO NUMBER(22,2)                                                                          Indica o valor débito encerramento.            OPERACIONAL                        —
PCSALDO       VLRCREENCERRAMENTO NUMBER(22,2)                                                                         Indica o valor crédito encerramento.            OPERACIONAL                        —
PCSALDO             VLRDEBCONCIL NUMBER(22,2)                                                                          Indica o valor de débito conciliado            OPERACIONAL                        —
PCSALDO             VLRCRECONCIL NUMBER(22,2)                                                                         Indica o valor de crédito conciliado            OPERACIONAL                        —
PCSALDO VLRDEBCONCILENCERRAMENTO NUMBER(22,2)                                          Indica o valor de débito conciliado levando em conta o encerramento            OPERACIONAL                        —
PCSALDO VLRCRECONCILENCERRAMENTO NUMBER(22,2)                                         Indica o valor de crédito conciliado levando em conta o encerramento            OPERACIONAL                        —
PCSALDO           LOTEIMPORTACAO NUMBER(10,0) Campo usando para rastrear um lote de importação feito pela rotina 2127, este valor vem da DFSEQ_IMPCONTABIL            OPERACIONAL                        —
PCSALDO         CODCONFEXERCICIO  NUMBER(8,0)                                                                                          Código do Exercício            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*