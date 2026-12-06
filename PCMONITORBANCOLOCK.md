# 📊 Tabela: PCMONITORBANCOLOCK

### Estrutura de Colunas e Restrições

            Tabela       Coluna  Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMONITORBANCOLOCK   CODMONITOR  NUMBER(10,0)              Identificador do monitaramento            OPERACIONAL                        —
PCMONITORBANCOLOCK  LOCK_NUMBER  NUMBER(10,0)                  Número da sessão bloqueada            OPERACIONAL                        —
PCMONITORBANCOLOCK          SID VARCHAR2(100)           Código de identificação da sessão            OPERACIONAL                        —
PCMONITORBANCOLOCK SID_BLOCKING VARCHAR2(100) Código de identificação da sessão bloqueada            OPERACIONAL                        —
PCMONITORBANCOLOCK    LOCK_TIME          DATE               Data e hora do LOCK da sessão            OPERACIONAL                        —
PCMONITORBANCOLOCK RELEASE_TIME          DATE  Data e hora da liberação da LOCK da sessão            OPERACIONAL                        —
PCMONITORBANCOLOCK    CODSESSAO  NUMBER(10,0)                     Identificador da sessão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*