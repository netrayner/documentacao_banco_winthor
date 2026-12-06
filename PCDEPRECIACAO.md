# 📊 Tabela: PCDEPRECIACAO

### Estrutura de Colunas e Restrições

       Tabela                      Coluna Tipo/Tamanho                                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDEPRECIACAO                   CODFILIAL  VARCHAR2(2)                                          Indica o código filial.    CHAVE PRIMÁRIA (PK)                        —
PCDEPRECIACAO              SEQDEPRECIACAO NUMBER(10,0)                              Indica a sequencial da depreciação.    CHAVE PRIMÁRIA (PK)                        —
PCDEPRECIACAO                         MES  NUMBER(2,0)                                         Indica o mês depreciado.    CHAVE PRIMÁRIA (PK)                        —
PCDEPRECIACAO                         ANO  NUMBER(4,0)                                         Indica o ano depreciado.    CHAVE PRIMÁRIA (PK)                        —
PCDEPRECIACAO                NUMTRANSACAO NUMBER(10,0)                                    Indica o número da transação.            OPERACIONAL                        —
PCDEPRECIACAO               TIPOTRANSACAO  VARCHAR2(2)                                      Indica o tipo da transação.            OPERACIONAL                        —
PCDEPRECIACAO                     CODPROD  NUMBER(6,0)                                          Indica o código do bem.            OPERACIONAL                        —
PCDEPRECIACAO          DATAULTDEPRECIACAO         DATE                             Indica a data da ultima depreciação.            OPERACIONAL                        —
PCDEPRECIACAO          VLRDEPRECACUMULADA NUMBER(18,2)                         Indica o valor da depreciação acumulado.            OPERACIONAL                        —
PCDEPRECIACAO                    VALORBEM NUMBER(18,2)                                           Indica o valor do bem.            OPERACIONAL                        —
PCDEPRECIACAO                VLRDEPRECMES NUMBER(18,2)                                Indica o valor depreciado do mês.            OPERACIONAL                        —
PCDEPRECIACAO                    BEMSALVO  VARCHAR2(1)                                   Indica se o calculo foi salvo.            OPERACIONAL                        —
PCDEPRECIACAO           NUMLANCTOCONTABIL NUMBER(38,0)                                     Indica número do lançamento.            OPERACIONAL                        —
PCDEPRECIACAO          QTDDIASDEPRECIADOS  NUMBER(6,0)                                  Quantidade de dias depreciados.            OPERACIONAL                        —
PCDEPRECIACAO         SEQBENSPATRIMONIAIS NUMBER(10,0)                                Sequência do bem individualizado.            OPERACIONAL                        —
PCDEPRECIACAO           VALORCORRIGIDOBEM NUMBER(18,2)                                  Indica o Valor corrigido do bem            OPERACIONAL                        —
PCDEPRECIACAO VLRDEPRECACUMULADACORRIGIDO NUMBER(18,2)      Indica o valor da depreciação acumulado do valor corrigido.            OPERACIONAL                        —
PCDEPRECIACAO       VLRDEPRECMESCORRIGIDO NUMBER(18,2) Indica o valor depreciado do mês sobre o valor corrigido do bem.            OPERACIONAL                        —
PCDEPRECIACAO  NUMLANCTOCONTABILCORRIGIDO NUMBER(38,0)                     Núm. Lançamento contábil por Valor Corrigido            OPERACIONAL                        —
PCDEPRECIACAO  NUMLANCTOCONTABILATRIBUIDO NUMBER(38,0)                     Núm. Lançamento contábil por Valor Atribuído            OPERACIONAL                        —
PCDEPRECIACAO           VALORATRIBUIDOBEM NUMBER(18,2)                                  Indica o Valor Atribuído do bem            OPERACIONAL                        —
PCDEPRECIACAO VLRDEPRECACUMULADAATRIBUIDO NUMBER(18,2)      Indica o valor da depreciação acumulado do valor atribuído.            OPERACIONAL                        —
PCDEPRECIACAO       VLRDEPRECMESATRIBUIDO NUMBER(18,2) Indica o valor depreciado do mês sobre o valor atribuído do bem.            OPERACIONAL                        —
PCDEPRECIACAO         TIPOCALCDEPRECIACAO  VARCHAR2(2)                                    Tipo do cáculo de depreciação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*