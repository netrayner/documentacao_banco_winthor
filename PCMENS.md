# 📊 Tabela: PCMENS

### Estrutura de Colunas e Restrições

Tabela        Coluna   Tipo/Tamanho                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMENS       CODUSUR    NUMBER(4,0)                                                    Sem descrição            OPERACIONAL                        —
PCMENS          DATA           DATE                                                    Sem descrição            OPERACIONAL                        —
PCMENS         MENS1   VARCHAR2(60)                                                    Sem descrição            OPERACIONAL                        —
PCMENS         MENS2   VARCHAR2(60)                                                    Sem descrição            OPERACIONAL                        —
PCMENS         MENS3   VARCHAR2(60)                                                    Sem descrição            OPERACIONAL                        —
PCMENS         MENS4   VARCHAR2(60)                                                    Sem descrição            OPERACIONAL                        —
PCMENS       ENVIADO    VARCHAR2(1)                                                    Sem descrição            OPERACIONAL                        —
PCMENS         MENS5   VARCHAR2(60)                                                    Sem descrição            OPERACIONAL                        —
PCMENS         MENS6   VARCHAR2(60)                                                    Sem descrição            OPERACIONAL                        —
PCMENS         MENS7   VARCHAR2(60)                                                    Sem descrição            OPERACIONAL                        —
PCMENS         MENS8   VARCHAR2(60)                                                    Sem descrição            OPERACIONAL                        —
PCMENS  CODFUNCEMITE    NUMBER(8,0)                                                    Sem descrição            OPERACIONAL                        —
PCMENS  DATACOMPLETA           DATE Indica a data e hora da mensagem.|Campo do tipo data.             OPERACIONAL                        —
PCMENS DATAENVIOMENS           DATE                       Data de envio da mensagem ao Rca            OPERACIONAL                        —
PCMENS        CODCLI    NUMBER(6,0)                                      Código do cliente            OPERACIONAL                        —
PCMENS      FANTASIA   VARCHAR2(40)                               Nome fantasia do cliente            OPERACIONAL                        —
PCMENS        NUMPED   NUMBER(10,0)                                       Numero do pedido            OPERACIONAL                        —
PCMENS       CODPROD    NUMBER(6,0)                                      Código do produto            OPERACIONAL                        —
PCMENS       QTFALTA   NUMBER(20,6)                                    Quantidade da falta            OPERACIONAL                        —
PCMENS         MENS9 VARCHAR2(2048)                                    Campo para mensagem            OPERACIONAL                        —
PCMENS     ENVIADOFV        CHAR(1)                                                    Sem descrição            OPERACIONAL                        —
PCMENS     ENVIADONV    VARCHAR2(1)                                                    Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*