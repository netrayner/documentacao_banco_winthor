# 📊 Tabela: PCMOVCR

### Estrutura de Colunas e Restrições

 Tabela                Coluna  Tipo/Tamanho                                                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVCR              NUMTRANS  NUMBER(10,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR                  DATA          DATE                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR              CODBANCO   NUMBER(4,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR                CODCOB   VARCHAR2(4)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR                 VALOR  NUMBER(14,2)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR                  TIPO   VARCHAR2(1)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR             HISTORICO VARCHAR2(200)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR               NUMCARR  NUMBER(12,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR               VLSALDO  NUMBER(16,2)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR                  HORA   NUMBER(2,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR                MINUTO   NUMBER(2,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR               CODFUNC   NUMBER(8,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR              DTCONCIL          DATE                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR           CONCILIACAO   VARCHAR2(2)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR           CODCONTADEB  NUMBER(12,0)                                                                              Descricao coluna CODCONTADEB            OPERACIONAL                        —
PCMOVCR          CODCONTACRED  NUMBER(12,0)                                                                             Descricao coluna CODCONTACRED            OPERACIONAL                        —
PCMOVCR                INDICE   VARCHAR2(1)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR             DTESTORNO          DATE                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR           NUMTRANSEST  NUMBER(10,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR         VLSALDOCONCIL  NUMBER(14,2)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR           DTVENCTICKT          DATE                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR            HISTORICO2 VARCHAR2(200)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR              SALDOTMP  NUMBER(14,2)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR              OPERACAO   NUMBER(2,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR             NUMCHEQUE  VARCHAR2(20)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR         CODROTINALANC   NUMBER(6,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR               ESTORNO   VARCHAR2(1)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR         CODFUNCCONCIL   NUMBER(8,0)                                        Matrícula do funcionario que registrou a conciliacao do numerário.            OPERACIONAL                        —
PCMOVCR  CODFUNCESTORNOCONCIL   NUMBER(8,0)                                                      Matricula do funcionário que estornou a conciliação.            OPERACIONAL                        —
PCMOVCR               NUMLANC   NUMBER(8,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR             NUMCARREG   NUMBER(8,0)                     Número do Carregamento, conforme informado na [631 - Lançamento de Depesas/Receitas].            OPERACIONAL                        —
PCMOVCR   DTEXPORTACAOSERVINT          DATE                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR      EXPORTADOSERVINT   VARCHAR2(1)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR    IMPORTADOSERVPRINC   VARCHAR2(1)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR           NUMTRANSECF  NUMBER(10,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR DTIMPORTACAOSERVPRINC          DATE                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR            NUMVALEECF  NUMBER(10,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR                 NUMCX   NUMBER(4,0)                                                                                                       Sem descrição            OPERACIONAL                        —
PCMOVCR           DUPLICBAIXA  NUMBER(10,0)                                                    Número da duplicata utilizada na baixa do lançamento.             OPERACIONAL                        —
PCMOVCR            PRESTBAIXA   VARCHAR2(2)                                       Número da prestação da duplicata utilizada na baixa do lançamento.             OPERACIONAL                        —
PCMOVCR         DTCOMPENSACAO          DATE                         Data de compensação do lançamento, informada pelo usuário. Gravado na rotina 604.            OPERACIONAL                        —
PCMOVCR             CODFILIAL   VARCHAR2(2)                                                                                Indica o código da filial.            OPERACIONAL                        —
PCMOVCR             CODCRECLI   NUMBER(6,0)                                                                              Indica o crédito de cliente.            OPERACIONAL                        —
PCMOVCR            VALORCAIXA  NUMBER(18,6)     Valor movimentação financeira títulos acertados rotina 403 onde a cobrança não seja baixa automática.            OPERACIONAL                        —
PCMOVCR                CODCLI   NUMBER(6,0)                                                                       Código do cliente associado ao DNI.            OPERACIONAL                        —
PCMOVCR         CODFUNCDNICLI   NUMBER(8,0)                                 Código do funcionário responsável por associar o cliente ao deposito DNI.            OPERACIONAL                        —
PCMOVCR       DTASSOCIADNICLI          DATE                                             Data em que foi realizada a associação entre o DNI e Cliente.            OPERACIONAL                        —
PCMOVCR                NUMDOC  VARCHAR2(20)                                                                               Número de identificação DNI            OPERACIONAL                        —
PCMOVCR                NUMSEQ  NUMBER(10,0)                                                          Número sequencial de inserção na tabela PCMOVCR.            OPERACIONAL                        —
PCMOVCR          DATACOMPLETA          DATE                                                                    Grava a data completa da movimentação.            OPERACIONAL                        —
PCMOVCR         DTESTORNOLANC          DATE                                                                   Data de exclusão de movimentação de DNI            OPERACIONAL                        —
PCMOVCR           NUMASSOCDNI  NUMBER(10,0)                                                                   Número de associação de DNI com titulos            OPERACIONAL                        —
PCMOVCR      ROTINALANCAMENTO VARCHAR2(100)                                                 Rotina de lançamento do registro (alimentada por trigger)            OPERACIONAL                        —
PCMOVCR     ROTINACONCILIACAO VARCHAR2(100)                                         Rotina que fez a conciliação do registro (alimentada por trigger)            OPERACIONAL                        —
PCMOVCR     ROTINACOMPENSACAO VARCHAR2(100)                                         Rotina que fez a compensação do registro (alimentada por trigger)            OPERACIONAL                        —
PCMOVCR      DTCOMPENSACAOANT          DATE                                                               Data de compensação anterior do lançamento.            OPERACIONAL                        —
PCMOVCR           COMPENSACAO   VARCHAR2(2)                                                  Indicador do numerario quanto a estar ou não compensado.            OPERACIONAL                        —
PCMOVCR           VLSALDOCOMP  NUMBER(14,2)                                                                                Valor do saldo compensado.            OPERACIONAL                        —
PCMOVCR           CODFUNCCOMP   NUMBER(8,0)                                        Matrícula do funcionario que registrou a compensação do numerário.            OPERACIONAL                        —
PCMOVCR        CODFUNCALTCOMP   NUMBER(8,0)                                               Matricula do funcionário que alterou a data de compensacao.            OPERACIONAL                        —
PCMOVCR      CODPLANOCONTABIL  VARCHAR2(50) Código do plano contábil: Código utilizado na rotina 632 para registrar a mesma informação na rotina 524.            OPERACIONAL                        —
PCMOVCR     IDEXTRATOBANCARIO  NUMBER(20,0)                                                              Relação com a Extrato Bancário(IDLANCAMENTO)            OPERACIONAL                        —
PCMOVCR       CODFUNCCHECKOUT   NUMBER(8,0)                                                                            Código do funcionário do Caixa            OPERACIONAL                        —
PCMOVCR           NUMCHECKOUT   NUMBER(8,0)                                                                                           Número do Caixa            OPERACIONAL                        —
PCMOVCR             DTEMISSAO          DATE                                                                                     Data Emissao do Caixa            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*