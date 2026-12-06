# 📊 Tabela: PCSALDTRANSITO

### Estrutura de Colunas e Restrições

        Tabela      Coluna Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSALDTRANSITO   CODFILIAL  VARCHAR2(2)              Codigo da filial            OPERACIONAL                        —
PCSALDTRANSITO QTDTRANSITO NUMBER(18,4) Saldo consolidado em transito            OPERACIONAL                        —
PCSALDTRANSITO     CODPROD NUMBER(10,0)             Codigo do produto            OPERACIONAL                        —
PCSALDTRANSITO  DTULTALTER         DATE      Data da ultima alteracao            OPERACIONAL                        —
PCSALDTRANSITO      CODCLI  NUMBER(9,0)             Codigo do cliente            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*