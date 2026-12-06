# 📊 Tabela: PCLOGALTEXE

### Estrutura de Colunas e Restrições

     Tabela            Coluna Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGALTEXE         CODROTINA  NUMBER(6,0)                                               Sem descrição            OPERACIONAL                        —
PCLOGALTEXE              DATA         DATE                                               Sem descrição            OPERACIONAL                        —
PCLOGALTEXE              HORA  NUMBER(2,0)                                               Sem descrição            OPERACIONAL                        —
PCLOGALTEXE            MINUTO  NUMBER(2,0)                                               Sem descrição            OPERACIONAL                        —
PCLOGALTEXE           NOMEEXE VARCHAR2(20)                                               Sem descrição            OPERACIONAL                        —
PCLOGALTEXE           CODFUNC  NUMBER(8,0)                                               Sem descrição            OPERACIONAL                        —
PCLOGALTEXE        DATAEXEANT         DATE                                               Sem descrição            OPERACIONAL                        —
PCLOGALTEXE      DATAEXEATUAL         DATE                                               Sem descrição            OPERACIONAL                        —
PCLOGALTEXE               OBS VARCHAR2(20)                                               Sem descrição            OPERACIONAL                        —
PCLOGALTEXE      VERSAOEXEANT VARCHAR2(20)                        Versão executável anterior            OPERACIONAL                        —
PCLOGALTEXE    VERSAOEXEATUAL VARCHAR2(20)                           Versão executável atual            OPERACIONAL                        —
PCLOGALTEXE          SEGUNDOS  NUMBER(2,0) Segundo em que foi feito o backup da rotina (579)            OPERACIONAL                        —
PCLOGALTEXE DATASINCRONIZACAO         DATE       Data da sincronização de log de atualização            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*