# 📊 Tabela: PCMONITORBANCOSESSAO

### Estrutura de Colunas e Restrições

              Tabela           Coluna  Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMONITORBANCOSESSAO        CODSESSAO  NUMBER(10,0)                  Identificador único    CHAVE PRIMÁRIA (PK)                        —
PCMONITORBANCOSESSAO       CODMONITOR  NUMBER(10,0)       Identificador do monitaramento CHAVE ESTRANGEIRA (FK)             PCMONITORBANCO
PCMONITORBANCOSESSAO              SID VARCHAR2(100)    Código de identificação da sessão            OPERACIONAL                        —
PCMONITORBANCOSESSAO          MACHINE VARCHAR2(100) Intervalo de monitoramento da sessão            OPERACIONAL                        —
PCMONITORBANCOSESSAO           MODULE VARCHAR2(100)      Dados comlementares do programa            OPERACIONAL                        —
PCMONITORBANCOSESSAO           OSUSER VARCHAR2(100)      Usuário do sistesma operacional            OPERACIONAL                        —
PCMONITORBANCOSESSAO          PROGRAM VARCHAR2(100)           Nome do programa da sessão            OPERACIONAL                        —
PCMONITORBANCOSESSAO           ACTION VARCHAR2(100)          Descrição da ação da sessão            OPERACIONAL                        —
PCMONITORBANCOSESSAO      CLIENT_INFO VARCHAR2(100) Informações complementares da sessão            OPERACIONAL                        —
PCMONITORBANCOSESSAO       LOGON_TIME          DATE       Data e hora de logon da sessão            OPERACIONAL                        —
PCMONITORBANCOSESSAO BLOCKING_SESSION VARCHAR2(100)     Identificador da sessão com lock            OPERACIONAL                        —
PCMONITORBANCOSESSAO      MISSINGTIME          DATE                 Data final da sessão            OPERACIONAL                        —
PCMONITORBANCOSESSAO      LOCK_NUMBER  NUMBER(10,0)      Quantidade de sessões bloqueada            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*