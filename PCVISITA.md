# 📊 Tabela: PCVISITA

### Estrutura de Colunas e Restrições

  Tabela        Coluna   Tipo/Tamanho                                                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVISITA     CODVISITA   NUMBER(10,0)                                                                                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCVISITA        CODCLI    NUMBER(6,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCVISITA          DATA           DATE                                                                                                       Sem descrição            OPERACIONAL                        —
PCVISITA     CODMOTIVO    NUMBER(6,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCVISITA  CODOPERADORA    NUMBER(8,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCVISITA       ASSUNTO VARCHAR2(4000)                                                                                                       Sem descrição            OPERACIONAL                        —
PCVISITA       CONTATO   VARCHAR2(40)                                                                                                       Sem descrição            OPERACIONAL                        —
PCVISITA  TIPOOPERACAO    VARCHAR2(1)                                                                                                       Sem descrição            OPERACIONAL                        —
PCVISITA     HRINICIAL    NUMBER(2,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCVISITA       HRFINAL    NUMBER(2,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCVISITA       CODUSUR    NUMBER(4,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCVISITA     DIASEMANA   VARCHAR2(10)                                                                                                       Sem descrição            OPERACIONAL                        —
PCVISITA      VISITADO    VARCHAR2(1)                                                                                                       Sem descrição            OPERACIONAL                        —
PCVISITA MINUTOINICIAL    NUMBER(2,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCVISITA   MINUTOFINAL    NUMBER(2,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCVISITA          TIPO    VARCHAR2(1)                                                                    Informar módulo que originou a visita.            OPERACIONAL                        —
PCVISITA     SEQVISITA    NUMBER(6,0)                                                                     Sequência para visitação de clientes.            OPERACIONAL                        —
PCVISITA  CODMOTAGENDA    NUMBER(8,0) Armazena o Motivo de Agendamento informado na Rotina 1912 quando o atendimento, proveniente de uma agenda            OPERACIONAL                        —
PCVISITA     CANCELADO    VARCHAR2(1)                                                                                    Informa está cancelado            OPERACIONAL                        —
PCVISITA    OBSERVACAO  VARCHAR2(100)                                                                                Observação de cancelamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*