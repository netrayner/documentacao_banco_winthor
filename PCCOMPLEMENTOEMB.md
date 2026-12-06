# 📊 Tabela: PCCOMPLEMENTOEMB

### Estrutura de Colunas e Restrições

          Tabela          Coluna Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMPLEMENTOEMB         CODPROD  NUMBER(8,0)                   Código do produto            OPERACIONAL                        —
PCCOMPLEMENTOEMB         CODCOMP  NUMBER(8,0)               Código do complemento            OPERACIONAL                        —
PCCOMPLEMENTOEMB         CODEPTO  NUMBER(8,0)              Código do departamento            OPERACIONAL                        —
PCCOMPLEMENTOEMB          CODSEC  NUMBER(8,0)                     Código da seção            OPERACIONAL                        —
PCCOMPLEMENTOEMB    CODCATEGORIA  NUMBER(8,0)                 Código da categoria            OPERACIONAL                        —
PCCOMPLEMENTOEMB CODSUBCATEGORIA  NUMBER(8,0)              Código da subcategoria            OPERACIONAL                        —
PCCOMPLEMENTOEMB     CODAUXILIAR NUMBER(20,0)                 Código da embalagem            OPERACIONAL                        —
PCCOMPLEMENTOEMB     COMPLEMENTO VARCHAR2(25)          Complemento a ser inserido            OPERACIONAL                        —
PCCOMPLEMENTOEMB       ACRESCIMO  NUMBER(6,2) Acréscimo  inserido por complemento            OPERACIONAL                        —
PCCOMPLEMENTOEMB      STATUSCOMP  VARCHAR2(2)               Status do complemento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*