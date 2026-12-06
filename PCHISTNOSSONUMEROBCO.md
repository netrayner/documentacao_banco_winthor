# 📊 Tabela: PCHISTNOSSONUMEROBCO

### Estrutura de Colunas e Restrições

              Tabela             Coluna  Tipo/Tamanho                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHISTNOSSONUMEROBCO               DATA          DATE                               Data e hora da gravação            OPERACIONAL                        —
PCHISTNOSSONUMEROBCO            USUARIO VARCHAR2(100)                      Usuário que realizou a alteração            OPERACIONAL                        —
PCHISTNOSSONUMEROBCO            MAQUINA VARCHAR2(100)           Máquina do usuário que realizou a alteração            OPERACIONAL                        —
PCHISTNOSSONUMEROBCO             ROTINA VARCHAR2(100)                       Rotina que realizou a alteração            OPERACIONAL                        —
PCHISTNOSSONUMEROBCO      NUMTRANSVENDA  NUMBER(10,0)                          Número de transação da prest            OPERACIONAL                        —
PCHISTNOSSONUMEROBCO              PREST   VARCHAR2(2) Valor da prest que alterou informação do nosso número            OPERACIONAL                        —
PCHISTNOSSONUMEROBCO             CODCLI   NUMBER(6,0)                             Cliente associado a prest            OPERACIONAL                        —
PCHISTNOSSONUMEROBCO               TIPO  VARCHAR2(20)                             Tipo(Geração / Alteração)            OPERACIONAL                        —
PCHISTNOSSONUMEROBCO  NOSSONUMEROANTIGO  VARCHAR2(30)                        Valor do nosso número anterior            OPERACIONAL                        —
PCHISTNOSSONUMEROBCO    NOSSONUMERONOVO  VARCHAR2(30)                           Valor do nosso número atual            OPERACIONAL                        —
PCHISTNOSSONUMEROBCO NOSSONUMERO2ANTIGO  VARCHAR2(30)                        Valor do nosso número anterior            OPERACIONAL                        —
PCHISTNOSSONUMEROBCO   NOSSONUMERO2NOVO  VARCHAR2(30)                           Valor do nosso número atual            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*