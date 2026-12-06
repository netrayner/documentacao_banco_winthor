# 📊 Tabela: PCMOVSALDORCAFORNEC

### Estrutura de Colunas e Restrições

             Tabela        Coluna Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVSALDORCAFORNEC        CODIGO  NUMBER(6,0) Código movimento saldo RCA/FORNECEDOR.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC       CODUSUR  NUMBER(4,0)                     Código do usuário.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC     CODFORNEC  NUMBER(6,0)                  Código do Fornecedor.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC        DTLANC         DATE                    Data de lançamento.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC   CODFUNCLANC  NUMBER(8,0)   Código do funcionário de lançamento.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC    ROTINALANC VARCHAR2(48)                  Rotina de lançamento.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC     VALORLANC NUMBER(18,6)                   Valor do lançamento.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC      DTCANCEL         DATE                  Data de cancelamento.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC CODFUNCCANCEL  NUMBER(8,0) Código do funcionário do cancelamento.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC  ROTINACANCEL VARCHAR2(48)      Código da rotina de cancelamento.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC       DTDEVOL         DATE                     Data de devolução.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC  CODFUNCDEVOL  NUMBER(8,0)    Código do funcionário de devolução.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC   ROTINADEVOL VARCHAR2(48)         Código da rotina de devolução.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC        NUMPED NUMBER(10,0)                      Número do pedido.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC       CODPROD  NUMBER(6,0)                     Código do produto.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC        NUMSEQ NUMBER(20,0)                   Número de sequência.            OPERACIONAL                        —
PCMOVSALDORCAFORNEC   NUMTRANSENT NUMBER(10,0)       Número da transação de entrada..            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*