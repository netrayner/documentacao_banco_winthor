# 📊 Tabela: PCFECHAMENTOMAP

### Estrutura de Colunas e Restrições

         Tabela                     Coluna   Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFECHAMENTOMAP              NUMTRANSVENDA   NUMBER(10,0)                       Transação de Venda            OPERACIONAL                        —
PCFECHAMENTOMAP                     CODCLI    NUMBER(6,0)                        Código do Cliente            OPERACIONAL                        —
PCFECHAMENTOMAP                      PREST    VARCHAR2(2)                        Pretação de Venda            OPERACIONAL                        —
PCFECHAMENTOMAP                     DUPLIC   NUMBER(10,0)                           Duplicata / NF            OPERACIONAL                        —
PCFECHAMENTOMAP                     NUMCAR    NUMBER(8,0)                   Número do Carregamento            OPERACIONAL                        —
PCFECHAMENTOMAP                NUMCHECKOUT    NUMBER(8,0)                       Número do Checkout            OPERACIONAL                        —
PCFECHAMENTOMAP            CODFUNCCHECKOUT    NUMBER(8,0)          Código do Funcionário Checktout            OPERACIONAL                        —
PCFECHAMENTOMAP                      VALOR   NUMBER(10,2)                           Valor Pretação            OPERACIONAL                        —
PCFECHAMENTOMAP                     DTVENC           DATE                       Data de Vencimento            OPERACIONAL                        —
PCFECHAMENTOMAP                     CODCOB    VARCHAR2(4)                       Código de Cobrança            OPERACIONAL                        —
PCFECHAMENTOMAP                      VPAGO   NUMBER(10,2)                               Valor Pago            OPERACIONAL                        —
PCFECHAMENTOMAP                     TXPERM   NUMBER(10,2)                              Valor Juros            OPERACIONAL                        —
PCFECHAMENTOMAP                      DTPAG           DATE                        Data de Pagamento            OPERACIONAL                        —
PCFECHAMENTOMAP                  DTEMISSAO           DATE                          Data de Emissão            OPERACIONAL                        —
PCFECHAMENTOMAP                    PERDESC    NUMBER(6,2)                   Percentual de Desconto            OPERACIONAL                        —
PCFECHAMENTOMAP                  CODFILIAL    VARCHAR2(2)                         Código da Filial            OPERACIONAL                        —
PCFECHAMENTOMAP                 DTVENCORIG           DATE                    Data de Venc Original            OPERACIONAL                        —
PCFECHAMENTOMAP                 CODCOBORIG    VARCHAR2(4)                   Cod. Cobrança Original            OPERACIONAL                        —
PCFECHAMENTOMAP                     NSUTEF   VARCHAR2(15)                                  NSU TEF            OPERACIONAL                        —
PCFECHAMENTOMAP                   PRESTTEF    NUMBER(2,0)                                Prest TEF            OPERACIONAL                        —
PCFECHAMENTOMAP              QTPARCELASPOS    NUMBER(3,0)                  Quantidade Parcelas POS            OPERACIONAL                        —
PCFECHAMENTOMAP              OBSERVACAOMAP VARCHAR2(4000)                    Observação Mapeamento            OPERACIONAL                        —
PCFECHAMENTOMAP                       DATA           DATE                          Data Mapeamento            OPERACIONAL                        —
PCFECHAMENTOMAP        GERAPARCELAMENTOTEF    VARCHAR2(1)                   Gerar Parcelamento TEF            OPERACIONAL                        —
PCFECHAMENTOMAP        INFORMADADOSBXCCRED    VARCHAR2(1)                  Informa dados de Cartão            OPERACIONAL                        —
PCFECHAMENTOMAP        DESDCARTAOFECHCARGA    VARCHAR2(1)            Desdobra Cartão no Fechamento            OPERACIONAL                        —
PCFECHAMENTOMAP USOUPARCELAMENTOAUTOMATICO    VARCHAR2(1)            Usou Desdobramento Automático            OPERACIONAL                        —
PCFECHAMENTOMAP     USOUPARCELAMENTOMANUAL    VARCHAR2(1)                Usou Desdobramento Manual            OPERACIONAL                        —
PCFECHAMENTOMAP          TITCOMNUMCARCAIXA    VARCHAR2(1)              Exibe Carregamento no Caixa            OPERACIONAL                        —
PCFECHAMENTOMAP         PERMITEVENDAECF402    VARCHAR2(1)              Exibe Caixa no Carregamento            OPERACIONAL                        —
PCFECHAMENTOMAP                     NUMSEQ   NUMBER(18,0)                        Número Sequencial            OPERACIONAL                        —
PCFECHAMENTOMAP             TIPOFECHAMENTO  VARCHAR2(100) Carregamento / Caixa / Carregamento Zero            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*