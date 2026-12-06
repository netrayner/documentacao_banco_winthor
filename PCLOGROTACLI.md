# 📊 Tabela: PCLOGROTACLI

### Estrutura de Colunas e Restrições

      Tabela          Coluna Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGROTACLI       MESANOREF         DATE                Data referência.            OPERACIONAL                        —
PCLOGROTACLI         CODUSUR  NUMBER(4,0)                  Codigo do RCA.            OPERACIONAL                        —
PCLOGROTACLI       DIASEMANA VARCHAR2(10)                  Dia da semana.            OPERACIONAL                        —
PCLOGROTACLI          CODCLI  NUMBER(6,0)              Código do cliente.            OPERACIONAL                        —
PCLOGROTACLI       SEQUENCIA  NUMBER(4,0)                      Sequência.            OPERACIONAL                        —
PCLOGROTACLI   PERIODICIDADE VARCHAR2(10)                  Periodicidade.            OPERACIONAL                        —
PCLOGROTACLI    DTPROXVISITA         DATE         Data da próxima visita.            OPERACIONAL                        —
PCLOGROTACLI       NUMSEMANA  NUMBER(4,0)               Número da semana.            OPERACIONAL                        —
PCLOGROTACLI     VLMETAVENDA NUMBER(14,2)        Valor da venda de venda.            OPERACIONAL                        —
PCLOGROTACLI             OBS VARCHAR2(60)                     Observação.            OPERACIONAL                        —
PCLOGROTACLI     CICLOVISITA  NUMBER(4,0)         Ciclo de visita do RCA.            OPERACIONAL                        —
PCLOGROTACLI      HORAVISITA  NUMBER(2,0)          Hora da visita do RCA.            OPERACIONAL                        —
PCLOGROTACLI    MINUTOVISITA  NUMBER(2,0)        Minuto da visita do RCA.            OPERACIONAL                        —
PCLOGROTACLI DTULTVISITAPREV         DATE Data da última visita prevista.            OPERACIONAL                        —
PCLOGROTACLI            SEQ1  NUMBER(4,0)                    Sequência 1.            OPERACIONAL                        —
PCLOGROTACLI            SEQ2  NUMBER(4,0)                    Sequência 2.            OPERACIONAL                        —
PCLOGROTACLI            SEQ3  NUMBER(4,0)                    Sequência 3.            OPERACIONAL                        —
PCLOGROTACLI         DATAREF         DATE             Data de referência.            OPERACIONAL                        —
PCLOGROTACLI         NUMZONA  NUMBER(4,0)                 Número da zona.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*