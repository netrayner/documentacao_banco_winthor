# 📊 Tabela: PCORCAMENTOCONTABIL

### Estrutura de Colunas e Restrições

             Tabela         Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCORCAMENTOCONTABIL            ANO  NUMBER(4,0)                  Ano do orçamento    CHAVE PRIMÁRIA (PK)                        —
PCORCAMENTOCONTABIL      CODFILIAL  VARCHAR2(2)     Código da filial do orçamento    CHAVE PRIMÁRIA (PK)                        —
PCORCAMENTOCONTABIL CODREDUZIDO_PC VARCHAR2(12) Código reduzido da conta contabil    CHAVE PRIMÁRIA (PK)                        —
PCORCAMENTOCONTABIL  CODPLANOCONTA  NUMBER(5,0)          Código da conta contabil    CHAVE PRIMÁRIA (PK)                        —
PCORCAMENTOCONTABIL    VLRORCMES01 NUMBER(14,2)       Valor orçado mês de Janeiro            OPERACIONAL                        —
PCORCAMENTOCONTABIL    VLRORCMES02 NUMBER(14,2)     Valor orçado mês de Fevereiro            OPERACIONAL                        —
PCORCAMENTOCONTABIL    VLRORCMES03 NUMBER(14,2)         Valor orçado mês de Março            OPERACIONAL                        —
PCORCAMENTOCONTABIL    VLRORCMES04 NUMBER(14,2)         Valor orçado mês de Abril            OPERACIONAL                        —
PCORCAMENTOCONTABIL    VLRORCMES05 NUMBER(14,2)          Valor orçado mês de Maio            OPERACIONAL                        —
PCORCAMENTOCONTABIL    VLRORCMES06 NUMBER(14,2)         Valor orçado mês de Junho            OPERACIONAL                        —
PCORCAMENTOCONTABIL    VLRORCMES07 NUMBER(14,2)         Valor orçado mês de Julho            OPERACIONAL                        —
PCORCAMENTOCONTABIL    VLRORCMES08 NUMBER(14,2)        Valor orçado mês de Agosto            OPERACIONAL                        —
PCORCAMENTOCONTABIL    VLRORCMES09 NUMBER(14,2)      Valor orçado mês de Setembro            OPERACIONAL                        —
PCORCAMENTOCONTABIL    VLRORCMES10 NUMBER(14,2)       Valor orçado mês de Outubro            OPERACIONAL                        —
PCORCAMENTOCONTABIL    VLRORCMES11 NUMBER(14,2)      Valor orçado mês de Novembro            OPERACIONAL                        —
PCORCAMENTOCONTABIL    VLRORCMES12 NUMBER(14,2)      Valor orçado mês de Dezembro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*