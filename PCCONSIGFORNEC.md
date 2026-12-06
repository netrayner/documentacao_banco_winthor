# 📊 Tabela: PCCONSIGFORNEC

### Estrutura de Colunas e Restrições

        Tabela      Coluna Tipo/Tamanho                                                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONSIGFORNEC   CODFORNEC  NUMBER(6,0)                                                                                     Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCONSIGFORNEC NUMTRANSENT NUMBER(10,0)                                                                                     Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCONSIGFORNEC     CODPROD  NUMBER(6,0)                                                                                     Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCONSIGFORNEC       DTENT         DATE                                                                                     Sem descrição            OPERACIONAL                        —
PCCONSIGFORNEC          QT NUMBER(14,4)                                                                                     Sem descrição            OPERACIONAL                        —
PCCONSIGFORNEC    QTDEVFAT NUMBER(14,4)                                                                                     Sem descrição            OPERACIONAL                        —
PCCONSIGFORNEC    DTCANCEL         DATE                                                                                     Sem descrição            OPERACIONAL                        —
PCCONSIGFORNEC   CODFILIAL  VARCHAR2(2)                                                                                     Sem descrição            OPERACIONAL                        —
PCCONSIGFORNEC      NUMSEQ NUMBER(20,0) Seqüencial para identificar quando um item é inserido mais de uma vez na mesma entrada.    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*