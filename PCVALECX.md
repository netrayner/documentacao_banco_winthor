# 📊 Tabela: PCVALECX

### Estrutura de Colunas e Restrições

  Tabela                Coluna  Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVALECX               NUMVALE  NUMBER(10,0)                                Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCVALECX                DTLANC          DATE                                Sem descrição            OPERACIONAL                        —
PCVALECX                  TIPO   VARCHAR2(1)                                Sem descrição            OPERACIONAL                        —
PCVALECX             HISTORICO VARCHAR2(200)                                Sem descrição            OPERACIONAL                        —
PCVALECX               CODFUNC   NUMBER(8,0)                                Sem descrição            OPERACIONAL                        —
PCVALECX                 NUMCX   NUMBER(8,0)                                Sem descrição            OPERACIONAL                        —
PCVALECX                CODCOB   VARCHAR2(4)                                Sem descrição            OPERACIONAL                        —
PCVALECX                 VALOR  NUMBER(12,2)                                Sem descrição            OPERACIONAL                        —
PCVALECX               DTFECHA          DATE                                Sem descrição            OPERACIONAL                        —
PCVALECX          CODFUNCFECHA   NUMBER(8,0)                                Sem descrição            OPERACIONAL                        —
PCVALECX              CODBANCO   NUMBER(4,0)                                Sem descrição            OPERACIONAL                        —
PCVALECX         NUMSERIEEQUIP  VARCHAR2(30)                                Sem descrição            OPERACIONAL                        —
PCVALECX            NUMVALEECF  NUMBER(10,0)                                Sem descrição            OPERACIONAL                        —
PCVALECX              HORALANC   NUMBER(2,0)                                Sem descrição            OPERACIONAL                        —
PCVALECX            MINUTOLANC   NUMBER(2,0)                                Sem descrição            OPERACIONAL                        —
PCVALECX      EXPORTADOSERVINT   VARCHAR2(1)                                Sem descrição            OPERACIONAL                        —
PCVALECX   DTEXPORTACAOSERVINT          DATE                                Sem descrição            OPERACIONAL                        —
PCVALECX    IMPORTADOSERVPRINC   VARCHAR2(1)                                Sem descrição            OPERACIONAL                        —
PCVALECX  NUMVALEINTERMEDIARIO  NUMBER(10,0)                                Sem descrição            OPERACIONAL                        —
PCVALECX DTIMPORTACAOSERVPRINC          DATE                                Sem descrição            OPERACIONAL                        —
PCVALECX             CODCRECLI   NUMBER(6,0)       Indica o crédito de cliente.            OPERACIONAL                        —
PCVALECX           TIPOSANGRIA   VARCHAR2(1) Indica o tipo de sangria efetuada.            OPERACIONAL                        —
PCVALECX              NUMTRANS  NUMBER(10,0)               Número de transação.            OPERACIONAL                        —
PCVALECX    NUMFECHAMENTOMOVCX  NUMBER(10,0)               Numero de fechamento            OPERACIONAL                        —
PCVALECX         DTMOVIMENTOCX          DATE                 Data de fechamento            OPERACIONAL                        —
PCVALECX         CODUSURAUTORI  NUMBER(13,0) Código usuário liberou SANG ou SUP            OPERACIONAL                        —
PCVALECX             NUMMALOTE  VARCHAR2(40)                   Número do malote            OPERACIONAL                        —
PCVALECX              NUMLACRE  VARCHAR2(40)                    Número do lacre            OPERACIONAL                        —
PCVALECX       DATACONFERENCIA          DATE                Data de conferência            OPERACIONAL                        —
PCVALECX        VALORCONFERIDO  NUMBER(12,2)                    Valor conferido            OPERACIONAL                        —
PCVALECX       RECNUM_PCCORREN   NUMBER(8,0)          Recnum da tabela PCCORREN            OPERACIONAL                        —
PCVALECX    NUMTRANSVENDAPREST  NUMBER(10,0)           NUMTRANSVENDA DO PCPREST            OPERACIONAL                        —
PCVALECX                 PREST   VARCHAR2(2)                   PREST DA PCPREST            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*