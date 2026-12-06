# 📊 Tabela: PCWMSCONVOCACAOATIVA

### Estrutura de Colunas e Restrições

              Tabela      Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCWMSCONVOCACAOATIVA DTACEITACAO         DATE      Data aceitação            OPERACIONAL                        —
PCWMSCONVOCACAOATIVA  DTREJEICAO         DATE       Data rejeição            OPERACIONAL                        —
PCWMSCONVOCACAOATIVA   REJEITADA      CHAR(1)           Rejeitada            OPERACIONAL                        —
PCWMSCONVOCACAOATIVA       NUMOS NUMBER(20,0)         Número O.S.            OPERACIONAL                        —
PCWMSCONVOCACAOATIVA      TIPOOS  NUMBER(2,0)           Tipo O.S.            OPERACIONAL                        —
PCWMSCONVOCACAOATIVA   CODMOTIVO  NUMBER(4,0)       Código motivo            OPERACIONAL                        —
PCWMSCONVOCACAOATIVA     CODFUNC  NUMBER(8,0)  Código funcionário            OPERACIONAL                        —
PCWMSCONVOCACAOATIVA   CODFILIAL  VARCHAR2(5)       Código filial            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*