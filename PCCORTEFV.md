# 📊 Tabela: PCCORTEFV

### Estrutura de Colunas e Restrições

   Tabela            Coluna Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCORTEFV         NUMPEDRCA NUMBER(10,0)                Número do pedido do palm            OPERACIONAL                        —
PCCORTEFV            NUMPED NUMBER(10,0)             Número do pedido do Winthor            OPERACIONAL                        —
PCCORTEFV           CODUSUR  NUMBER(4,0)                           Código do rca            OPERACIONAL                        —
PCCORTEFV            CODCLI  NUMBER(6,0)                       Código do cliente            OPERACIONAL                        —
PCCORTEFV DTABERTURAPEDPALM         DATE                  Data do pedido no palm            OPERACIONAL                        —
PCCORTEFV           CODPROD  NUMBER(6,0)                       Código do produto            OPERACIONAL                        —
PCCORTEFV       CODAUXILIAR NUMBER(20,0)                        Código de barras            OPERACIONAL                        —
PCCORTEFV            NUMSEQ NUMBER(20,0)                               Sequencia            OPERACIONAL                        —
PCCORTEFV             QTANT NUMBER(20,6)            Quantidade anterior ao corte            OPERACIONAL                        —
PCCORTEFV           QTCORTE NUMBER(20,6)                      Quantidade cortada            OPERACIONAL                        —
PCCORTEFV           DTCORTE         DATE                           Data do corte            OPERACIONAL                        —
PCCORTEFV      CODFUNCCORTE VARCHAR2(80)       Código do Usuario que fez o corte            OPERACIONAL                        —
PCCORTEFV          PROGRAMA VARCHAR2(80) Código da rotina onde foi feito o corte            OPERACIONAL                        —
PCCORTEFV           MAQUINA VARCHAR2(80)          Máquina onde foi feito o corte            OPERACIONAL                        —
PCCORTEFV         CODFILIAL  VARCHAR2(2)              Código da Filial do pedido            OPERACIONAL                        —
PCCORTEFV   CODFILIALRETIRA  VARCHAR2(2)         Código da Filial retira do item            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*