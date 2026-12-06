# 📊 Tabela: PCKPICONSOLIDADO

### Estrutura de Colunas e Restrições

          Tabela         Coluna Tipo/Tamanho         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCKPICONSOLIDADO      CODIGOKPI NUMBER(20,0)               Código do KPI            OPERACIONAL                        —
PCKPICONSOLIDADO      MATRICULA NUMBER(20,0)        Matricula do usuário            OPERACIONAL                        —
PCKPICONSOLIDADO          DADOS         CLOB   Dados consolidados do Kpi            OPERACIONAL                        —
PCKPICONSOLIDADO DTCONSOLIDACAO TIMESTAMP(6) Data da ultima consolidação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*