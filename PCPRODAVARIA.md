# 📊 Tabela: PCPRODAVARIA

### Estrutura de Colunas e Restrições

      Tabela          Coluna  Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODAVARIA       CODFILIAL   VARCHAR2(2)                  Cód. da filial            OPERACIONAL                        —
PCPRODAVARIA         CODPROD   NUMBER(6,0)                       Cód. Prod            OPERACIONAL                        —
PCPRODAVARIA       CODFORNEC   NUMBER(6,0)                 Cód. Fornecedor            OPERACIONAL                        —
PCPRODAVARIA            DATA          DATE                  Data da avaria            OPERACIONAL                        —
PCPRODAVARIA CODMOTIVOAVARIA   NUMBER(4,0)              Cód. Motivo avaria            OPERACIONAL                        —
PCPRODAVARIA              QT  NUMBER(20,6)                    Qt. Avariada            OPERACIONAL                        —
PCPRODAVARIA         NUMLOTE  VARCHAR2(40)                  Numero de lote            OPERACIONAL                        —
PCPRODAVARIA             OBS VARCHAR2(200)                      Observação            OPERACIONAL                        —
PCPRODAVARIA   NUMTRANSVENDA  NUMBER(10,0)              Transação de saída            OPERACIONAL                        —
PCPRODAVARIA        CODGRUPO   NUMBER(6,0)            Cód. Grupo de avaria            OPERACIONAL                        —
PCPRODAVARIA        NUMVERBA   NUMBER(6,0)                 Número da verba            OPERACIONAL                        —
PCPRODAVARIA     CODFUNCLANC   NUMBER(8,0)                 Cód. Funcinario            OPERACIONAL                        —
PCPRODAVARIA      ROTINALANC  VARCHAR2(40)            Rotina de lançamento            OPERACIONAL                        —
PCPRODAVARIA         ESTACAO  VARCHAR2(30)   Estação que efetivou a avaria            OPERACIONAL                        —
PCPRODAVARIA      QTORIGINAL  NUMBER(20,6) Quantidade original de entrada.            OPERACIONAL                        —
PCPRODAVARIA       CODAVARIA   NUMBER(8,0)     Código da entrada de avaria            OPERACIONAL                        —
PCPRODAVARIA     CODDEPOSITO  NUMBER(10,0)              Código do Depósito            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*