# 📊 Tabela: PCAVULSA

### Estrutura de Colunas e Restrições

  Tabela         Coluna  Tipo/Tamanho                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAVULSA        CODPROD   NUMBER(6,0)                                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAVULSA             QT  NUMBER(20,8)                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA        CODOPER   VARCHAR2(2)                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA          NUMOP   NUMBER(8,0)                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA       CODCONTA  NUMBER(10,0)                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA        NUMLOTE  VARCHAR2(15)                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA NUMTRANSAVULSA  NUMBER(10,0)                                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAVULSA          PUNIT  NUMBER(18,6)                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA    CODFUNCLANC   NUMBER(8,0)                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA   CODFUNCBAIXA   NUMBER(8,0)                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA         DTLANC          DATE                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA        DTBAIXA          DATE                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA      CODFILIAL   VARCHAR2(2)                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA         NUMSEQ   NUMBER(6,0)                                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAVULSA       DTCANCEL          DATE                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA            OBS VARCHAR2(100)                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA        NUMLANC   NUMBER(8,0)                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA     QTANTERIOR  NUMBER(20,8)                                                         Sem descrição            OPERACIONAL                        —
PCAVULSA    CODDEPOSITO  NUMBER(10,0) Código do depósito onde o estoque esta armazenado na filial            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*