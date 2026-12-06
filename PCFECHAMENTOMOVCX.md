# 📊 Tabela: PCFECHAMENTOMOVCX

### Estrutura de Colunas e Restrições

           Tabela             Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFECHAMENTOMOVCX          CODFILIAL  VARCHAR2(2)                  Codigo da Filial            OPERACIONAL                        —
PCFECHAMENTOMOVCX           NUMCAIXA  NUMBER(4,0)                   Numero do Caixa            OPERACIONAL                        —
PCFECHAMENTOMOVCX          CODFUNCCX  NUMBER(8,0)       Codigo do Operador de Caixa            OPERACIONAL                        —
PCFECHAMENTOMOVCX      DTMOVIMENTOCX         DATE                 Data do movimento            OPERACIONAL                        —
PCFECHAMENTOMOVCX         DTABERTURA         DATE     Data de abertura do movimento            OPERACIONAL                        —
PCFECHAMENTOMOVCX       HORAABERTURA  NUMBER(2,0)     Hora de abertura do movimento            OPERACIONAL                        —
PCFECHAMENTOMOVCX     MINUTOABERTURA  NUMBER(2,0)   Minuto de abertura do movimento            OPERACIONAL                        —
PCFECHAMENTOMOVCX       DTFECHAMENTO         DATE   Data de fechamento do movimento            OPERACIONAL                        —
PCFECHAMENTOMOVCX     HORAFECHAMENTO  NUMBER(2,0)   Hora do fechamento do movimento            OPERACIONAL                        —
PCFECHAMENTOMOVCX   MINUTOFECHAMENTO  NUMBER(2,0) Minuto do fechamento do movimento            OPERACIONAL                        —
PCFECHAMENTOMOVCX NUMFECHAMENTOMOVCX NUMBER(10,0)  Num. Do fechamento por movimento            OPERACIONAL                        —
PCFECHAMENTOMOVCX    NUMMOVIMENTOPDV NUMBER(10,0)        NUMERO DE MOVIMENTO DO DPV            OPERACIONAL                        —
PCFECHAMENTOMOVCX          EXPORTADO  VARCHAR2(1)                               Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*