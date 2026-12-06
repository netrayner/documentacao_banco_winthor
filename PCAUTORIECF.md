# 📊 Tabela: PCAUTORIECF

### Estrutura de Colunas e Restrições

     Tabela           Coluna Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAUTORIECF        EXPORTADO  VARCHAR2(1)                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF NRAUTORIZACAOECF NUMBER(10,0)                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAUTORIECF        NUMPEDECF NUMBER(10,0)                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAUTORIECF        CODFUNCCX  NUMBER(8,0)                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAUTORIECF         NUMCAIXA  NUMBER(4,0)                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAUTORIECF       SERIEEQUIP VARCHAR2(30)                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAUTORIECF  DATAAUTORIZACAO         DATE                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAUTORIECF          CODUSUR  NUMBER(4,0)                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF           CODCLI  NUMBER(6,0)                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF          CODPROD NUMBER(10,0)                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF         CODPLPAG  NUMBER(4,0)                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF    PERCDESCAUTOR NUMBER(10,2)                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF         NUMCUPOM NUMBER(10,0)                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF  DATA_UTILIZACAO         DATE                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF    CODFUNCUTILIZ  NUMBER(8,0)                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF     STATUSUTILIZ  VARCHAR2(1)                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF      PVENDAATUAL NUMBER(10,2)                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF         PVENDIDO NUMBER(12,3)                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF    NRAUTORIZACAO NUMBER(10,0)                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF           NUMPED NUMBER(10,0)                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF        IMPORTADO  VARCHAR2(1)                                           Sem descrição            OPERACIONAL                        —
PCAUTORIECF        CODFILIAL  VARCHAR2(2)                  Código da filial da empresa.            OPERACIONAL                        —
PCAUTORIECF     DTEXPORTACAO         DATE Data em que a exportação do BD local ocorreu.            OPERACIONAL                        —
PCAUTORIECF  CODFUNCCADASTRO  NUMBER(8,0)                                           Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*