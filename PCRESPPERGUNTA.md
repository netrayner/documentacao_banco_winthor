# 📊 Tabela: PCRESPPERGUNTA

### Estrutura de Colunas e Restrições

        Tabela               Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRESPPERGUNTA          CODPESQUISA  NUMBER(6,0)                 Sem descrição            OPERACIONAL                        —
PCRESPPERGUNTA             PERGUNTA  NUMBER(6,0)                 Sem descrição            OPERACIONAL                        —
PCRESPPERGUNTA      CODRESPPERGUNTA  NUMBER(6,0)                 Sem descrição            OPERACIONAL                        —
PCRESPPERGUNTA                TEXTO VARCHAR2(32)                 Sem descrição            OPERACIONAL                        —
PCRESPPERGUNTA            ENCADEADA  VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCRESPPERGUNTA CODPERGUNTAENCADEADA  NUMBER(6,0)                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*