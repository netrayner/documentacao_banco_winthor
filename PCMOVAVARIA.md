# 📊 Tabela: PCMOVAVARIA

### Estrutura de Colunas e Restrições

     Tabela          Coluna Tipo/Tamanho                                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVAVARIA            DATA         DATE                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVAVARIA         CODPROD  NUMBER(6,0)                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVAVARIA          CODCLI  NUMBER(9,0)                                                                   Descricao coluna CODCLI            OPERACIONAL                        —
PCMOVAVARIA              QT NUMBER(20,6)                                                                       Descricao coluna QT            OPERACIONAL                        —
PCMOVAVARIA         CODOPER  VARCHAR2(2)                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVAVARIA  NUMTRANSCPAGAR  NUMBER(8,0)                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVAVARIA     CODFUNCLANC  NUMBER(8,0)                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVAVARIA         NUMNOTA NUMBER(10,0)                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVAVARIA     NUMTRANSENT NUMBER(10,0)                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVAVARIA   NUMTRANSVENDA NUMBER(10,0)                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVAVARIA             OBS VARCHAR2(60)                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVAVARIA        DTMOVLOG         DATE                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVAVARIA       CODFILIAL  VARCHAR2(2)                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVAVARIA         NUMLOTE VARCHAR2(15)                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVAVARIA   CODROTINALANC  NUMBER(6,0)                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVAVARIA        CODDEVOL  NUMBER(4,0)                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVAVARIA       CODROTINA  NUMBER(6,0)                                         Indica o código da rotina que incluiu o registro.            OPERACIONAL                        —
PCMOVAVARIA     NUMTRANSWMS NUMBER(10,0)                                                        Numero de transação gerada no WMS.            OPERACIONAL                        —
PCMOVAVARIA DTEXPORTACAOWMS         DATE                                                                 Data da exportação do WMS            OPERACIONAL                        —
PCMOVAVARIA DTIMPORTACAOWMS         DATE                                                                 Data de importação do WMS            OPERACIONAL                        —
PCMOVAVARIA     CODDEPOSITO NUMBER(10,0)                                                                        Código do Depósito            OPERACIONAL                        —
PCMOVAVARIA   IDENTIFICADOR NUMBER(10,0) Número da transação de entrada, saída ou bônus usado para movimentar o estoque bloqueado.            OPERACIONAL                        —
PCMOVAVARIA       DTESTORNO         DATE                       Data do estorno da operação de bloqueio do estoque na tabela PCEST.            OPERACIONAL                        —
PCMOVAVARIA  CODFUNCESTORNO  NUMBER(8,0)                                            Código do funcionário que estornou o bloqueio.            OPERACIONAL                        —
PCMOVAVARIA   ROTINAESTORNO VARCHAR2(48)                                         Código da rotina que fez o estorno do lançamento.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*