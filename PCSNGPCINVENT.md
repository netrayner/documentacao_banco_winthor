# 📊 Tabela: PCSNGPCINVENT

### Estrutura de Colunas e Restrições

       Tabela     Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSNGPCINVENT  CODFILIAL  VARCHAR2(2)    Código da Filial    CHAVE PRIMÁRIA (PK)                        —
PCSNGPCINVENT    CODPROD  NUMBER(6,0)   Código do Produto    CHAVE PRIMÁRIA (PK)                        —
PCSNGPCINVENT    NUMLOTE VARCHAR2(15)      Número do Lote    CHAVE PRIMÁRIA (PK)                        —
PCSNGPCINVENT QUANTIDADE NUMBER(20,6)          Quantidade            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*