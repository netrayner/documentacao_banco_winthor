# 📊 Tabela: PCFERIADOFISCAL

### Estrutura de Colunas e Restrições

         Tabela          Coluna Tipo/Tamanho     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFERIADOFISCAL      CODFERIADO  NUMBER(6,0)       Codigo do feriado    CHAVE PRIMÁRIA (PK)                        —
PCFERIADOFISCAL     DESCFERIADO VARCHAR2(40)    Descricao do feriado            OPERACIONAL                        —
PCFERIADOFISCAL             DIA  NUMBER(2,0)                     dia            OPERACIONAL                        —
PCFERIADOFISCAL             MES  NUMBER(2,0)                     mês            OPERACIONAL                        —
PCFERIADOFISCAL             ANO  NUMBER(4,0)                     ano            OPERACIONAL                        —
PCFERIADOFISCAL CONSIDTODOSANOS  VARCHAR2(1) considera todos os anos            OPERACIONAL                        —
PCFERIADOFISCAL     TIPOFERIADO  VARCHAR2(1)            tipo feriado            OPERACIONAL                        —
PCFERIADOFISCAL       UFFERIADO  VARCHAR2(2)              uf feriado            OPERACIONAL                        —
PCFERIADOFISCAL       CODCIDADE  NUMBER(6,0)          cidade feriado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*