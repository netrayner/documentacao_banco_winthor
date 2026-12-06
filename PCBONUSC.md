# 📊 Tabela: PCBONUSC

### Estrutura de Colunas e Restrições

  Tabela                 Coluna  Tipo/Tamanho                                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBONUSC               NUMBONUS  NUMBER(10,0)                                                  Descricao coluna NUMBONUS    CHAVE PRIMÁRIA (PK)                        —
PCBONUSC              DATABONUS          DATE                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                  QTNFS   NUMBER(6,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC             VALORTOTAL  NUMBER(14,2)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC              PESOTOTAL  NUMBER(14,2)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                 DATARM          DATE                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC              CODFUNCRM   NUMBER(8,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                    OBS VARCHAR2(240)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC           DTFECHAMENTO          DATE                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC           CODFUNCBONUS   NUMBER(8,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC           CODFUNCFECHA   NUMBER(8,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC              CODFILIAL   VARCHAR2(2)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                  PLACA  VARCHAR2(30)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC              TIPOSENHA   VARCHAR2(1)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                   HORA   NUMBER(2,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                 MINUTO   NUMBER(2,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                  SENHA   NUMBER(6,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC              TIPOCARGA   VARCHAR2(1)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                   PESO  NUMBER(10,2)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC        CODFORNECTRANSP   NUMBER(6,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                   OBS1  VARCHAR2(60)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                   OBS2  VARCHAR2(60)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC           TIPODESCARGA   VARCHAR2(1)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC             VLDESCARGA  NUMBER(14,2)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC             DTDESCARGA          DATE                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC          NUMVIASRECIBO   NUMBER(2,0)                                      Indica a quantidade de vias impressa.            OPERACIONAL                        —
PCBONUSC           CALCDESCARGA   VARCHAR2(1)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC            VLDESCARGAP  NUMBER(14,2)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC            VLDESCARGAV  NUMBER(14,2)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC        TOTPESODESCARGA  NUMBER(14,4)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC      TOTVOLUMEDESCARGA  NUMBER(14,4)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC               DTCANCEL          DATE                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC          CODFUNCCANCEL   NUMBER(8,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC           MOTIVOCANCEL  VARCHAR2(40)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                   OBS3 VARCHAR2(150)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                   OBS4 VARCHAR2(150)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                   OBS5 VARCHAR2(150)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC            VLINFORMADO  NUMBER(14,2)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                    BOX   NUMBER(6,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC          NOMEMOTORISTA  VARCHAR2(60)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC    QTBLOQUEADALIBERADA   VARCHAR2(1)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC                EMITIDO   VARCHAR2(1)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC         MINUTOMONTAGEM   NUMBER(2,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC           HORAMONTAGEM   NUMBER(2,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC           PESOBALANCA1  NUMBER(14,2)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC           PESOBALANCA2  NUMBER(14,2)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC            VLADICIONAL  NUMBER(20,2)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC    CODBANCORECDESCARGA   NUMBER(4,0)                                     Indica o banco do calculo de descarga.            OPERACIONAL                        —
PCBONUSC             VLDESCONTO  NUMBER(20,2)                                   Valor do desconto no recibo de descarga.            OPERACIONAL                        —
PCBONUSC           NUMVIASBONUS   NUMBER(3,0)                           Indica a quantidade de cópias emitidas do bonus.            OPERACIONAL                        —
PCBONUSC     CODBANCORECREMONTE   NUMBER(4,0)                                                  Indica o código do banco.            OPERACIONAL                        —
PCBONUSC   NUMVIASRECIBOREMONTE   NUMBER(2,0)                                      Indica o número de vias de impressão.            OPERACIONAL                        —
PCBONUSC       QTPALETESREMONTE   NUMBER(6,0)                                            Indica a quantidade de paletes.            OPERACIONAL                        —
PCBONUSC              VLREMONTE  NUMBER(20,2)                                                 Indica o valor do remonte.            OPERACIONAL                        —
PCBONUSC      DATAFECHACOMPLETA          DATE                                                  Indica a data fechamento.            OPERACIONAL                        —
PCBONUSC             DTMONTAGEM          DATE                                        Indica a data de montagem do bônus.            OPERACIONAL                        —
PCBONUSC      DTFECHAMENTOTOTAL          DATE                                  Indica a Data e hora de fechamento bonus.            OPERACIONAL                        —
PCBONUSC        NUMTRANSENTLOTE  NUMBER(10,0)                                           NUMERO TRANSAÇÃO ENTRADA DE LOTE            OPERACIONAL                        —
PCBONUSC      NUMTRANSVENDALOTE  NUMBER(10,0)                                          NUMERO TRANSAÇÃO DE VENDA DE LOTE            OPERACIONAL                        —
PCBONUSC       TIPODOCMOTORISTA   VARCHAR2(3)                                             Tipo do documento do motorista            OPERACIONAL                        —
PCBONUSC        NUMDOCMOTORISTA  VARCHAR2(15)                                           Numero do documento do motorista            OPERACIONAL                        —
PCBONUSC     DTCHEGADAMOTORISTA          DATE                                        Data e hora de chegada do motorista            OPERACIONAL                        —
PCBONUSC ENDERECAMENTOPORPALETE       CHAR(1)                         Informa se o bônus será endereçado palete a palete            OPERACIONAL                        —
PCBONUSC         UTILIZOUPREENT   VARCHAR2(1) Verifica se o bônus vai ser utilizando a pré-entrada ou nota fiscal normal            OPERACIONAL                        —
PCBONUSC               DATACONF          DATE                              Indica o início da conferência do recebimento            OPERACIONAL                        —
PCBONUSC                  USARF   VARCHAR2(1)                                   Validar se a conferência bonus e por RF.            OPERACIONAL                        —
PCBONUSC             ESTBONIFIC   VARCHAR2(1)                                                         Estoque bonificado            OPERACIONAL                        —
PCBONUSC       LIBERAESTENTMERC   VARCHAR2(1)                                   Libera estoque na entrada de mercadoria             OPERACIONAL                        —
PCBONUSC     LIBERAESTFECHBONUS   VARCHAR2(1)                                  Libera estoque bloq. no fechamento bônus.            OPERACIONAL                        —
PCBONUSC           CODFUNCMONT6   NUMBER(8,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC            DTLANCRECEB          DATE                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC            CODFUNCLANC   NUMBER(8,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC           CODFUNCMONT5   NUMBER(8,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC           CODFUNCMONT4   NUMBER(8,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC           CODFUNCMONT3   NUMBER(8,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC           CODFUNCMONT2   NUMBER(8,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC           CODFUNCMONT1   NUMBER(8,0)                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSC           DTINTEGRACAO          DATE                                                Data de integração do bônus            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*