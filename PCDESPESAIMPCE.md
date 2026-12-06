# 📊 Tabela: PCDESPESAIMPCE

### Estrutura de Colunas e Restrições

        Tabela             Coluna Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDESPESAIMPCE IDCONTROLEEMBARQUE VARCHAR2(20)         Identificação do controle de embarque.    CHAVE PRIMÁRIA (PK)                        —
PCDESPESAIMPCE         CODDESPESA NUMBER(10,0)                Código da despesa de importação    CHAVE PRIMÁRIA (PK)                        —
PCDESPESAIMPCE             DTVENC         DATE               Data de vencimento do lançamento    CHAVE PRIMÁRIA (PK)                        —
PCDESPESAIMPCE              VALOR NUMBER(22,6)                               Valor da despesa            OPERACIONAL                        —
PCDESPESAIMPCE        VLREALIZADO NUMBER(22,6)                                Valor realizado            OPERACIONAL                        —
PCDESPESAIMPCE               VALE  VARCHAR2(2)                                           Vale            OPERACIONAL                        —
PCDESPESAIMPCE             RECNUM  NUMBER(8,0)          Número do lançamento na tabela PCLANC            OPERACIONAL                        —
PCDESPESAIMPCE          CODFORNEC  NUMBER(6,0)                          Código do fornecedor.            OPERACIONAL                        —
PCDESPESAIMPCE            NUMNOTA NUMBER(10,0)                     Número do documento fiscal            OPERACIONAL                        —
PCDESPESAIMPCE           CODBANCO  NUMBER(4,0)            Código do banco conta vale pendente            OPERACIONAL                        —
PCDESPESAIMPCE       NUMDOCUMENTO VARCHAR2(20)      Número de documento de despesa importação            OPERACIONAL                        —
PCDESPESAIMPCE          VLDESPESA NUMBER(18,6)                Valor da despesa em moeda da DI            OPERACIONAL                        —
PCDESPESAIMPCE          VLCOTACAO NUMBER(14,6)              Cotação da moeda da despesa na DI            OPERACIONAL                        —
PCDESPESAIMPCE        VALORFISCAL NUMBER(18,6)        Valor fiscal da despesa calculado na DI            OPERACIONAL                        —
PCDESPESAIMPCE     VLCOTACAOCUSTO NUMBER(14,6)                           Cotação custo fiscal            OPERACIONAL                        —
PCDESPESAIMPCE   MOEDAESTRANGEIRA  VARCHAR2(1)    Informa se a despesa é em moeda estrangeira            OPERACIONAL                        —
PCDESPESAIMPCE            CODHIST NUMBER(10,0)                 Código do historico da despesa            OPERACIONAL                        —
PCDESPESAIMPCE             NUMPED NUMBER(10,0)                     Número do pedido de compra            OPERACIONAL                        —
PCDESPESAIMPCE         CODMOEDADI  NUMBER(6,0)                    Código da moeda estrangeira            OPERACIONAL                        —
PCDESPESAIMPCE        DTCOTACAODI         DATE               Data da cotação moeda estrageira            OPERACIONAL                        —
PCDESPESAIMPCE      CODMOEDACUSTO  NUMBER(6,0)                    Código da moeda estrangeira            OPERACIONAL                        —
PCDESPESAIMPCE     DTCOTACAOCUSTO         DATE               Data da cotação moeda estrageira            OPERACIONAL                        —
PCDESPESAIMPCE       FORACONTROLE  VARCHAR2(1)           Feito dentro do controle de embarque            OPERACIONAL                        —
PCDESPESAIMPCE             GERACP  VARCHAR2(1) Informa se a despesa deve gerar contas a pagar            OPERACIONAL                        —
PCDESPESAIMPCE        CODCOBSEFAZ  VARCHAR2(4)                    Código de cobrança da Sefaz            OPERACIONAL                        —
PCDESPESAIMPCE          VALOR_BKP NUMBER(12,6)                                            Sem descrição            OPERACIONAL                        —
PCDESPESAIMPCE    VLREALIZADO_BKP NUMBER(12,6)                                            Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*