# 📊 Tabela: PCLOGNUMEROSERIE

### Estrutura de Colunas e Restrições

          Tabela       Coluna Tipo/Tamanho   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGNUMEROSERIE    CODFILIAL  VARCHAR2(2)      CODIGO DA FILIAL            OPERACIONAL                        —
PCLOGNUMEROSERIE      CODPROD  NUMBER(6,0)     CODIGO DO PRODUTO            OPERACIONAL                        —
PCLOGNUMEROSERIE         DATA         DATE      Data de cadastro            OPERACIONAL                        —
PCLOGNUMEROSERIE      NUMLOTE VARCHAR2(15)        NUMERO DO LOTE            OPERACIONAL                        —
PCLOGNUMEROSERIE     NUMSERIE VARCHAR2(60)       NUMERO DE SERIE            OPERACIONAL                        —
PCLOGNUMEROSERIE     BLOQUEIO  VARCHAR2(1)        BLOQUEIO ATUAL            OPERACIONAL                        —
PCLOGNUMEROSERIE  BLOQUEIOANT  VARCHAR2(1)     BLOQUEIO ANTERIOR            OPERACIONAL                        —
PCLOGNUMEROSERIE       AVARIA  VARCHAR2(1)          Avaria atual            OPERACIONAL                        —
PCLOGNUMEROSERIE    AVARIAANT  VARCHAR2(1)       Avaria anterior            OPERACIONAL                        —
PCLOGNUMEROSERIE    RESERVADA  VARCHAR2(1)         Reserva atual            OPERACIONAL                        —
PCLOGNUMEROSERIE RESERVADAANT  VARCHAR2(1)      Reserva anterior            OPERACIONAL                        —
PCLOGNUMEROSERIE    ROTINACAD VARCHAR2(80)    Rotina de cadastro            OPERACIONAL                        —
PCLOGNUMEROSERIE      USUARIO VARCHAR2(80) Usuário de cadastro\t            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*