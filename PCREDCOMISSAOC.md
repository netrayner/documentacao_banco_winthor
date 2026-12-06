# 📊 Tabela: PCREDCOMISSAOC

### Estrutura de Colunas e Restrições

        Tabela        Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCREDCOMISSAOC  CODREDCOMISS  NUMBER(6,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCREDCOMISSAOC     DESCRICAO VARCHAR2(40)                 Sem descrição            OPERACIONAL                        —
PCREDCOMISSAOC      DTINICIO         DATE                 Sem descrição            OPERACIONAL                        —
PCREDCOMISSAOC         DTFIM         DATE                 Sem descrição            OPERACIONAL                        —
PCREDCOMISSAOC TIPOREDCOMISS  VARCHAR2(2)                 Sem descrição            OPERACIONAL                        —
PCREDCOMISSAOC     CODFILIAL  VARCHAR2(2)                 Sem descrição            OPERACIONAL                        —
PCREDCOMISSAOC        CODCLI  NUMBER(6,0)                 Sem descrição            OPERACIONAL                        —
PCREDCOMISSAOC PERCREDCOMISS NUMBER(18,6)                 Sem descrição            OPERACIONAL                        —
PCREDCOMISSAOC   VLVENDAPREV NUMBER(12,2)                 Sem descrição            OPERACIONAL                        —
PCREDCOMISSAOC          OBS2 VARCHAR2(50)                 Sem descrição            OPERACIONAL                        —
PCREDCOMISSAOC           OBS VARCHAR2(50)                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*