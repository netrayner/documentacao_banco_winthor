# 📊 Tabela: PCAUTORI

### Estrutura de Colunas e Restrições

  Tabela                Coluna Tipo/Tamanho                                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAUTORI         NRAUTORIZACAO NUMBER(10,0)                                                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAUTORI       DATAAUTORIZACAO         DATE                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI               CODUSUR  NUMBER(4,0)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI                CODCLI  NUMBER(6,0)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI               CODPROD NUMBER(10,0)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI              CODPLPAG  NUMBER(4,0)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI         PERCDESCAUTOR NUMBER(18,6)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI       DATA_UTILIZACAO         DATE                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI         CODFUNCUTILIZ  NUMBER(8,0)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI          STATUSUTILIZ  VARCHAR2(1)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI           PVENDAATUAL NUMBER(18,6)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI                NUMPED NUMBER(10,0)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI              PVENDIDO NUMBER(12,3)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI            EXCEDECOTA  VARCHAR2(1)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI       CODFUNCCADASTRO  NUMBER(8,0)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI             NUMREGIAO  NUMBER(4,0)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI             CODFILIAL  VARCHAR2(2)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI            GERADEBRCA  VARCHAR2(1)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI       INICIOINTERVALO NUMBER(18,6)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI          FIMINTERVALO NUMBER(18,6)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI              NUMCAIXA  NUMBER(4,0)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI              NUMCUPOM NUMBER(10,0)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI            SERIEEQUIP VARCHAR2(30)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI        BASECREDDEBRCA  VARCHAR2(1)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI                   OBS VARCHAR2(80)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI            QTVENDAECF NUMBER(20,6)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI          AFETAPERDESC  VARCHAR2(1)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI           CODAUXILIAR NUMBER(16,0)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI   DTEXPORTACAOSERVINT         DATE                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI      EXPORTADOSERVINT  VARCHAR2(1)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI DTIMPORTACAOSERVPRINC         DATE                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI    IMPORTADOSERVPRINC  VARCHAR2(1)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI                PERCOM  NUMBER(6,2)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI        APENASPLPAGMAX  VARCHAR2(1)                 Definir se esta autorização será valida para outros planos.            OPERACIONAL                        —
PCAUTORI             CODFUNCCX  NUMBER(8,0)                                    Indica o código do funcionário do caixa.            OPERACIONAL                        —
PCAUTORI             NUMPEDECF NUMBER(10,0)                                    Indica o código do funcionário do caixa.            OPERACIONAL                        —
PCAUTORI      NRAUTORIZACAOECF NUMBER(10,0)                                    Indica o número de autorização do caixa.            OPERACIONAL                        —
PCAUTORI              ENVIARFV  VARCHAR2(1)                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI     TIPOCONTACORRENTE  VARCHAR2(1)              Tipo de conta corrente movimentada: RCA, Supervisor ou Gerente            OPERACIONAL                        —
PCAUTORI              NUMVERBA  NUMBER(8,0)                                          Nr. da verba atribuída a campanha.            OPERACIONAL                        —
PCAUTORI        PERCCUSTFORNEC NUMBER(12,4)                                        Percentual custeado pelo fornecedor.            OPERACIONAL                        —
PCAUTORI            DTMXSALTER         DATE                                                                         Sem descrição            OPERACIONAL                        —
PCAUTORI     NUMPEDSOLICITANTE NUMBER(10,0)            Numero do pedido que solicitou aprovação automática de desconto.            OPERACIONAL                        —
PCAUTORI   PVENDIDOSOLICITANTE NUMBER(12,3)                                   Preço de venda solicitado para aprovação.            OPERACIONAL                        —
PCAUTORI         NUMSEQITEMPED NUMBER(20,0)                                       Numero de sequencia do item do pedido            OPERACIONAL                        —
PCAUTORI        QTDSOLICITANTE NUMBER(18,6) Quantidade vendida no momento da criação do pedido de autorização de venda.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*