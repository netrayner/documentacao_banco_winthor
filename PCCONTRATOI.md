# 📊 Tabela: PCCONTRATOI

### Estrutura de Colunas e Restrições

     Tabela             Coluna  Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONTRATOI        CODCONTRATO   NUMBER(6,0)                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCONTRATOI            CODPROD   NUMBER(6,0)                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCONTRATOI                 QT  NUMBER(20,6)                                        Sem descrição            OPERACIONAL                        —
PCCONTRATOI            PTABELA  NUMBER(18,6)                                        Sem descrição            OPERACIONAL                        —
PCCONTRATOI         CODPRODCLI  NUMBER(10,0)                                        Sem descrição            OPERACIONAL                        —
PCCONTRATOI       PRAZOENTREGA   NUMBER(6,0)                                        Sem descrição            OPERACIONAL                        —
PCCONTRATOI              QTMIN  NUMBER(20,6)                                        Sem descrição            OPERACIONAL                        —
PCCONTRATOI             NUMSEQ   NUMBER(4,0)                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCONTRATOI      PRODDESCRICAO VARCHAR2(300) Indica a descrição do produto no contrato.            OPERACIONAL                        —
PCCONTRATOI         QTDEMINIMA   NUMBER(8,0)          Qtde mínima para venda do produto            OPERACIONAL                        —
PCCONTRATOI PRODDESCRICAODANFE VARCHAR2(500)                    Descrição produto Danfe            OPERACIONAL                        —
PCCONTRATOI          CODEDITAL   NUMBER(9,0)                           Código do edital            OPERACIONAL                        —
PCCONTRATOI               LOTE  VARCHAR2(10)                             Lote do edital            OPERACIONAL                        —
PCCONTRATOI        NUMERO_ITEM   NUMBER(9,0)                   Numero do item do Edital            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*