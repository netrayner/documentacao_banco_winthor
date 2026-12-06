# 📊 Tabela: PCLOGALTNUMEROSERIE

### Estrutura de Colunas e Restrições

             Tabela           Coluna Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGALTNUMEROSERIE        CODFILIAL  VARCHAR2(2)                            Código da Filial            OPERACIONAL                        —
PCLOGALTNUMEROSERIE          CODPROD  NUMBER(6,0)                           Código do produto            OPERACIONAL                        —
PCLOGALTNUMEROSERIE NUMSERIEANTERIOR VARCHAR2(60)                    Número de série anterior            OPERACIONAL                        —
PCLOGALTNUMEROSERIE    NUMSERIEATUAL VARCHAR2(60)                       Número de série atual            OPERACIONAL                        —
PCLOGALTNUMEROSERIE          DATAALT         DATE                    Data e hora de alteração            OPERACIONAL                        —
PCLOGALTNUMEROSERIE       CODFUNCALT  NUMBER(8,0)          Funcionário que alterou o registro            OPERACIONAL                        —
PCLOGALTNUMEROSERIE        ROTINAALT VARCHAR2(20)           Rotina responsável pela alteração            OPERACIONAL                        —
PCLOGALTNUMEROSERIE       ESTACAOALT VARCHAR2(40) Estação que efetuou a alteração do registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*