# 📊 Tabela: PC_LOG_CONFIG_1248

### Estrutura de Colunas e Restrições

            Tabela           Coluna Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PC_LOG_CONFIG_1248          CODUSUR       NUMBER                                   CODIGO DO USUARIO            OPERACIONAL                        —
PC_LOG_CONFIG_1248            DTLOG         DATE                        DATA DA INCLUSAO DO REGISTRO            OPERACIONAL                        —
PC_LOG_CONFIG_1248           ROTINA VARCHAR2(40)                                    NUMERO DA ROTINA            OPERACIONAL                        —
PC_LOG_CONFIG_1248     TIPO_PERIODO  VARCHAR2(1)                                        TIPO PERIODO            OPERACIONAL                        —
PC_LOG_CONFIG_1248    CALC_COMISSAO  VARCHAR2(1)                                       CAL. COMISSAO            OPERACIONAL                        —
PC_LOG_CONFIG_1248         CRITERIO  VARCHAR2(1)                                            CRITERIO            OPERACIONAL                        —
PC_LOG_CONFIG_1248         TIPO_RCA  VARCHAR2(1)                                            TIPO RCA            OPERACIONAL                        —
PC_LOG_CONFIG_1248   VALOR_RECEBIDO  VARCHAR2(1)                                      VALOR RECEBIDO            OPERACIONAL                        —
PC_LOG_CONFIG_1248   TIPO_RELATORIO  VARCHAR2(1)                                   TIPO DO RELATORIO            OPERACIONAL                        —
PC_LOG_CONFIG_1248  TIPO_RELATORIO2  VARCHAR2(1)                                  TIPO  DO RELATORIO            OPERACIONAL                        —
PC_LOG_CONFIG_1248  OB_TIPO_COM_COB  VARCHAR2(1)               OBEDECER TIPO DE COMISSAO DA COBRANÇA            OPERACIONAL                        —
PC_LOG_CONFIG_1248    CONS_ICMS_RET  VARCHAR2(1)                              CONSIDERAR ICMS RETIDO            OPERACIONAL                        —
PC_LOG_CONFIG_1248 DED_CRED_CLIENTE  VARCHAR2(1) DEDUZIR CREDITO DE CLIENTE PROVENIENTE DE DEVOLUÇÃO            OPERACIONAL                        —
PC_LOG_CONFIG_1248  NAO_IMPRIM_PERC  VARCHAR2(1)                             NÃO IMPRIMIR % COMISSAO            OPERACIONAL                        —
PC_LOG_CONFIG_1248  IMPRIM_REC_PGTO  VARCHAR2(1)                           IMPRIMIR RECIBO PAGAMENTO            OPERACIONAL                        —
PC_LOG_CONFIG_1248  NAO_IMPRIM_VALE  VARCHAR2(1)                                  NÃO IMPRIMIR VALES            OPERACIONAL                        —
PC_LOG_CONFIG_1248   EMAIL_PARA_RCA  VARCHAR2(1)                                      EMAIL PARA RCA            OPERACIONAL                        —
PC_LOG_CONFIG_1248 NAO_IMP_RES_INAD  VARCHAR2(1)                   NÃO IMPRIMIR RESUMO INADIMPLENCIA            OPERACIONAL                        —
PC_LOG_CONFIG_1248  CONS_VL_EST_TIT  VARCHAR2(1)                CONSIDERAR VALOR ESTORNADO DO TITULO            OPERACIONAL                        —
PC_LOG_CONFIG_1248  EMIT_TIT_COM_PG  VARCHAR2(1)                    EMITIR TITULOS COM COMISSAO PAGA            OPERACIONAL                        —
PC_LOG_CONFIG_1248   IMP_NUM_DUPLIC  VARCHAR2(1)                               IMPRIMIR Nº DUPLICATA            OPERACIONAL                        —
PC_LOG_CONFIG_1248     COMISSAO_RAT  VARCHAR2(1)                                    COMISSÃO RATEADA            OPERACIONAL                        —
PC_LOG_CONFIG_1248 IMP_COM_TIT_N_PG  VARCHAR2(1)    IMPRIMIR COMISSAO A RECEBER DE TITULOS NÃO PAGOS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*