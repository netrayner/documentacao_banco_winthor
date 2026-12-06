# 📊 Tabela: PCMOVNUMEROSERIE

### Estrutura de Colunas e Restrições

          Tabela              Coluna Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVNUMEROSERIE           CODFILIAL  VARCHAR2(2)                    Código da filial            OPERACIONAL                        —
PCMOVNUMEROSERIE             CODPROD  NUMBER(6,0)                   Código do produto            OPERACIONAL                        —
PCMOVNUMEROSERIE            NUMSERIE VARCHAR2(60)                     Número de série            OPERACIONAL                        —
PCMOVNUMEROSERIE NUMTRANSNUMEROSERIE NUMBER(10,0) Número da transação de movimentação            OPERACIONAL                        —
PCMOVNUMEROSERIE  DATAMOVNUMEROSERIE         DATE                Data de movimentação            OPERACIONAL                        —
PCMOVNUMEROSERIE            BLOQUEIO  VARCHAR2(1)                            Bloqueio            OPERACIONAL                        —
PCMOVNUMEROSERIE              AVARIA  VARCHAR2(1)                              Avaria            OPERACIONAL                        —
PCMOVNUMEROSERIE           CONFERIDO  VARCHAR2(1)   ITEM DE NÚMERO DE SÉRIE CONFERIDO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*