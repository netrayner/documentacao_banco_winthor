# 📊 Tabela: PCCONFFILIAL

### Estrutura de Colunas e Restrições

      Tabela               Coluna Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFFILIAL            CODCONFIG  NUMBER(6,0)                                  Sem descrição            OPERACIONAL                        —
PCCONFFILIAL                  ANO  NUMBER(4,0)                                  Sem descrição            OPERACIONAL                        —
PCCONFFILIAL       CODGRUPOFILIAL  NUMBER(5,0)                                  Sem descrição            OPERACIONAL                        —
PCCONFFILIAL            CODFILIAL  VARCHAR2(2)                                  Sem descrição            OPERACIONAL                        —
PCCONFFILIAL          BLOQJANEIRO  VARCHAR2(1)             Bloqueia mês de Janeiro.            OPERACIONAL                        —
PCCONFFILIAL        BLOQFEVEREIRO  VARCHAR2(1)           Bloqueia mês de Fevereiro.            OPERACIONAL                        —
PCCONFFILIAL            BLOQMARCO  VARCHAR2(1)               Bloqueia mês de Março.            OPERACIONAL                        —
PCCONFFILIAL            BLOQABRIL  VARCHAR2(1)               Bloqueia mês de Abril.            OPERACIONAL                        —
PCCONFFILIAL             BLOQMAIO  VARCHAR2(1)                Bloqueia mês de Maio.            OPERACIONAL                        —
PCCONFFILIAL            BLOQJUNHO  VARCHAR2(1)               Bloqueia mês de Junho.            OPERACIONAL                        —
PCCONFFILIAL            BLOQJULHO  VARCHAR2(1)               Bloqueia mês de Julho.            OPERACIONAL                        —
PCCONFFILIAL           BLOQAGOSTO  VARCHAR2(1)              Bloqueia mês de Agosto.            OPERACIONAL                        —
PCCONFFILIAL         BLOQSETEMBRO  VARCHAR2(1)            Bloqueia mês de Setembro.            OPERACIONAL                        —
PCCONFFILIAL          BLOQOUTUBRO  VARCHAR2(1)             Bloqueia mês de Outubro.            OPERACIONAL                        —
PCCONFFILIAL         BLOQNOVEMBRO  VARCHAR2(1)            Bloqueia mês de Novembro.            OPERACIONAL                        —
PCCONFFILIAL         BLOQDEZEMBRO  VARCHAR2(1)            Bloqueia mês de Dezembro.            OPERACIONAL                        —
PCCONFFILIAL     CODCONFEXERCICIO  NUMBER(8,0)                  Código do Exercício            OPERACIONAL                        —
PCCONFFILIAL    DTINICIOEXERCICIO         DATE Data de Início do Exercício Contábil            OPERACIONAL                        —
PCCONFFILIAL       DTFIMEXERCICIO         DATE    Data de Fim do Exercício Contábil            OPERACIONAL                        —
PCCONFFILIAL     SITUACAOESPECIAL  NUMBER(8,0)       Situação especial do exercício            OPERACIONAL                        —
PCCONFFILIAL DATASITUACAOESPECIAL         DATE            Data da situação especial            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*