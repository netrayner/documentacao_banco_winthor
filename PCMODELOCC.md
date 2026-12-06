# 📊 Tabela: PCMODELOCC

### Estrutura de Colunas e Restrições

    Tabela          Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMODELOCC  CODCENTROCUSTO  NUMBER(5,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMODELOCC  CODREDUZIDO_CC  VARCHAR2(6)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMODELOCC     CODCONTA_CC VARCHAR2(20)                 Sem descrição            OPERACIONAL                        —
PCMODELOCC      NOME_CONTA VARCHAR2(50)                 Sem descrição            OPERACIONAL                        —
PCMODELOCC ULT_CODREDUZIDO  NUMBER(5,0)                 Sem descrição            OPERACIONAL                        —
PCMODELOCC   RECEBE_LANCTO      CHAR(1)                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*