# 📊 Tabela: PCDOCI

### Estrutura de Colunas e Restrições

Tabela    Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDOCI CODFISCAL  VARCHAR2(6)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCDOCI     SECAO  VARCHAR2(1)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCDOCI     LINHA  NUMBER(4,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCDOCI    COLUNA  NUMBER(4,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCDOCI TIPOCAMPO  VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCDOCI   TAMANHO  NUMBER(4,0)                 Sem descrição            OPERACIONAL                        —
PCDOCI  DECIMAIS  NUMBER(2,0)                 Sem descrição            OPERACIONAL                        —
PCDOCI     TEXTO VARCHAR2(75)                 Sem descrição            OPERACIONAL                        —
PCDOCI   TIPODOC  VARCHAR2(3)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCDOCI    CODDOC  NUMBER(8,0)                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*