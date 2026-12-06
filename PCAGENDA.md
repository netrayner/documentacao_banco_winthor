# 📊 Tabela: PCAGENDA

### Estrutura de Colunas e Restrições

  Tabela       Coluna  Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAGENDA    CODAGENDA  NUMBER(10,0)                                    Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAGENDA       CODCLI   NUMBER(6,0)                                    Sem descrição            OPERACIONAL                        —
PCAGENDA         DATA          DATE                                    Sem descrição            OPERACIONAL                        —
PCAGENDA CODOPERADORA   NUMBER(8,0)                                    Sem descrição            OPERACIONAL                        —
PCAGENDA          OBS VARCHAR2(500)                                    Sem descrição            OPERACIONAL                        —
PCAGENDA       STATUS   VARCHAR2(2)                                    Sem descrição            OPERACIONAL                        —
PCAGENDA      CONTATO  VARCHAR2(40)              Indica o nome do contato.            OPERACIONAL                        —
PCAGENDA     RESPOSTA VARCHAR2(500)                                    Sem descrição            OPERACIONAL                        —
PCAGENDA    DIASEMANA   NUMBER(2,0)                                    Sem descrição            OPERACIONAL                        —
PCAGENDA         HORA          DATE                                    Sem descrição            OPERACIONAL                        —
PCAGENDA    CODFUNCAB   NUMBER(8,0)                                    Sem descrição            OPERACIONAL                        —
PCAGENDA         DTAB          DATE                                    Sem descrição            OPERACIONAL                        —
PCAGENDA DTFECHAMENTO          DATE Indica a data de fechamento da agenda.            OPERACIONAL                        —
PCAGENDA  CODPESQUISA   NUMBER(8,0)           Indica o código da pesquisa.            OPERACIONAL                        —
PCAGENDA         TIPO   VARCHAR2(2)                  Indica o tipo Agenda.            OPERACIONAL                        —
PCAGENDA    CODMOTIVO   NUMBER(8,0)                   Código Motivo Agenda            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*