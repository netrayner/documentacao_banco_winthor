# 📊 Tabela: PCPEDICANCECF

### Estrutura de Colunas e Restrições

       Tabela                    Coluna  Tipo/Tamanho                                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPEDICANCECF                 EXPORTADO   VARCHAR2(1)                                                       Flag se a exportação ocorreu.            OPERACIONAL                        —
PCPEDICANCECF                 NUMPEDECF  NUMBER(10,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                 CODFUNCCX   NUMBER(8,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                  NUMCAIXA   NUMBER(4,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF             NUMSERIEEQUIP  VARCHAR2(30)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                   CODPROD   NUMBER(6,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                    NUMSEQ  NUMBER(20,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF               DTCANCELECF          DATE                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF          CODFUNCCANCELECF   NUMBER(8,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                      DATA          DATE                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                    CODCLI   NUMBER(6,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                   CODUSUR   NUMBER(4,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                        QT  NUMBER(20,6)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                    PVENDA  NUMBER(18,6)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                   PTABELA  NUMBER(18,6)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                        ST  NUMBER(18,6)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                    PERCOM   NUMBER(8,4)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                   PERDESC  NUMBER(18,6)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                VLCUSTOFIN  NUMBER(18,6)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF               VLCUSTOREAL  NUMBER(18,6)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                VLCUSTOREP  NUMBER(18,6)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF               VLCUSTOCONT  NUMBER(18,6)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                   QTFALTA   NUMBER(8,2)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF               CODAUXILIAR  NUMBER(16,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                     CODST   NUMBER(4,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                 PORIGINAL  NUMBER(18,6)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF        PERCBASEREDSTFONTE   NUMBER(8,4)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                     VLIPI  NUMBER(18,6)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                   PERCIPI  NUMBER(12,4)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF             PERCBASEREDST   NUMBER(8,4)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF               PERFRETECMV   NUMBER(8,4)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                    NUMCAR   NUMBER(8,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                    NUMPED  NUMBER(10,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                 IMPORTADO   VARCHAR2(1)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF            POSICAORETORNO   VARCHAR2(1)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                  DTCANCEL          DATE                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF             CODFUNCCANCEL   NUMBER(8,0)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF               PERCBASERED   NUMBER(8,4)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                   PERCICM   NUMBER(8,4)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                 CODFILIAL   VARCHAR2(2)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF     DTIMPORTACAOSERVPRINC          DATE                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF        IMPORTADOSERVPRINC   VARCHAR2(1)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF       DTEXPORTACAOSERVINT          DATE                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF          EXPORTADOSERVINT   VARCHAR2(1)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF              DTEXPORTACAO          DATE                                                             Totalizador ato cotepe             OPERACIONAL                        —
PCPEDICANCECF               TOTALIZADOR   VARCHAR2(7)                                                                                 Sem descrição            OPERACIONAL                        —
PCPEDICANCECF                  NUMCUPOM  NUMBER(10,0)                                                              NUMERO DO CUPOM FISCAL            OPERACIONAL                        —
PCPEDICANCECF                    NUMCCF  NUMBER(10,0)                                                        NUMERO CONTADOR CUPOM FISCAL            OPERACIONAL                        —
PCPEDICANCECF                ROTINALANC  VARCHAR2(48)                                                      ROTINA QUE GRAVOU A INFORMACAO            OPERACIONAL                        —
PCPEDICANCECF              CUPOMFECHADO   VARCHAR2(1)                                                       Cancelamento de cupom fechado            OPERACIONAL                        —
PCPEDICANCECF        MOTIVOCANCELAMENTO VARCHAR2(150)                                                              Motivo do cancelamento            OPERACIONAL                        —
PCPEDICANCECF              DESCRICAOPAF VARCHAR2(200)                                           Descrição do produto que apareceu na tela            OPERACIONAL                        —
PCPEDICANCECF                CANCMANUAL   VARCHAR2(1)                                                  Indicador de cancelamento manual.             OPERACIONAL                        —
PCPEDICANCECF                    MD5PAF VARCHAR2(200)                                                   Assinatura MD5 do registro do PAF            OPERACIONAL                        —
PCPEDICANCECF                   CODCEST   VARCHAR2(7)                                                                codigo ceste produto            OPERACIONAL                        —
PCPEDICANCECF OFERTATERCEIROSPROCESSADA   VARCHAR2(1)                                 Indica se a oferta foi processada ou não pelo motor            OPERACIONAL                        —
PCPEDICANCECF                TIPOCANCEL   VARCHAR2(1)                               Define se o cancelamento do item foi parcial ou total            OPERACIONAL                        —
PCPEDICANCECF       INDDEDUZDESONERACAO   NUMBER(1,0) Identifica se houve ou não desoneração ( 0 -sem desoneração / 1 - com desoneração).            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*