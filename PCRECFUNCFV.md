# 📊 Tabela: PCRECFUNCFV

### Estrutura de Colunas e Restrições

     Tabela        Coluna   Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRECFUNCFV     IMPORTADO    NUMBER(1,0)                                     Sem descrição            OPERACIONAL                        —
PCRECFUNCFV   CODFUNCDEST    NUMBER(8,0)                                     Sem descrição            OPERACIONAL                        —
PCRECFUNCFV       ASSUNTO  VARCHAR2(100)                                     Sem descrição            OPERACIONAL                        —
PCRECFUNCFV   TEXTORECADO VARCHAR2(4000)                                     Sem descrição            OPERACIONAL                        —
PCRECFUNCFV   NUMRECADOFV   NUMBER(12,0)                                     Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCRECFUNCFV       CODUSUR    NUMBER(4,0)                                     Sem descrição            OPERACIONAL                        —
PCRECFUNCFV OBSERVACAO_PC VARCHAR2(4000)                                     Sem descrição            OPERACIONAL                        —
PCRECFUNCFV    DTINCLUSAO           DATE Grava Data e Hora da Última Importação.            OPERACIONAL                        —
PCRECFUNCFV   DTALTERACAO           DATE           Data de Alteração no registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*