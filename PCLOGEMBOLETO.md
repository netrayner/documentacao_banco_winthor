# 📊 Tabela: PCLOGEMBOLETO

### Estrutura de Colunas e Restrições

       Tabela         Coluna  Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGEMBOLETO         CODLOG  NUMBER(10,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLOGEMBOLETO      DTGERACAO          DATE                 Sem descrição            OPERACIONAL                        —
PCLOGEMBOLETO      CODFILIAL   VARCHAR2(2)                 Sem descrição            OPERACIONAL                        —
PCLOGEMBOLETO      MATRICULA   NUMBER(8,0)                 Sem descrição            OPERACIONAL                        —
PCLOGEMBOLETO       CODBANCO   NUMBER(4,0)                 Sem descrição            OPERACIONAL                        —
PCLOGEMBOLETO    NOSSONUMERO  VARCHAR2(30)                 Sem descrição            OPERACIONAL                        —
PCLOGEMBOLETO      VLRBOLETO  NUMBER(10,2)                 Sem descrição            OPERACIONAL                        —
PCLOGEMBOLETO      QTTITULOS   NUMBER(5,0)                 Sem descrição            OPERACIONAL                        —
PCLOGEMBOLETO         ROTINA   NUMBER(6,0)                 Sem descrição            OPERACIONAL                        —
PCLOGEMBOLETO         DUPLIC  NUMBER(10,0)                 Sem descrição            OPERACIONAL                        —
PCLOGEMBOLETO          PREST   VARCHAR2(2)                 Sem descrição            OPERACIONAL                        —
PCLOGEMBOLETO         CODCLI   NUMBER(6,0)                 Sem descrição            OPERACIONAL                        —
PCLOGEMBOLETO        MAQUINA  VARCHAR2(80)                 Sem descrição            OPERACIONAL                        —
PCLOGEMBOLETO USUARIOMAQUINA VARCHAR2(100)                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*