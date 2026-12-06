# 📊 Tabela: PCCORTE

### Estrutura de Colunas e Restrições

 Tabela         Coluna Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCORTE        CODPROD  NUMBER(6,0)                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCORTE     QTSEPARADA  NUMBER(8,2)                                               Sem descrição            OPERACIONAL                        —
PCCORTE      QTCORTADA  NUMBER(8,2)                                               Sem descrição            OPERACIONAL                        —
PCCORTE           DATA         DATE                                               Sem descrição            OPERACIONAL                        —
PCCORTE         NUMCAR  NUMBER(8,0)                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCORTE        CODFUNC  NUMBER(8,0)                                               Sem descrição            OPERACIONAL                        —
PCCORTE         NUMPED NUMBER(10,0)                                               Sem descrição            OPERACIONAL                        —
PCCORTE           HORA  NUMBER(2,0)                                               Sem descrição            OPERACIONAL                        —
PCCORTE         MINUTO  NUMBER(2,0)                                               Sem descrição            OPERACIONAL                        —
PCCORTE      CODROTINA  NUMBER(6,0) Indica a rotina que efetuou o processo de corte.             OPERACIONAL                        —
PCCORTE      CONDVENDA  NUMBER(5,0) Indica a rotina que efetuou o processo de corte.             OPERACIONAL                        —
PCCORTE         CODCLI  NUMBER(6,0) Indica a rotina que efetuou o processo de corte.             OPERACIONAL                        —
PCCORTE CODEMITENTEPED  NUMBER(8,0)                                               Sem descrição            OPERACIONAL                        —
PCCORTE     DTMXSALTER         DATE                                               Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*