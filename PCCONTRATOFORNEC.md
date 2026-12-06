# 📊 Tabela: PCCONTRATOFORNEC

### Estrutura de Colunas e Restrições

          Tabela              Coluna Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONTRATOFORNEC           CODFILIAL  VARCHAR2(2)                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCONTRATOFORNEC           CODFORNEC  NUMBER(6,0)                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCONTRATOFORNEC             CODPROD  NUMBER(6,0)                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCONTRATOFORNEC         NUMCONTRATO VARCHAR2(60)                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCONTRATOFORNEC           DTINICIAL         DATE                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC             DTFINAL         DATE                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC              INDICE NUMBER(18,6)                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC          TIPOINDICE  VARCHAR2(1)                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC              DTLANC         DATE                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC           TIPOVERBA  VARCHAR2(1)                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC            CODCONTA NUMBER(10,0)                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC          PRAZOPAGTO NUMBER(10,0)                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC           HISTORICO VARCHAR2(60)                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC          SUPERVISOR VARCHAR2(40)                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC                NOME VARCHAR2(40)                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC                 CPF VARCHAR2(30)                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC                  RG VARCHAR2(30)                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC CALCVALORSEMIMPOSTO  VARCHAR2(1)                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC          DTEXCLUSAO         DATE                                       Sem descrição            OPERACIONAL                        —
PCCONTRATOFORNEC        CODTIPOVERBA NUMBER(10,0)         Indica o código do tipo da verba.            OPERACIONAL                        —
PCCONTRATOFORNEC         DESCONTOFIN  VARCHAR2(1) Indica se utiliza no desconto financeiro.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*