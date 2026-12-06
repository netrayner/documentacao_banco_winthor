# 📊 Tabela: PCENCERRAMENTO

### Estrutura de Colunas e Restrições

        Tabela           Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCENCERRAMENTO        CODFILIAL  VARCHAR2(2)                               Sem descrição CHAVE ESTRANGEIRA (FK)                   PCFILIAL
PCENCERRAMENTO  CODENCERRAMENTO NUMBER(38,0)                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCENCERRAMENTO              ANO  NUMBER(4,0)                               Sem descrição            OPERACIONAL                        —
PCENCERRAMENTO      DATAINICIAL         DATE                               Sem descrição            OPERACIONAL                        —
PCENCERRAMENTO        DATAFINAL         DATE                               Sem descrição            OPERACIONAL                        —
PCENCERRAMENTO SITUACAOESPECIAL  VARCHAR2(1) Situação especial do encerramento            OPERACIONAL                        —
PCENCERRAMENTO CODCONFEXERCICIO  NUMBER(8,0)               Código do Exercício            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*