# 📊 Tabela: PCREGIAO

### Estrutura de Colunas e Restrições

  Tabela             Coluna Tipo/Tamanho                                                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCREGIAO          NUMREGIAO  NUMBER(4,0)                                                                                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCREGIAO             REGIAO VARCHAR2(40)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO           PERFRETE  NUMBER(8,4)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO                 UF  VARCHAR2(2)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO          VLFRETEKG NUMBER(10,4)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO          CODFILIAL  VARCHAR2(2)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO           SEGMENTO  VARCHAR2(1)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO  PERFRETETERCEIROS  NUMBER(8,4)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO   PERFRETEESPECIAL  NUMBER(8,4)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO             STATUS  VARCHAR2(1)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO             TAREPF  VARCHAR2(1)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO          REGIAOZFM  VARCHAR2(1)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO     PERFRETECONHEC  NUMBER(8,4)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO         VLMINFATBK NUMBER(14,6)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO         VLMINFATCH NUMBER(14,6)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO          EXPORTAFV  NUMBER(1,0)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO          NUMTABELA VARCHAR2(20)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO CODESTABELECIMENTO  VARCHAR2(3)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO        ATUALIZAF11  VARCHAR2(1)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO                OBS VARCHAR2(60)                                 Campo para informar observações importantes sobre a Região.             OPERACIONAL                        —
PCREGIAO    VLFRETEKGPADRAO NUMBER(10,4) Valor de Frete Kg por Região, que será gravado na Tabela de Preço (PCTABPR.VLACRESFRETEKG).             OPERACIONAL                        —
PCREGIAO     VLFRETEKGVENDA NUMBER(10,4)                                                               Valor de Venda Kg por Região.             OPERACIONAL                        —
PCREGIAO         VLMINVENDA NUMBER(18,6)                                        Valor mínimo de venda para cálculo da taxa de entrega            OPERACIONAL                        —
PCREGIAO            VLTXENT NUMBER(18,6)                                                                     Valor da taxa de entrega            OPERACIONAL                        —
PCREGIAO   CODREPRESENTANTE  VARCHAR2(4)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO         DTMXSALTER         DATE                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO             SYNCFV  VARCHAR2(1)                                                                                          Sem descrição            OPERACIONAL                        —
PCREGIAO       USAECOMMERCE  VARCHAR2(1)                            Define se os preços da região serão exportados para o E-Commerce.            OPERACIONAL                        —
PCREGIAO          DTALTERC5 TIMESTAMP(6)                                                                            Data de alteração            OPERACIONAL                        —
PCREGIAO        DTALTERACAO TIMESTAMP(6)  Data e hora de alteração preenchido caso algum registro seja alterado ou excluído na tabela            OPERACIONAL                        —
PCREGIAO          DTCRIACAO TIMESTAMP(6)                                                Data e hora de criação de registro na tabela.            OPERACIONAL                        —
PCREGIAO        TIPOEMPRESA  VARCHAR2(4)                                                                    Indica o tipo da empresa.            OPERACIONAL                        —
PCREGIAO           ORGAOPUB  VARCHAR2(1)                                                                        Tipo de Órgão Público            OPERACIONAL                        —
PCREGIAO       CONTRIBUINTE  VARCHAR2(1)                                                                                 Contribuinte            OPERACIONAL                        —
PCREGIAO    CONSUMIDORFINAL  VARCHAR2(1)                                                                             Consumidor Final            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*