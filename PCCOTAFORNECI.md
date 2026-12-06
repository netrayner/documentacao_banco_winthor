# 📊 Tabela: PCCOTAFORNECI

### Estrutura de Colunas e Restrições

       Tabela       Coluna  Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOTAFORNECI   NUMCOTACAO  NUMBER(10,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOTAFORNECI      CODPROD   NUMBER(6,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOTAFORNECI    CODFORNEC   NUMBER(6,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOTAFORNECI     CUSTOREP  NUMBER(18,6)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI       STATUS   VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI   DTEXCLUSAO          DATE                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI      UNIDADE  VARCHAR2(20)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI     QTCOTADA   NUMBER(6,0)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI           QT   NUMBER(6,0)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI        PUNIT  NUMBER(18,6)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI     DESCONTO  NUMBER(18,6)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI      VLTOTAL  NUMBER(18,6)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI    CONDPAGTO  VARCHAR2(20)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI        PRAZO  VARCHAR2(20)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI       FATMIN  VARCHAR2(20)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI        FRETE  VARCHAR2(20)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI     IMPOSTOS  VARCHAR2(20)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI DTVENCIMENTO          DATE                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI   DTVALIDADE          DATE                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI          OBS VARCHAR2(300)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECI        MARCA  VARCHAR2(20)                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*