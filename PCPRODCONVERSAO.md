# 📊 Tabela: PCPRODCONVERSAO

### Estrutura de Colunas e Restrições

         Tabela        Coluna Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODCONVERSAO     CODFILIAL  VARCHAR2(2)                     Cód. Filial            OPERACIONAL                        —
PCPRODCONVERSAO   NUMTRANSENT NUMBER(10,0)            Transação de entrada            OPERACIONAL                        —
PCPRODCONVERSAO NUMTRANSVENDA NUMBER(10,0)              Transação de saída            OPERACIONAL                        —
PCPRODCONVERSAO       CODOPER  VARCHAR2(2)                Cód. De operação            OPERACIONAL                        —
PCPRODCONVERSAO       CODPROD  NUMBER(6,0)                 Cód. Do produto            OPERACIONAL                        —
PCPRODCONVERSAO            QT NUMBER(20,6)            Qt. A ser convertida            OPERACIONAL                        —
PCPRODCONVERSAO     MATRICULA  NUMBER(6,0)           Matrícula funcionário            OPERACIONAL                        —
PCPRODCONVERSAO    ROTINALANC VARCHAR2(40)            Rotina de lançamento            OPERACIONAL                        —
PCPRODCONVERSAO          DATA         DATE              Data do lançamento            OPERACIONAL                        —
PCPRODCONVERSAO       MAQUINA VARCHAR2(20) Maquina que originou lançamento            OPERACIONAL                        —
PCPRODCONVERSAO       USUARIO VARCHAR2(40)    Usuário que fez o lançamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*