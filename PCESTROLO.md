# 📊 Tabela: PCESTROLO

### Estrutura de Colunas e Restrições

   Tabela    Coluna Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTROLO CODFILIAL  VARCHAR2(2)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCESTROLO   NUMROLO VARCHAR2(10)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCESTROLO   CODPROD  NUMBER(6,0)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCESTROLO        QT NUMBER(16,3)                                  Sem descrição            OPERACIONAL                        —
PCESTROLO   NUMLOTE VARCHAR2(15)             Indica o número do lote.            OPERACIONAL                        —
PCESTROLO    DTVENC         DATE Indica a data de vencimento do lote.            OPERACIONAL                        —
PCESTROLO    CODCOR NUMBER(10,0)                        Código da Cor            OPERACIONAL                        —
PCESTROLO  QTESTMIN NUMBER(22,8)               Qtde minima de estoque            OPERACIONAL                        —
PCESTROLO   OBSLOTE VARCHAR2(40)                   Observação do lote            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*