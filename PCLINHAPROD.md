# 📊 Tabela: PCLINHAPROD

### Estrutura de Colunas e Restrições

     Tabela            Coluna  Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLINHAPROD          CODLINHA   NUMBER(6,0)                                      Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLINHAPROD         DESCRICAO  VARCHAR2(40)                                      Sem descrição            OPERACIONAL                        —
PCLINHAPROD         CODFILIAL   VARCHAR2(2)                                      Sem descrição            OPERACIONAL                        —
PCLINHAPROD NUMDIASTRABSEMANA   NUMBER(4,0)                                      Sem descrição            OPERACIONAL                        —
PCLINHAPROD       NUMTURNODIA   NUMBER(4,0)                                      Sem descrição            OPERACIONAL                        —
PCLINHAPROD     HORASPORTURNO   NUMBER(4,0)                                      Sem descrição            OPERACIONAL                        —
PCLINHAPROD   NUMPESSOASTURNO   NUMBER(4,0)                                      Sem descrição            OPERACIONAL                        —
PCLINHAPROD      CODLINHAPROD   NUMBER(6,0)                                      Sem descrição            OPERACIONAL                        —
PCLINHAPROD       PRAZOMAXIMO   NUMBER(4,0)                                      Sem descrição            OPERACIONAL                        —
PCLINHAPROD               OBS VARCHAR2(100) Indica a observação da linha de produto.            OPERACIONAL                        —
PCLINHAPROD        DTMXSALTER          DATE                                      Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*