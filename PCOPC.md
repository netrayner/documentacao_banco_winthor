# 📊 Tabela: PCOPC

### Estrutura de Colunas e Restrições

Tabela           Coluna  Tipo/Tamanho                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
 PCOPC            NUMOP   NUMBER(8,0)                                                Sem descrição    CHAVE PRIMÁRIA (PK)                        —
 PCOPC        CODFILIAL   VARCHAR2(2)                                                Sem descrição            OPERACIONAL                        —
 PCOPC    CODPRODMASTER   NUMBER(6,0)                                                Sem descrição            OPERACIONAL                        —
 PCOPC           METODO   VARCHAR2(4)                                                Sem descrição            OPERACIONAL                        —
 PCOPC       QTPRODUZIR  NUMBER(20,8)                                                Sem descrição            OPERACIONAL                        —
 PCOPC      QTPRODUZIDA  NUMBER(20,8)                                                Sem descrição            OPERACIONAL                        —
 PCOPC           DTLANC          DATE                                                Sem descrição            OPERACIONAL                        —
 PCOPC      CODFUNCLANC   NUMBER(8,0)                                                Sem descrição            OPERACIONAL                        —
 PCOPC         DTCANCEL          DATE                                                Sem descrição            OPERACIONAL                        —
 PCOPC    CODFUNCCANCEL   NUMBER(8,0)                                                Sem descrição            OPERACIONAL                        —
 PCOPC         DTINICIO          DATE                                                Sem descrição            OPERACIONAL                        —
 PCOPC    CODFUNCINICIO   NUMBER(8,0)                                                Sem descrição            OPERACIONAL                        —
 PCOPC          DTFECHA          DATE                                                Sem descrição            OPERACIONAL                        —
 PCOPC     CODFUNCFECHA   NUMBER(8,0)                                                Sem descrição            OPERACIONAL                        —
 PCOPC          POSICAO   VARCHAR2(1)                                                Sem descrição            OPERACIONAL                        —
 PCOPC          QTHORAS   NUMBER(6,2)                                                Sem descrição            OPERACIONAL                        —
 PCOPC     DTPREVINICIO          DATE                                                Sem descrição            OPERACIONAL                        —
 PCOPC          NUMLOTE  VARCHAR2(15)                                                Sem descrição            OPERACIONAL                        —
 PCOPC              OBS VARCHAR2(150)                                                Sem descrição            OPERACIONAL                        —
 PCOPC       CODFUNCAMX   NUMBER(8,0)                                                Sem descrição            OPERACIONAL                        —
 PCOPC         DTENTAMX          DATE                                                Sem descrição            OPERACIONAL                        —
 PCOPC       PARECERAMX   VARCHAR2(2)                                                Sem descrição            OPERACIONAL                        —
 PCOPC        NOMEDOCOP VARCHAR2(100)                                                Sem descrição            OPERACIONAL                        —
 PCOPC           NUMPED  NUMBER(10,0)                                                Sem descrição            OPERACIONAL                        —
 PCOPC       QTORIGINAL  NUMBER(20,8) Indica a Quantidade original da ordem de produção.            OPERACIONAL                        —
 PCOPC FINALIZAPRODUCAO   VARCHAR2(1)    Identificar o término de uma linha de produção.            OPERACIONAL                        —
 PCOPC       REPROCESSO   VARCHAR2(1)            Informa se a op é de reprocesso ou não.            OPERACIONAL                        —
 PCOPC     NUMOPCENTRAL   NUMBER(8,0)          Número da ordem de produção centralizada.            OPERACIONAL                        —
 PCOPC           QTDIAS   NUMBER(6,0)       Armazena o tempo médio de produção de uma OP            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*