# 📊 Tabela: PCCODFABRICA

### Estrutura de Colunas e Restrições

      Tabela          Coluna  Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCODFABRICA         CODPROD   NUMBER(6,0)                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCODFABRICA       CODFORNEC   NUMBER(6,0)                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCODFABRICA          CODFAB  VARCHAR2(30)                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCODFABRICA       TIPOFATOR   VARCHAR2(1)                          Sem descrição            OPERACIONAL                        —
PCCODFABRICA FATORAUTOMATICO   VARCHAR2(1) Se é fator automático ou não            OPERACIONAL                        —
PCCODFABRICA           FATOR NUMBER(22,15)                          Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*