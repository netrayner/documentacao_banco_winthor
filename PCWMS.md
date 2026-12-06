# 📊 Tabela: PCWMS

### Estrutura de Colunas e Restrições

Tabela                Coluna Tipo/Tamanho                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
 PCWMS               CODPROD  NUMBER(6,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS              NUMBONUS  NUMBER(6,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS                    QT NUMBER(20,8)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS               CODOPER  VARCHAR2(2)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS                NUMCAR  NUMBER(8,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS               NUMLOTE VARCHAR2(15)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS                CODCLI  NUMBER(6,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS            CODVEICULO  NUMBER(4,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS            MAPAGERADO  VARCHAR2(1)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS            ABASTECIDO  VARCHAR2(1)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS               DATAWMS         DATE                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS              DTCANCEL         DATE                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS             CODROTINA  NUMBER(6,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS               DESTINO VARCHAR2(20)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS                NUMPED NUMBER(10,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS            CODDISTRIB  VARCHAR2(4)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS           NUMVIASMAPA  NUMBER(2,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS           NUMTRANSWMS NUMBER(10,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS               TOTPESO NUMBER(12,4)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS             TOTVOLUME NUMBER(12,4)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS         NUMSEQENTREGA NUMBER(20,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS               NUMNOTA NUMBER(10,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS             CODFILIAL  VARCHAR2(2)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS                 DTENT         DATE                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS             CODFORNEC  NUMBER(9,0)                                          Descricao coluna CODFORNEC            OPERACIONAL                        —
 PCWMS           NUMTRANSENT NUMBER(10,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS               VLTOTAL NUMBER(12,2)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS   TIPOEMBALAGEMPEDIDO  VARCHAR2(1)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS                PVENDA NUMBER(18,6)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS             DTENTREGA         DATE                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS              CODPRACA  NUMBER(4,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS           CODFUNCCONF  NUMBER(8,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS      CODFUNCEMBALADOR  NUMBER(8,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS        HORAINICIALSEP  NUMBER(2,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS      MINUTOINICIALSEP  NUMBER(2,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS          HORAFINALSEP  NUMBER(2,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS        MINUTOFINALSEP  NUMBER(2,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS            PVENDABASE NUMBER(10,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS            QTSEPARADA NUMBER(20,8)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS         NUMTRANSVENDA NUMBER(10,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS    SEPARACAOCONCLUIDA  VARCHAR2(1)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS              TIPOMAPA  VARCHAR2(1)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS              QTUNITCX NUMBER(12,2)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS            QTTOTPALCX NUMBER(10,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS              QTPALETE NUMBER(10,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS                  QTCX NUMBER(10,0)                                               Descricao coluna QTCX            OPERACIONAL                        —
 PCWMS                  QTUN NUMBER(16,6)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS                NUMSEQ  NUMBER(8,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS                 QTBOX NUMBER(20,8)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS             DTGERACAO         DATE                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS           CODFUNCGERA  NUMBER(8,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS            FRACIONADO  VARCHAR2(1)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS               BLOCADO  VARCHAR2(1)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS              QTAVARIA NUMBER(20,6)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS        NUMSEQMONTAGEM  NUMBER(4,0)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS           QTBLOQUEADA NUMBER(20,6)                                      Indica a quantidade bloqueada.            OPERACIONAL                        —
 PCWMS       CODFILIALORIGEM  VARCHAR2(2) Indica o código da filial de gestão que originou o registro no WMS.            OPERACIONAL                        —
 PCWMS                 NUMOP VARCHAR2(20)                    Numero da ordem de produção gerada no módulo 16.            OPERACIONAL                        —
 PCWMS               QTPECAS NUMBER(20,8)                                           Campo para peso variável.            OPERACIONAL                        —
 PCWMS           QTPECASORIG NUMBER(14,6)                                        QUANTIDADE DE PEÇAS ORIGINAL            OPERACIONAL                        —
 PCWMS              QTCXORIG NUMBER(14,6)                                       QUANTIDADE DE CAIXAS ORIGINAL            OPERACIONAL                        —
 PCWMS          LISTARPEDIDO  VARCHAR2(1)                 VALIDAR SE UM DETERMINADO PEDIDO JÁ FOI PROCESSADO.            OPERACIONAL                        —
 PCWMS     DTINICIOPROMOLOTE         DATE                                            Data inicial da promoção            OPERACIONAL                        —
 PCWMS        DTFIMPROMOLOTE         DATE                                              Data final da promoção            OPERACIONAL                        —
 PCWMS NUMTRANSABASTECIMENTO NUMBER(10,0)                                      Número transação abastecimento            OPERACIONAL                        —
 PCWMS          QTANTECIPADA NUMBER(20,8)                              A qtde que foi antecipada na separação            OPERACIONAL                        —
 PCWMS           CODPRODACAB  NUMBER(8,0)                                         "Código do produto acabado"            OPERACIONAL                        —
 PCWMS                 QTANT NUMBER(14,6)                                                                 Sem descrição            OPERACIONAL                        —
 PCWMS            DTMXSALTER         DATE                                                                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*