# 📊 Tabela: PCMED_PROMOCAOPOLITICAS

### Estrutura de Colunas e Restrições

                 Tabela                   Coluna Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMED_PROMOCAOPOLITICAS                  TIPOREG  VARCHAR2(3)                                               Sem descrição            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS                   CODIGO  NUMBER(9,0)                           Descricao coluna CODIGO            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS                 PERCDESC NUMBER(10,4)                                               Sem descrição            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS              PERCDESCFIN NUMBER(10,4)                                               Sem descrição            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS               PERCOMMINT NUMBER(10,4)                                               Sem descrição            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS                PERCOMREP NUMBER(10,4)                                               Sem descrição            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS                PERCOMEXT NUMBER(10,4)                                               Sem descrição            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS                PRECOFIXO NUMBER(18,6)                                               Sem descrição            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS              OBRIGATORIO  VARCHAR2(1)                                               Sem descrição            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS                    QTKIT NUMBER(10,4)                                               Sem descrição            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS            QTOBRIGATORIO NUMBER(10,4)                                               Sem descrição            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS PARTICIPACOMISSGARANTIDA  VARCHAR2(1)                                               Sem descrição            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS          PERCDESCBASERCA NUMBER(10,4)                                               Sem descrição            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS      CODIGOINTEGRACAOWMS VARCHAR2(20)                                               Sem descrição            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS     VLDESCCMVPROMOCAOMED NUMBER(18,6)                                               Sem descrição            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS                  NUMLOTE VARCHAR2(50)                                   Lote Fabricação            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS          INICIOINTERVALO NUMBER(10,4)                     Inicio Intervalo Quantidade\t            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS             FIMINTERVALO NUMBER(10,4)                          Fim Intervalo Quantidade            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS                VALORCOTA NUMBER(18,2)                                     Valor da Cota            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS   CONSIDERACALCGIROMEDIC  VARCHAR2(1)                                 Considera no Giro            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS     CREDITASOBREPOLITICA  VARCHAR2(1)                        Credita conta corrente rca            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS           BASECREDDEBRCA  VARCHAR2(1) Realiza debito e credito de conta corrente do rca            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS                 DTINICIO         DATE                                      Data Inicial            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS                    DTFIM         DATE                                        Data Final            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS  PERMITIRAUMENTARQTDEKIT  VARCHAR2(1)             Permitir aumentar a quantidade do kit            OPERACIONAL                        —
PCMED_PROMOCAOPOLITICAS     REGRAALTERARDESCONTO  VARCHAR2(1)              Regra de Alteração do Desconto/Preço            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*