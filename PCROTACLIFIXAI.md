# 📊 Tabela: PCROTACLIFIXAI

### Estrutura de Colunas e Restrições

        Tabela         Coluna  Tipo/Tamanho                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCROTACLIFIXAI    CODROTAFIXA   NUMBER(8,0)          Código da rota faixa cliente            OPERACIONAL                        —
PCROTACLIFIXAI         CODCLI   NUMBER(8,0)                     Código do cliente            OPERACIONAL                        —
PCROTACLIFIXAI      SEQUENCIA   NUMBER(8,0)         Seqüência da faixa cadastrada            OPERACIONAL                        —
PCROTACLIFIXAI      DIASEMANA   VARCHAR2(1)                         Dia da semana            OPERACIONAL                        —
PCROTACLIFIXAI           HORA   VARCHAR2(2)                                  Hora            OPERACIONAL                        —
PCROTACLIFIXAI            MIN   VARCHAR2(2)                                Minuto            OPERACIONAL                        —
PCROTACLIFIXAI            MES   VARCHAR2(2)                            Mês do ano            OPERACIONAL                        —
PCROTACLIFIXAI         SEMANA   VARCHAR2(1)                         Semana do mês            OPERACIONAL                        —
PCROTACLIFIXAI      METAVENDA  NUMBER(12,2)                         Meta de venda            OPERACIONAL                        —
PCROTACLIFIXAI            OBS VARCHAR2(150) Observação do item da rota cadastrada            OPERACIONAL                        —
PCROTACLIFIXAI CODCOMPROMISSO   NUMBER(9,0)                                   Sem descrição            OPERACIONAL                        —
PCROTACLIFIXAI     DTMXSALTER          DATE                                   Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*