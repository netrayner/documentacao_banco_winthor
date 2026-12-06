# 📊 Tabela: PCMOVROTACLI

### Estrutura de Colunas e Restrições

      Tabela          Coluna Tipo/Tamanho                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVROTACLI         CODROTA NUMBER(13,0)      Código do RCA possuidor das rotas antes a transferência            OPERACIONAL                        —
PCMOVROTACLI         CODUSUR  NUMBER(4,0)                                                Código do rca            OPERACIONAL                        —
PCMOVROTACLI       DIASEMANA VARCHAR2(10)                                                Dia da semana            OPERACIONAL                        —
PCMOVROTACLI          CODCLI  NUMBER(6,0)                                            Código do cliente            OPERACIONAL                        —
PCMOVROTACLI       SEQUENCIA  NUMBER(4,0)                                          Sequência da visita            OPERACIONAL                        —
PCMOVROTACLI   PERIODICIDADE VARCHAR2(10)                                      Periodicidade da visita            OPERACIONAL                        —
PCMOVROTACLI       NUMSEMANA  NUMBER(4,0)                            Número referente ao dia da semana            OPERACIONAL                        —
PCMOVROTACLI     VLMETAVENDA NUMBER(14,2)                                       Valor da meta de venda            OPERACIONAL                        —
PCMOVROTACLI             OBS VARCHAR2(60)                                       Observação do vendedor            OPERACIONAL                        —
PCMOVROTACLI     CICLOVISITA  NUMBER(4,0)                                              Ciclo de visita            OPERACIONAL                        —
PCMOVROTACLI      HORAVISITA  NUMBER(2,0)                                               Hora da visita            OPERACIONAL                        —
PCMOVROTACLI    MINUTOVISITA  NUMBER(2,0)                                             Minuto da visita            OPERACIONAL                        —
PCMOVROTACLI            SEQ1  NUMBER(4,0)                                 Sequencia semana e quinzenal            OPERACIONAL                        —
PCMOVROTACLI            SEQ2  NUMBER(4,0)                                 Sequencia semana e quinzenal            OPERACIONAL                        —
PCMOVROTACLI            SEQ3  NUMBER(4,0)                                       Código do dia da semna            OPERACIONAL                        —
PCMOVROTACLI         DATAREF         DATE                                           Data de referência            OPERACIONAL                        —
PCMOVROTACLI         NUMZONA  NUMBER(4,0)                                               Número da zona            OPERACIONAL                        —
PCMOVROTACLI         DTFINAL         DATE                                                  Data incial            OPERACIONAL                        —
PCMOVROTACLI        DTINICIO         DATE                                                   Data final            OPERACIONAL                        —
PCMOVROTACLI    DTVISITAPROG         DATE                       Data original programada para a visita            OPERACIONAL                        —
PCMOVROTACLI    DTPROXVISITA         DATE                       Data para qual foi reagendada a visita            OPERACIONAL                        —
PCMOVROTACLI      DTJUSTIFIC         DATE                  Data da justificativa de não visita / venda            OPERACIONAL                        —
PCMOVROTACLI        DTPEDIDO         DATE                             Data do último pedido do cliente            OPERACIONAL                        —
PCMOVROTACLI        DTCANCEL         DATE                   Data de cancelamento do registro de rotas.            OPERACIONAL                        —
PCMOVROTACLI DTULTVISITAPREV         DATE      Recebe o valor do campo DTPROXVISITA antes da alteração            OPERACIONAL                        —
PCMOVROTACLI      TIPOVISITA  VARCHAR2(1)                                 Recebe uma lista de valores:            OPERACIONAL                        —
PCMOVROTACLI       CODVISITA NUMBER(10,0)   Recebe o mesmo valor do campo CODVISITA da tabela PCVISITA            OPERACIONAL                        —
PCMOVROTACLI        QTPEDIDO  NUMBER(2,0) Registra a quantidade de vendas realizadas em uma mesma data            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*