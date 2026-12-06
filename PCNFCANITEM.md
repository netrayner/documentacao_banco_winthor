# 📊 Tabela: PCNFCANITEM

### Estrutura de Colunas e Restrições

     Tabela                Coluna  Tipo/Tamanho                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCNFCANITEM           NUMTRANSENT  NUMBER(10,0)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM         NUMTRANSVENDA  NUMBER(10,0)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM          CODFUNCEMITE   NUMBER(8,0)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM           DATAEMISSAO          DATE                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM           CODFUNCCANC   NUMBER(8,0)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM              DATACANC          DATE                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM               CODPROD   NUMBER(6,0)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM                    QT  NUMBER(20,6)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM                PVENDA  NUMBER(18,6)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM               PTABELA  NUMBER(18,6)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM                NUMSEQ  NUMBER(20,0)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM                CODCLI   NUMBER(6,0)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM             CODFORNEC   NUMBER(6,0)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM                MOTIVO  VARCHAR2(60)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM                NUMPED  NUMBER(10,0)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM                NUMCAR   NUMBER(8,0)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM          NUMPEDCOMPRA  NUMBER(10,0)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM             CODROTINA   NUMBER(6,0)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM             DESCRICAO VARCHAR2(100)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM               CODUSUR   NUMBER(4,0)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM               NUMORCA  NUMBER(10,0)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM              PBASERCA  NUMBER(18,6)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM DTIMPORTACAOSERVPRINC          DATE                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM    IMPORTADOSERVPRINC   VARCHAR2(1)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM   DTEXPORTACAOSERVINT          DATE                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM      EXPORTADOSERVINT   VARCHAR2(1)                                                           Sem descrição            OPERACIONAL                        —
PCNFCANITEM              HORACANC          DATE                               Indica a hora do cancelamento.             OPERACIONAL                        —
PCNFCANITEM    DTPEDIMPORTACAOWMS          DATE                   Data de importação WMS do pedido cancelado.            OPERACIONAL                        —
PCNFCANITEM  CODFUNCEXPORTACAOWMS   NUMBER(8,0)                      Código do funcionário da exportação WMS.            OPERACIONAL                        —
PCNFCANITEM       DTEXPORTACAOWMS          DATE                                  Data de exportação para WMS.            OPERACIONAL                        —
PCNFCANITEM           CODAUXILIAR  NUMBER(20,0)                         Indica o código auxiliar da embalagem            OPERACIONAL                        —
PCNFCANITEM         CODSUPERVISOR   NUMBER(4,0)                        Indica o código do SUPERVISOR por item            OPERACIONAL                        —
PCNFCANITEM        CODPROMOCAOMED   NUMBER(9,0)                                Código da Promoção Medicamento            OPERACIONAL                        —
PCNFCANITEM           SERVICO_WTA  VARCHAR2(48) Indica a versão do serviço do WTA que inseriu aquele registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*