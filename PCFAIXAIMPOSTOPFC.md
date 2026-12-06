# 📊 Tabela: PCFAIXAIMPOSTOPFC

### Estrutura de Colunas e Restrições

           Tabela          Coluna  Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFAIXAIMPOSTOPFC          CODIGO  NUMBER(10,0)                            Código            OPERACIONAL                        —
PCFAIXAIMPOSTOPFC      DATAINICIO          DATE           Data de inicio da faixa            OPERACIONAL                        —
PCFAIXAIMPOSTOPFC         DATAFIM          DATE               Data final da faixa            OPERACIONAL                        —
PCFAIXAIMPOSTOPFC         IMPOSTO  VARCHAR2(10)                           Imposto            OPERACIONAL                        —
PCFAIXAIMPOSTOPFC             OBS VARCHAR2(200)                        Observação            OPERACIONAL                        —
PCFAIXAIMPOSTOPFC    VLDEDUCAODEP  NUMBER(18,2)       Valor de dedução dependente            OPERACIONAL                        —
PCFAIXAIMPOSTOPFC      DTEXCLUSAO          DATE                  Data de exclusão            OPERACIONAL                        —
PCFAIXAIMPOSTOPFC CODFUNCEXCLUSAO   NUMBER(8,0) Código do funcionário da exclusão            OPERACIONAL                        —
PCFAIXAIMPOSTOPFC        PERCBASE  NUMBER(18,2)                   Percentual base            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*