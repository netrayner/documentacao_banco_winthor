# 📊 Tabela: PCBLOQUEIOEST

### Estrutura de Colunas e Restrições

       Tabela          Coluna Tipo/Tamanho                                                                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBLOQUEIOEST       CODFILIAL  VARCHAR2(2)                                                                                      Indica o código da filial.            OPERACIONAL                        —
PCBLOQUEIOEST     CODENDERECO  NUMBER(8,0)                                                                                    Indica o código de endereço.            OPERACIONAL                        —
PCBLOQUEIOEST         CODPROD  NUMBER(8,0)                                                                                     Indica´o código do produto.            OPERACIONAL                        —
PCBLOQUEIOEST              QT  NUMBER(8,0)                                                                                            Indica a quantidade.            OPERACIONAL                        —
PCBLOQUEIOEST       CODMOTIVO  NUMBER(8,0)                                                                                      Indica o código do motivo.            OPERACIONAL                        —
PCBLOQUEIOEST          DTLANC         DATE                                                                                    Indica a data de lançamento.            OPERACIONAL                        —
PCBLOQUEIOEST     CODFUNCLANC  NUMBER(8,0)                                                                      Indica o código do funcionário lançamento.            OPERACIONAL                        —
PCBLOQUEIOEST           QTANT  NUMBER(8,0)                                                                                   Indica a quantidade anterior.            OPERACIONAL                        —
PCBLOQUEIOEST       CODROTINA  NUMBER(8,0)                                                                                      Indica o código da rotina.            OPERACIONAL                        —
PCBLOQUEIOEST         CODOPER  VARCHAR2(2)                                                                              Indica o tipo de opeção realizada.            OPERACIONAL                        —
PCBLOQUEIOEST        FUNCRESP VARCHAR2(50)                                                              Indica o código fucionario responsvel pela avaria.            OPERACIONAL                        —
PCBLOQUEIOEST CODENDERECOORIG  NUMBER(8,0)                                            Indica o código do endereço de onde o produto avariado foi retirado.            OPERACIONAL                        —
PCBLOQUEIOEST            DATA         DATE                                                                                      Indica a data do bloqueio.            OPERACIONAL                        —
PCBLOQUEIOEST            TIPO  VARCHAR2(1)                                                                    indica o tipo da operação (Bloq ou Desbloq).            OPERACIONAL                        —
PCBLOQUEIOEST        TIPOBLOQ  VARCHAR2(1)                                                                     Idica tipo do bloqueio (Comercial, Avaria).            OPERACIONAL                        —
PCBLOQUEIOEST     RESPONSAVEL VARCHAR2(60)                                                                   Indica o responsável pelo Bloqueio / Desbloq.            OPERACIONAL                        —
PCBLOQUEIOEST             OBS VARCHAR2(60)                                                                                                     Observação.            OPERACIONAL                        —
PCBLOQUEIOEST        SEMAFORO  NUMBER(2,0)                                                                                    Indica o status do registro.            OPERACIONAL                        —
PCBLOQUEIOEST DTPROCESSAMENTO         DATE                                                                                 Indica a data do processamento.            OPERACIONAL                        —
PCBLOQUEIOEST     NUMTRANSWMS NUMBER(10,0)                                                                              Numero de transação gerada no WMS.            OPERACIONAL                        —
PCBLOQUEIOEST         QTPECAS NUMBER(20,8)                                                                              Numero de transação gerada no WMS.            OPERACIONAL                        —
PCBLOQUEIOEST         NUMLOTE VARCHAR2(15) Número do lote lançado na avaria (PCBLOQUEIOEST.NUMLOTE) para gravar na tabela de integração (PCWMSBLOQUEIOEST)            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*