# 📊 Tabela: PCESTCRCOMPENSACAO

### Estrutura de Colunas e Restrições

            Tabela           Coluna Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTCRCOMPENSACAO              MES  VARCHAR2(2)              Mês do saldo por compensação            OPERACIONAL                        —
PCESTCRCOMPENSACAO              ANO  VARCHAR2(4)              Ano do saldo por compensação            OPERACIONAL                        —
PCESTCRCOMPENSACAO         CODBANCO  NUMBER(4,0)  Código do banco do saldo por compensação            OPERACIONAL                        —
PCESTCRCOMPENSACAO         CODMOEDA  VARCHAR2(4)  Código da moeda do saldo por compensação            OPERACIONAL                        —
PCESTCRCOMPENSACAO      VALORDEBITO NUMBER(14,2)  Valor de debito do saldo por compensação            OPERACIONAL                        —
PCESTCRCOMPENSACAO     VALORCREDITO NUMBER(14,2) Valor de credito do saldo por compensação            OPERACIONAL                        —
PCESTCRCOMPENSACAO DATASALDOINICIAL         DATE                     Data do saldo inicial            OPERACIONAL                        —
PCESTCRCOMPENSACAO            SALDO NUMBER(14,2)               Saldo final por compensação            OPERACIONAL                        —
PCESTCRCOMPENSACAO     SALDOINICIAL NUMBER(14,2)             Saldo inicial por compensação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*