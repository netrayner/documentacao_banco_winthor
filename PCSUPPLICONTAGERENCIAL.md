# 📊 Tabela: PCSUPPLICONTAGERENCIAL

### Estrutura de Colunas e Restrições

                Tabela                Coluna Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSUPPLICONTAGERENCIAL  CANCELAMENTOCONTRATO NUMBER(22,0)  Conta de cancelamento de contrato            OPERACIONAL                        —
PCSUPPLICONTAGERENCIAL   CANCELAMENTOPARCIAL NUMBER(22,0)      Conta de cancelamento parcial            OPERACIONAL                        —
PCSUPPLICONTAGERENCIAL     DESPESAFINANCEIRA NUMBER(22,0)        Conta de despesa financeira            OPERACIONAL                        —
PCSUPPLICONTAGERENCIAL                    ID NUMBER(22,0)                    Chave da tabela    CHAVE PRIMÁRIA (PK)                        —
PCSUPPLICONTAGERENCIAL LANCAMENTOBONIFICACAO NUMBER(22,0)               Conta de bonificação            OPERACIONAL                        —
PCSUPPLICONTAGERENCIAL PRORROGACAOVENCIMENTO NUMBER(22,0) Conta de prorogação de vencimentos            OPERACIONAL                        —
PCSUPPLICONTAGERENCIAL            REPASSEIOF NUMBER(22,0)                       Conta de IOF            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*