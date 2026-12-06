# 📊 Tabela: PCDOCC

### Estrutura de Colunas e Restrições

Tabela      Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDOCC   CODFISCAL  VARCHAR2(6)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCDOCC    OPERACAO VARCHAR2(40)                 Sem descrição            OPERACIONAL                        —
PCDOCC   NUMLINHAS  NUMBER(4,0)                 Sem descrição            OPERACIONAL                        —
PCDOCC       LETRA  VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCDOCC ESPACAMENTO  VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCDOCC       SERIE  VARCHAR2(3)                 Sem descrição            OPERACIONAL                        —
PCDOCC  QTMAXITENS  NUMBER(2,0)                 Sem descrição            OPERACIONAL                        —
PCDOCC   TIPOPRECO  VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCDOCC  IMPRESSORA VARCHAR2(15)                 Sem descrição            OPERACIONAL                        —
PCDOCC     TIPODOC  VARCHAR2(3)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCDOCC      CODDOC  NUMBER(8,0)                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*