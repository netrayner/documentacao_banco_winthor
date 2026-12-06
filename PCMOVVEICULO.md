# 📊 Tabela: PCMOVVEICULO

### Estrutura de Colunas e Restrições

      Tabela           Coluna  Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVVEICULO       CODVEICULO   NUMBER(4,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMOVVEICULO     CODMOTORISTA   NUMBER(8,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMOVVEICULO   DTSAIDAVEICULO          DATE                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMOVVEICULO        DTRETORNO          DATE                 Sem descrição            OPERACIONAL                        —
PCMOVVEICULO    QTCOMBUSTIVEL  NUMBER(18,6)                 Sem descrição            OPERACIONAL                        —
PCMOVVEICULO    VLCOMBUSTIVEL   NUMBER(8,4)                 Sem descrição            OPERACIONAL                        —
PCMOVVEICULO        KMINICIAL  NUMBER(12,2)                 Sem descrição            OPERACIONAL                        —
PCMOVVEICULO          KMFINAL  NUMBER(12,2)                 Sem descrição            OPERACIONAL                        —
PCMOVVEICULO   HISTORICOSAIDA VARCHAR2(240)                 Sem descrição            OPERACIONAL                        —
PCMOVVEICULO HISTORICORETORNO VARCHAR2(240)                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*