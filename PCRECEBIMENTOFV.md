# 📊 Tabela: PCRECEBIMENTOFV

### Estrutura de Colunas e Restrições

         Tabela           Coluna   Tipo/Tamanho                                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRECEBIMENTOFV        NUMPEDRCA   NUMBER(10,0)                                               Numero do pedido do palm    CHAVE PRIMÁRIA (PK)                        —
PCRECEBIMENTOFV          CODUSUR    NUMBER(4,0)                                                Codigo do RCA do pedido    CHAVE PRIMÁRIA (PK)                        —
PCRECEBIMENTOFV    NUMTRANSVENDA   NUMBER(10,0)                                   Numtranvenda gerado pelo faturamento            OPERACIONAL                        —
PCRECEBIMENTOFV   NUMRECEBIMENTO    NUMBER(2,0)                                                  Numero do recebimento    CHAVE PRIMÁRIA (PK)                        —
PCRECEBIMENTOFV           CODCLI    NUMBER(6,0)                                                      Codigo do cliente            OPERACIONAL                        —
PCRECEBIMENTOFV            PREST    VARCHAR2(2)                                                 Parcela do recebimento    CHAVE PRIMÁRIA (PK)                        —
PCRECEBIMENTOFV           DUPLIC   NUMBER(10,0)                                               Numero da nota do pedido            OPERACIONAL                        —
PCRECEBIMENTOFV            VALOR   NUMBER(10,2)                                                   Valor do recebimento            OPERACIONAL                        —
PCRECEBIMENTOFV           CODCOB    VARCHAR2(4)                                      Codigo de cobrança do recebimento            OPERACIONAL                        —
PCRECEBIMENTOFV        CODFILIAL    VARCHAR2(2)                                                       Codigo da Filial            OPERACIONAL                        —
PCRECEBIMENTOFV         NUMBANCO    NUMBER(4,0)                                                        Numero do banco            OPERACIONAL                        —
PCRECEBIMENTOFV       NUMAGENCIA    NUMBER(4,0)                                                      Numero da agencia            OPERACIONAL                        —
PCRECEBIMENTOFV        NUMCHEQUE    NUMBER(8,0)                                                       Numero do Cheque            OPERACIONAL                        —
PCRECEBIMENTOFV              OBS   VARCHAR2(20)                                                             observação            OPERACIONAL                        —
PCRECEBIMENTOFV             OBS2   VARCHAR2(60)                                                           Observação 2            OPERACIONAL                        —
PCRECEBIMENTOFV       CODFUNCINC    NUMBER(8,0)                        Codigo do Funcionario que incluiu o recebimento            OPERACIONAL                        —
PCRECEBIMENTOFV         CODBANCO    NUMBER(4,0)                                                        Codigo do banco            OPERACIONAL                        —
PCRECEBIMENTOFV NUMCONTACORRENTE   NUMBER(10,0)                                               Numero da conta corrente            OPERACIONAL                        —
PCRECEBIMENTOFV         CGCCPFCH   VARCHAR2(18)                                          Cgc/Cpf do emitente do cheque            OPERACIONAL                        —
PCRECEBIMENTOFV        DVAGENCIA    NUMBER(1,0)                                          Digito verificador da agencia            OPERACIONAL                        —
PCRECEBIMENTOFV         DVCHEQUE    NUMBER(1,0)                                           Digito verificador do cheque            OPERACIONAL                        —
PCRECEBIMENTOFV          DVCONTA    NUMBER(1,0)                                            Digito verificador da conta            OPERACIONAL                        —
PCRECEBIMENTOFV       DTINCLUSAO           DATE                                        Data de inclsuao do recebimento            OPERACIONAL                        —
PCRECEBIMENTOFV        DTEMISSAO           DATE                                         Data de emissao do recebimento            OPERACIONAL                        —
PCRECEBIMENTOFV           DTVENC           DATE                                      Data de vencimento do recebimento            OPERACIONAL                        —
PCRECEBIMENTOFV    NOSSONUMBANCO   VARCHAR2(30)                                                                    Sem descrição            OPERACIONAL                        —
PCRECEBIMENTOFV         CODBARRA   VARCHAR2(44)                                                       Codigo de barras            OPERACIONAL                        —
PCRECEBIMENTOFV         LINHADIG   VARCHAR2(65)                                                                    Sem descrição            OPERACIONAL                        —
PCRECEBIMENTOFV       VERIFICADO    NUMBER(1,0)                                                  Controle de validação            OPERACIONAL                        —
PCRECEBIMENTOFV    OBSERVACAO_PC VARCHAR2(4000)                                               Observação da importação            OPERACIONAL                        —
PCRECEBIMENTOFV           NUMCAR    NUMBER(8,0)                                                 Nùmero do Carregamento            OPERACIONAL                        —
PCRECEBIMENTOFV   COMPENSACAOBCO    NUMBER(3,0)                                              Banco Compensão do cheque            OPERACIONAL                        —
PCRECEBIMENTOFV           TXPERM   NUMBER(10,2)                                Sentido reversoJUROS RECEBIDOS PELO RCA            OPERACIONAL                        —
PCRECEBIMENTOFV        CANCELADO    VARCHAR2(1) INDICA SE O DESDOBRAMENTO FOI OU NÃO CANCELADO PELO RCA (S=SIM, N=NAO)            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*