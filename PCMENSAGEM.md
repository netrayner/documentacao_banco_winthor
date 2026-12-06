# 📊 Tabela: PCMENSAGEM

### Estrutura de Colunas e Restrições

    Tabela           Coluna  Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMENSAGEM      CODMENSAGEM   NUMBER(8,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMENSAGEM              SID  NUMBER(10,0)                 Sem descrição            OPERACIONAL                        —
PCMENSAGEM        REMETENTE  VARCHAR2(20)                 Sem descrição            OPERACIONAL                        —
PCMENSAGEM         MENSAGEM VARCHAR2(200)                 Sem descrição            OPERACIONAL                        —
PCMENSAGEM MAQUINAREMETENTE  VARCHAR2(20)                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*