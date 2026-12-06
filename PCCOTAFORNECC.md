# 📊 Tabela: PCCOTAFORNECC

### Estrutura de Colunas e Restrições

       Tabela         Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOTAFORNECC     NUMCOTACAO NUMBER(10,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOTAFORNECC   CODCOMPRADOR  NUMBER(8,0)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECC CODSOLICITANTE  NUMBER(6,0)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECC    DATAGERACAO         DATE                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECC     DTVALIDADE         DATE                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECC      CODFILIAL  VARCHAR2(2)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECC         STATUS  VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCCOTAFORNECC     DTEXCLUSAO         DATE                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*