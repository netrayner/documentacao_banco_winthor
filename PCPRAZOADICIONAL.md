# 📊 Tabela: PCPRAZOADICIONAL

### Estrutura de Colunas e Restrições

          Tabela            Coluna Tipo/Tamanho                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRAZOADICIONAL            CODIGO  NUMBER(8,0)                                                      Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPRAZOADICIONAL          DTINICIO         DATE                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL             DTFIM         DATE                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL           NUMDIAS  NUMBER(4,0)                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL          CODPRACA  NUMBER(4,0)                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL         NUMREGIAO  NUMBER(4,0)                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL           CODATIV  NUMBER(6,0)                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL            CODCLI  NUMBER(6,0)                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL     CODSUPERVISOR  NUMBER(4,0)                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL           CODUSUR  NUMBER(4,0)                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL          CODPLPAG  NUMBER(4,0)                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL   UTILIZADESCREDE  VARCHAR2(1)                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL         ORIGEMPED  VARCHAR2(1)                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL       CODFUNCLANC  NUMBER(8,0)                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL          DATALANC         DATE                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL   CODFUNCULTALTER  NUMBER(8,0)                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL      DATAULTALTER         DATE                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL        VLMINVENDA NUMBER(18,3)                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL         CODFILIAL  VARCHAR2(2) Código da Filial de venda para aplicar o prazo adicional            OPERACIONAL                        —
PCPRAZOADICIONAL         CODCIDADE  NUMBER(6,0)                              Código da Cidade do cliente            OPERACIONAL                        —
PCPRAZOADICIONAL            SYNCFV  VARCHAR2(1)                                                      Sem descrição            OPERACIONAL                        —
PCPRAZOADICIONAL CODGRUPOSCAMPANHA  NUMBER(6,0)                    Grupo de clientes da rotina PCSIS3311            OPERACIONAL                        —
PCPRAZOADICIONAL        DTMXSALTER         DATE                                                      Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*