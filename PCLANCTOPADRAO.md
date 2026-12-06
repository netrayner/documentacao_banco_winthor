# 📊 Tabela: PCLANCTOPADRAO

### Estrutura de Colunas e Restrições

        Tabela            Coluna  Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLANCTOPADRAO     CODLANCPADRAO  NUMBER(10,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLANCTOPADRAO NOME_LANCTOPADRAO  VARCHAR2(50)                 Sem descrição            OPERACIONAL                        —
PCLANCTOPADRAO     CODPLANOCONTA   NUMBER(5,0)                 Sem descrição            OPERACIONAL                        —
PCLANCTOPADRAO    CODREDUZIDO_CR   VARCHAR2(6)                 Sem descrição            OPERACIONAL                        —
PCLANCTOPADRAO    CODREDUZIDO_DB   VARCHAR2(6)                 Sem descrição            OPERACIONAL                        —
PCLANCTOPADRAO      CODHISTORICO   NUMBER(3,0)                 Sem descrição            OPERACIONAL                        —
PCLANCTOPADRAO   HISTORICO_COMPL VARCHAR2(200)                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*