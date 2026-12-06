# 📊 Tabela: PCGONDOLAC

### Estrutura de Colunas e Restrições

    Tabela      Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGONDOLAC NUMCONTAGEM  NUMBER(8,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCGONDOLAC  DTCONTAGEM         DATE                 Sem descrição            OPERACIONAL                        —
PCGONDOLAC     CODUSUR  NUMBER(4,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCGONDOLAC      CODCLI  NUMBER(6,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCGONDOLAC     CODCONC  VARCHAR2(4)                 Sem descrição            OPERACIONAL                        —
PCGONDOLAC HORAINICIAL  NUMBER(2,0)                 Sem descrição            OPERACIONAL                        —
PCGONDOLAC   HORAFINAL  NUMBER(2,0)                 Sem descrição            OPERACIONAL                        —
PCGONDOLAC   NUMVISITA NUMBER(10,0)    Numero da visita            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*