# 📊 Tabela: PCRATEIOCONTAS

### Estrutura de Colunas e Restrições

        Tabela            Coluna Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRATEIOCONTAS            RECNUM  NUMBER(8,0)                     RECNUM do título na PCLANC            OPERACIONAL                        —
PCRATEIOCONTAS          CODCONTA NUMBER(10,0)                      Código da conta gerencial            OPERACIONAL                        —
PCRATEIOCONTAS             VALOR NUMBER(12,2) Valor rateado de acordo com o percentual usado            OPERACIONAL                        —
PCRATEIOCONTAS        PERCRATEIO NUMBER(10,6)                     Percentual usado no rateio            OPERACIONAL                        —
PCRATEIOCONTAS            DTLANC         DATE                   Data de lançamento do rateio            OPERACIONAL                        —
PCRATEIOCONTAS     CONTRAPARTIDA  VARCHAR2(1)               Indica se houve a contra-partida            OPERACIONAL                        —
PCRATEIOCONTAS       RECNUMPRINC NUMBER(10,0)           RECNUM do título principal na PCLANC            OPERACIONAL                        —
PCRATEIOCONTAS         CODFILIAL  VARCHAR2(2)  Código da filial pra qual foi gerado o rateio            OPERACIONAL                        —
PCRATEIOCONTAS    CODRATEIOCONTA NUMBER(10,0)              Código do rateio de contas padrão            OPERACIONAL                        —
PCRATEIOCONTAS       NUMTRANSENT NUMBER(10,0)                 Numero de transação de entrada            OPERACIONAL                        —
PCRATEIOCONTAS         RECNUMREF NUMBER(10,0)               Recnum ao que o imposto pertence            OPERACIONAL                        —
PCRATEIOCONTAS     LANCIMPRETIDO  VARCHAR2(1)    Indica se é um lançamento de imposto retido            OPERACIONAL                        —
PCRATEIOCONTAS          TIPOTRIB VARCHAR2(20)                                Tipo do tributo            OPERACIONAL                        —
PCRATEIOCONTAS NUMTRANSPISCOFINS NUMBER(10,0)              Numero de transação do PISCONFINS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*