# 📊 Tabela: PCWMSAUDITARCAIXA

### Estrutura de Colunas e Restrições

           Tabela         Coluna Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCWMSAUDITARCAIXA          NUMOS NUMBER(16,0)                Número da O.S.            OPERACIONAL                        —
PCWMSAUDITARCAIXA         NUMVOL  NUMBER(6,0)              Número do Volume            OPERACIONAL                        —
PCWMSAUDITARCAIXA CODFUNCAUDITOR  NUMBER(8,0) Código do Funcionário auditor            OPERACIONAL                        —
PCWMSAUDITARCAIXA           DATA         DATE            Data de lançamento            OPERACIONAL                        —
PCWMSAUDITARCAIXA   PESOESTIMADO NUMBER(18,6)                 Peso estimado            OPERACIONAL                        —
PCWMSAUDITARCAIXA    PESOBALANCA NUMBER(18,6)   Peso calculado pela balança            OPERACIONAL                        —
PCWMSAUDITARCAIXA PERCTOLERANCIA NUMBER(18,6)      Percentual de Tolerância            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*