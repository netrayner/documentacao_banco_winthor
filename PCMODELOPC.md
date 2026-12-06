# 📊 Tabela: PCMODELOPC

### Estrutura de Colunas e Restrições

    Tabela                   Coluna   Tipo/Tamanho                                                                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMODELOPC            CODPLANOCONTA    NUMBER(5,0)                                                                                                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMODELOPC           CODREDUZIDO_PC   VARCHAR2(12)                                                                                                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMODELOPC              CODCONTA_PC   VARCHAR2(40)                                                                                                          Sem descrição            OPERACIONAL                        —
PCMODELOPC               NOME_CONTA   VARCHAR2(50)                                                                                                          Sem descrição            OPERACIONAL                        —
PCMODELOPC                 NATUREZA        CHAR(1)                                                                                                          Sem descrição            OPERACIONAL                        —
PCMODELOPC            NATUREZAGRUPO        CHAR(1)                                                                                                          Sem descrição            OPERACIONAL                        —
PCMODELOPC          ULT_CODREDUZIDO    NUMBER(5,0)                                                                                                          Sem descrição            OPERACIONAL                        —
PCMODELOPC            RECEBE_LANCTO        CHAR(1)                                                                                                          Sem descrição            OPERACIONAL                        —
PCMODELOPC                CODFORNEC    NUMBER(6,0)                   Indica se a Conta Contábil é Analítica de Fornecedor, e qual o Fornecedor ela referencia.             OPERACIONAL                        —
PCMODELOPC              CODCONTAGER   NUMBER(10,0)                                       Relaciona o plano de contas contábil com o plano de contas gerencial.             OPERACIONAL                        —
PCMODELOPC            COMPORBALANCO    VARCHAR2(1)                                                                   Indica as contas que vão compor o balanco.            OPERACIONAL                        —
PCMODELOPC           CONTARESULTADO    VARCHAR2(1)                                                                                 Indica a conta de resultado.            OPERACIONAL                        —
PCMODELOPC                TIPOCONTA    VARCHAR2(1)                                                                                      Indica o tipo de conta.            OPERACIONAL                        —
PCMODELOPC            CODCONTA_SPED   VARCHAR2(20)                                                     Indica o código da conta do plano de contas referencial.            OPERACIONAL                        —
PCMODELOPC                   CODCLI    NUMBER(6,0)                                                                                  Indica o código do cliente.            OPERACIONAL                        —
PCMODELOPC              COMPORFCONT    VARCHAR2(1)                                                                                          Conta compõe FCONT.            OPERACIONAL                        —
PCMODELOPC               OBSERVACAO VARCHAR2(4000)                                                                      Observação sobre a utilização da conta.            OPERACIONAL                        —
PCMODELOPC                   CODRCA   NUMBER(10,0)                                                                        Código RCA vinculado à conta contábil            OPERACIONAL                        —
PCMODELOPC           USACENTROCUSTO    VARCHAR2(1)                                                                     Determina se a conta usa Centro de Custo            OPERACIONAL                        —
PCMODELOPC                COMPORDFC    VARCHAR2(1)                                                                                                  Compõe DFC.            OPERACIONAL                        —
PCMODELOPC         CODCONTA_SPEDECF   VARCHAR2(20)                                                             Indica a conta SPED ECF relacionada àquela conta            OPERACIONAL                        —
PCMODELOPC        TIPOPLANOCONTAREF    VARCHAR2(2)                                                                             Indica o tipo do plano de contas            OPERACIONAL                        —
PCMODELOPC              CODSPEDI053    NUMBER(5,0)                                                                               Codigo da natureza da subconta            OPERACIONAL                        —
PCMODELOPC   CODSUBCONTACORRELATADA   VARCHAR2(50)                                                                            Codigo da subconta da correlatada            OPERACIONAL                        —
PCMODELOPC          COMPORLALURLACS    VARCHAR2(1)                       Quando 'S' a rotina 2138 usará a conta como filtro na lista de lançamentos e de saldos            OPERACIONAL                        —
PCMODELOPC              COMPOE_DMPL    VARCHAR2(1)                                                                              Define se a conta compôS a DMPL            OPERACIONAL                        —
PCMODELOPC              COMPOE_DLPA    VARCHAR2(1)                                                                              Define se a conta compôS a DLPA            OPERACIONAL                        —
PCMODELOPC           LOTEIMPORTACAO   NUMBER(10,0) Campo usando para rastrear um lote de importação feito pela rotina 2127, este valor vem da DFSEQ_IMPCONTABIL            OPERACIONAL                        —
PCMODELOPC     RECEBE_LANCTO_MANUAL    VARCHAR2(1)      Indica se a Conta Contábil pode receber lançamento manual: (S/N) (obs: é dependente de RECEBE_LANCTO=S)            OPERACIONAL                        —
PCMODELOPC         USACENTRORECEITA    VARCHAR2(1)                                                  Valida se a conta contabil utiliza ou não centro de receita            OPERACIONAL                        —
PCMODELOPC CODREDUZIDO_PC_VINCULADO   VARCHAR2(12)                                                                            Conta vínculada ao plano de conta            OPERACIONAL                        —
PCMODELOPC  CODPLANOCONTA_VINCULADO    NUMBER(5,0)                                                                           Código do plano de conta vínculado            OPERACIONAL                        —
PCMODELOPC            ANO_VINCULADO    NUMBER(4,0)                                                           Rerente ao ano anterior a troca de plano de contas            OPERACIONAL                        —
PCMODELOPC       COMPOE_LIVRO_CAIXA    VARCHAR2(1)                                                                       Indica se a conta compõe o livro caixa            OPERACIONAL                        —
PCMODELOPC               DATAULTALT           DATE                                                Indica a data em que foi efetuada a última alteração na conta            OPERACIONAL                        —
PCMODELOPC             DATAINCLUSAO           DATE                                                           Indica a data em que a conta foi criada no sistema            OPERACIONAL                        —
PCMODELOPC  CODAGLUTINACAO_ANTERIOR  VARCHAR2(100)                   Código referente a identificação da conta no ECD enviado pelo cliente anterior ao Winthor.            OPERACIONAL                        —
PCMODELOPC            LIVROAUXTIPOA    VARCHAR2(2)                     Define se a conta compõe o Livro Auxiliar do Tipo A para a escrituração do tipo R no ECD            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*