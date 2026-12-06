# 📊 Tabela: PCENTREVISTADO

### Estrutura de Colunas e Restrições

        Tabela               Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCENTREVISTADO          CODPESQUISA  NUMBER(8,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCENTREVISTADO               CODCLI  NUMBER(6,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCENTREVISTADO              CONTATO VARCHAR2(40)                 Sem descrição            OPERACIONAL                        —
PCENTREVISTADO  MATRICULASELECIONOU  NUMBER(8,0)                 Sem descrição            OPERACIONAL                        —
PCENTREVISTADO      DATASELECIONADA         DATE                 Sem descrição            OPERACIONAL                        —
PCENTREVISTADO MATRICULAENTREVISTOU  NUMBER(8,0)                 Sem descrição            OPERACIONAL                        —
PCENTREVISTADO       DATAENTREVISTA         DATE                 Sem descrição            OPERACIONAL                        —
PCENTREVISTADO             OCUPACAO VARCHAR2(30)                 Sem descrição            OPERACIONAL                        —
PCENTREVISTADO             TELEFONE VARCHAR2(13)                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*