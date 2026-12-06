# 📊 Tabela: PCXMLEAN

### Estrutura de Colunas e Restrições

  Tabela          Coluna  Tipo/Tamanho   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCXMLEAN       CODFILIAL   VARCHAR2(2)         Código filial    CHAVE PRIMÁRIA (PK)                        —
PCXMLEAN       CODFORNEC   NUMBER(6,0) Código do fornecedor     CHAVE PRIMÁRIA (PK)                        —
PCXMLEAN         CODPROD   NUMBER(6,0)        Código produto    CHAVE PRIMÁRIA (PK)                        —
PCXMLEAN          EANXML  VARCHAR2(20)     Codigo EAN do xml    CHAVE PRIMÁRIA (PK)                        —
PCXMLEAN FATORAUTOMATICO   VARCHAR2(1)      Fator automatico            OPERACIONAL                        —
PCXMLEAN       TIPOFATOR   VARCHAR2(1)         Tipo do Fator            OPERACIONAL                        —
PCXMLEAN           FATOR NUMBER(22,15)    Fato de conversao             OPERACIONAL                        —

---
*Documentação gerada automaticamente.*