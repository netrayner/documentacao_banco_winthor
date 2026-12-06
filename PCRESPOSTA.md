# 📊 Tabela: PCRESPOSTA

### Estrutura de Colunas e Restrições

    Tabela          Coluna   Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRESPOSTA     CODPESQUISA    NUMBER(8,0)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCRESPOSTA     CODPERGUNTA    NUMBER(8,0)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCRESPOSTA          CODCLI    NUMBER(6,0)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCRESPOSTA          RESPSN    VARCHAR2(2)                                  Sem descrição            OPERACIONAL                        —
PCRESPOSTA           VALOR   NUMBER(16,2)                                  Sem descrição            OPERACIONAL                        —
PCRESPOSTA       QUALIDADE   VARCHAR2(20)                                  Sem descrição            OPERACIONAL                        —
PCRESPOSTA           TEXTO   VARCHAR2(80)                                  Sem descrição            OPERACIONAL                        —
PCRESPOSTA            NOTA    NUMBER(4,2)                                  Sem descrição            OPERACIONAL                        —
PCRESPOSTA            TEMP   VARCHAR2(80)                                  Sem descrição            OPERACIONAL                        —
PCRESPOSTA             OBS VARCHAR2(1000)                                  Sem descrição            OPERACIONAL                        —
PCRESPOSTA CODRESPPERGUNTA    NUMBER(6,0)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCRESPOSTA            DATA           DATE                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCRESPOSTA       CODAGENDA   NUMBER(10,0)                    Código da agenda.            OPERACIONAL                        —
PCRESPOSTA      COMENTARIO  VARCHAR2(200)     Indica o comentario da resposta.            OPERACIONAL                        —
PCRESPOSTA           NUMOS    NUMBER(6,0) Indica o número da ordem de serviço.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*