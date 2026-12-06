# 📊 Tabela: PCITEMROLO

### Estrutura de Colunas e Restrições

    Tabela    Coluna Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCITEMROLO CODFILIAL  VARCHAR2(2)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCITEMROLO   NUMROLO VARCHAR2(10)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCITEMROLO   CODPROD  NUMBER(6,0)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCITEMROLO        QT NUMBER(16,3)                                  Sem descrição            OPERACIONAL                        —
PCITEMROLO   NUMORCA NUMBER(10,0)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCITEMROLO    NUMPED NUMBER(10,0)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCITEMROLO    NUMSEQ NUMBER(20,0)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCITEMROLO   NUMLOTE VARCHAR2(15)             Indica o número do lote.            OPERACIONAL                        —
PCITEMROLO    DTVENC         DATE Indica a data de vencimento do lote.            OPERACIONAL                        —
PCITEMROLO    CODCOR NUMBER(10,0)                        Código da Cor            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*