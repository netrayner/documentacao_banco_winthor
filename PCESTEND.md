# 📊 Tabela: PCESTEND

### Estrutura de Colunas e Restrições

  Tabela             Coluna Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTEND             MODULO  NUMBER(2,0)                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCESTEND                RUA  NUMBER(4,0)                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCESTEND               APTO  NUMBER(4,0)                      Descricao coluna APTO    CHAVE PRIMÁRIA (PK)                        —
PCESTEND            CODPROD  NUMBER(6,0)                                        Sem descrição            OPERACIONAL                        —
PCESTEND                 QT NUMBER(16,3)                                        Sem descrição            OPERACIONAL                        —
PCESTEND           QTRESERV  NUMBER(8,2)                                        Sem descrição            OPERACIONAL                        —
PCESTEND        DTULTMOVSAI         DATE                                        Sem descrição            OPERACIONAL                        —
PCESTEND        DTULTMOVENT         DATE                                        Sem descrição            OPERACIONAL                        —
PCESTEND         DTVALIDADE         DATE                                        Sem descrição            OPERACIONAL                        —
PCESTEND          TIPOENDER  VARCHAR2(2)                                        Sem descrição            OPERACIONAL                        —
PCESTEND             STATUS  VARCHAR2(1)                                        Sem descrição            OPERACIONAL                        —
PCESTEND           NUMBONUS  NUMBER(6,0)                                        Sem descrição            OPERACIONAL                        —
PCESTEND   TIPOALTURAPALETE  NUMBER(2,0)                                        Sem descrição            OPERACIONAL                        —
PCESTEND          CODFUNCRM  NUMBER(8,0)                                        Sem descrição            OPERACIONAL                        —
PCESTEND       DATABLOQUEIO         DATE                                        Sem descrição            OPERACIONAL                        —
PCESTEND    DATADESBLOQUEIO         DATE                                        Sem descrição            OPERACIONAL                        —
PCESTEND CODFUNCDESBLOQUEIO  NUMBER(8,0)                                        Sem descrição            OPERACIONAL                        —
PCESTEND     DATAFABRICACAO         DATE                                        Sem descrição            OPERACIONAL                        —
PCESTEND            NUMLOTE VARCHAR2(15)                                        Sem descrição            OPERACIONAL                        —
PCESTEND        QTBLOQUEADA NUMBER(16,3)                                        Sem descrição            OPERACIONAL                        —
PCESTEND         NUMLOTEFAB VARCHAR2(20)                                        Sem descrição            OPERACIONAL                        —
PCESTEND      NUMLOTEFORNEC VARCHAR2(20)                                        Sem descrição            OPERACIONAL                        —
PCESTEND         FABRICANTE VARCHAR2(60)                                        Sem descrição            OPERACIONAL                        —
PCESTEND               OBS1 VARCHAR2(80)                                        Sem descrição            OPERACIONAL                        —
PCESTEND               OBS2 VARCHAR2(80)                                        Sem descrição            OPERACIONAL                        —
PCESTEND          EMBALAGEM  VARCHAR2(1)                                        Sem descrição            OPERACIONAL                        —
PCESTEND            UMIDADE  VARCHAR2(1)                                        Sem descrição            OPERACIONAL                        —
PCESTEND           IMPUREZA  VARCHAR2(1)                                        Sem descrição            OPERACIONAL                        —
PCESTEND              LAUDO  VARCHAR2(1)                                        Sem descrição            OPERACIONAL                        —
PCESTEND        NUMTRANSENT NUMBER(10,0)                                        Sem descrição            OPERACIONAL                        —
PCESTEND      IDENTIFICACAO  VARCHAR2(1)                                        Sem descrição            OPERACIONAL                        —
PCESTEND           LAUDOFAB  VARCHAR2(1)                                        Sem descrição            OPERACIONAL                        —
PCESTEND          CODEQUIPE  VARCHAR2(4)                                        Sem descrição            OPERACIONAL                        —
PCESTEND             NUMERO NUMBER(11,2)                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCESTEND             NUMPED NUMBER(10,0) Número do pedido para endereços stage (ST)            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*