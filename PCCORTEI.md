# 📊 Tabela: PCCORTEI

### Estrutura de Colunas e Restrições

  Tabela          Coluna Tipo/Tamanho                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCORTEI         CODPROD  NUMBER(6,0)                                                    Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCORTEI      QTSEPARADA  NUMBER(8,2)                                                    Sem descrição            OPERACIONAL                        —
PCCORTEI       QTCORTADA  NUMBER(8,2)                                                    Sem descrição            OPERACIONAL                        —
PCCORTEI            DATA         DATE                                                    Sem descrição            OPERACIONAL                        —
PCCORTEI          NUMCAR  NUMBER(8,0)                                                    Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCORTEI         CODFUNC  NUMBER(8,0)                                                    Sem descrição            OPERACIONAL                        —
PCCORTEI          NUMPED NUMBER(10,0)                                                    Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCORTEI          PVENDA NUMBER(12,3)                                                    Sem descrição            OPERACIONAL                        —
PCCORTEI     CODFUNCCONF  NUMBER(8,0)                                                    Sem descrição            OPERACIONAL                        —
PCCORTEI      CODFUNCSEP  NUMBER(8,0)                                                    Sem descrição            OPERACIONAL                        —
PCCORTEI       CODFILIAL  VARCHAR2(2)                                                    Sem descrição            OPERACIONAL                        —
PCCORTEI          QTORIG NUMBER(20,6)                                                    Sem descrição            OPERACIONAL                        —
PCCORTEI         QTFALTA  NUMBER(8,2)                                                    Sem descrição            OPERACIONAL                        —
PCCORTEI          MOTIVO VARCHAR2(80)                             Indica o motivo do corte.             OPERACIONAL                        —
PCCORTEI DTFINALCHECKOUT         DATE                                                    Sem descrição            OPERACIONAL                        —
PCCORTEI            HORA  NUMBER(2,0)                                                    Sem descrição            OPERACIONAL                        —
PCCORTEI          MINUTO  NUMBER(2,0)                                                    Sem descrição            OPERACIONAL                        —
PCCORTEI          CODCLI  NUMBER(6,0)             Cliente do pedido onde foi lançado corte.             OPERACIONAL                        —
PCCORTEI         CODUSUR  NUMBER(4,0)                 RCA do pedido onde foi lançado corte.             OPERACIONAL                        —
PCCORTEI       CODROTINA  NUMBER(6,0)      Indica a rotina que efetuou o processo de corte.             OPERACIONAL                        —
PCCORTEI       CONDVENDA  NUMBER(5,0)                           Indica a condição de venda.             OPERACIONAL                        —
PCCORTEI  CODEMITENTEPED  NUMBER(8,0)                                                    Sem descrição            OPERACIONAL                        —
PCCORTEI         NUMLOTE VARCHAR2(15)                                         numero do lote            OPERACIONAL                        —
PCCORTEI          NUMSEQ NUMBER(20,0)                                       Número sequência    CHAVE PRIMÁRIA (PK)                        —
PCCORTEI       TIPOCORTE  VARCHAR2(1) Gravar o itpo do corte: "C" - Corte ou "D" - Depuração            OPERACIONAL                        —
PCCORTEI      DTMXSALTER         DATE                                                    Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*