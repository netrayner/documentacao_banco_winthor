# 📊 Tabela: PCMOTVISITA

### Estrutura de Colunas e Restrições

     Tabela     Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOTVISITA  CODMOTIVO  NUMBER(6,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMOTVISITA  DESCRICAO VARCHAR2(40)                 Sem descrição            OPERACIONAL                        —
PCMOTVISITA TIPOMOTIVO  VARCHAR2(1)         Tipo Motivo            OPERACIONAL                        —
PCMOTVISITA DTMXSALTER         DATE                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*