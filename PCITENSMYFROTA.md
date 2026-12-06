# 📊 Tabela: PCITENSMYFROTA

### Estrutura de Colunas e Restrições

        Tabela              Coluna   Tipo/Tamanho                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCITENSMYFROTA            CODGRUPO    VARCHAR2(3)                                           Grupo do Lançamento.            OPERACIONAL                        —
PCITENSMYFROTA IDINTEGRACAOMYFROTA            RAW                                           Chave da integração.            OPERACIONAL                        —
PCITENSMYFROTA              VIAGEM   VARCHAR2(80)                                          Viagem do Lançamento.            OPERACIONAL                        —
PCITENSMYFROTA          CODVEICULO    NUMBER(4,0)                                         Veículo do Lançamento.            OPERACIONAL                        —
PCITENSMYFROTA                ITEM   VARCHAR2(80)                                            Item do Lançamento.            OPERACIONAL                        —
PCITENSMYFROTA      DATALANCAMENTO           DATE                                               Data lançamento.            OPERACIONAL                        —
PCITENSMYFROTA      DATAVENCIMENTO           DATE                                               Data vencimento.            OPERACIONAL                        —
PCITENSMYFROTA           CODFORNEC    NUMBER(6,0)                                        Parceiro do Lançamento.            OPERACIONAL                        —
PCITENSMYFROTA          QUANTIDADE   NUMBER(12,4)                                                    Quantidade.            OPERACIONAL                        —
PCITENSMYFROTA       VALORUNITARIO   NUMBER(12,4)                                                Valor unitário.            OPERACIONAL                        —
PCITENSMYFROTA                ROTA   VARCHAR2(80)                                            Rota do Lançamento.            OPERACIONAL                        —
PCITENSMYFROTA           DOCUMENTO   VARCHAR2(40)                                       Documento do Lançamento.            OPERACIONAL                        —
PCITENSMYFROTA          OBSERVACAO VARCHAR2(2000)                                      Observação do Lançamento.            OPERACIONAL                        —
PCITENSMYFROTA           INTEGRADO    VARCHAR2(1)                               Lançamento integrado com PCLANC.            OPERACIONAL                        —
PCITENSMYFROTA            CODCONTA   NUMBER(10,0)                       Código da conta gerencial do lançamento.            OPERACIONAL                        —
PCITENSMYFROTA           CODFILIAL    VARCHAR2(2)                                Código da Filial do lançamento.            OPERACIONAL                        —
PCITENSMYFROTA            NUMBANCO   NUMBER(14,2)                    Número do Banco de movimentação financeira.            OPERACIONAL                        —
PCITENSMYFROTA            CODMOEDA    VARCHAR2(4)                              Moeda de movimentação financeira.            OPERACIONAL                        —
PCITENSMYFROTA              RECNUM    NUMBER(8,0)                 Identificação do lançamento no contas a pagar.            OPERACIONAL                        —
PCITENSMYFROTA        CONTASAPAGAR    VARCHAR2(1) Define se o lançamento é de contas a pagar ou de contas pagas.            OPERACIONAL                        —
PCITENSMYFROTA             NUMNOTA   NUMBER(10,0)                                         Número da Nota Fiscal.            OPERACIONAL                        —
PCITENSMYFROTA         IDSOFITVIEW   VARCHAR2(10)                Indica o código do item da despesa na SofitView            OPERACIONAL                        —
PCITENSMYFROTA DTULTALTERSOFITVIEW           DATE                            Data da ultima alteração de despesa            OPERACIONAL                        —
PCITENSMYFROTA DTEXCLUSAOSOFITVIEW           DATE                                    Data de exclusão da despesa            OPERACIONAL                        —
PCITENSMYFROTA          QTPARCELAS    VARCHAR2(6)                                         QUANTIDADE DE PARCELAS            OPERACIONAL                        —
PCITENSMYFROTA        RETEMIMPOSTO    VARCHAR2(1)                       Retenção de imposto referente a serviços            OPERACIONAL                        —
PCITENSMYFROTA     GERALIVROFISCAL    VARCHAR2(1)                                             Gerar livro fiscal            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*