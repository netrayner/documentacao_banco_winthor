# 📊 Tabela: PCCOMRCAI

### Estrutura de Colunas e Restrições

   Tabela         Coluna  Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMRCAI         CODCLI   NUMBER(6,0)                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI        CODUSUR   NUMBER(4,0)                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI  CODSUPERVISOR   NUMBER(8,0)                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI         CODCOB   VARCHAR2(4)                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI         DUPLIC  NUMBER(10,0)                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI         DTVENC          DATE                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI          DTPAG          DATE                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI          VALOR  NUMBER(12,2)                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI          VPAGO  NUMBER(12,2)                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI     VLCOMISSAO  NUMBER(12,2)                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI        VLVENDA  NUMBER(12,2)                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI VLBASECOMISSAO  NUMBER(12,2)                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI    TIPOCALCULO   VARCHAR2(1)                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI    CODCOMISSAO  NUMBER(10,0)                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI     DATAINICIO          DATE                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI        DATAFIM          DATE                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI      CODFILIAL   VARCHAR2(2)                                     Sem descrição            OPERACIONAL                        —
PCCOMRCAI          PREST   VARCHAR2(2)                    Prestação do título.            OPERACIONAL                        —
PCCOMRCAI      DTEMISSAO          DATE              Data de emissão do título.            OPERACIONAL                        —
PCCOMRCAI    CODEMITENTE   NUMBER(8,0) Codigo do emitente do pedido de compra.            OPERACIONAL                        —
PCCOMRCAI         PERCOM   NUMBER(7,4)          Percentual de comissão do item            OPERACIONAL                        —
PCCOMRCAI         NUMSEQ  NUMBER(18,0)                    Vínculo com PCCOMRCA            OPERACIONAL                        —
PCCOMRCAI         ORIGEM VARCHAR2(100)                    Origem da Informação            OPERACIONAL                        —
PCCOMRCAI    NUMTRANSENT  NUMBER(10,0)                    Transação de Entrada            OPERACIONAL                        —
PCCOMRCAI  NUMTRANSVENDA  NUMBER(10,0)                      Transação de Saída            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*