# 📊 Tabela: PCLANCADIANTFORNEC

### Estrutura de Colunas e Restrições

            Tabela             Coluna Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLANCADIANTFORNEC RECNUMADIANTAMENTO  NUMBER(8,0) ID da tabela PCLANC do lançamento de adiantamento            OPERACIONAL                        —
PCLANCADIANTFORNEC  NUMTRANSADIANTFOR  NUMBER(8,0)                     Número sequencial do NUMTRANS            OPERACIONAL                        —
PCLANCADIANTFORNEC        RECNUMPAGTO  NUMBER(8,0)       ID da tabela PCLANC do lançamento do título            OPERACIONAL                        —
PCLANCADIANTFORNEC              VALOR NUMBER(12,2)                     Valor utilizado no abatimento            OPERACIONAL                        —
PCLANCADIANTFORNEC             DTLANC         DATE                  Data do lançamento do abatimento            OPERACIONAL                        —
PCLANCADIANTFORNEC          DTESTORNO         DATE                     Data do estorno do lançamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*