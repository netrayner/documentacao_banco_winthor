# 📊 Tabela: PCORDEMSERVICO

### Estrutura de Colunas e Restrições

        Tabela               Coluna  Tipo/Tamanho                                                                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCORDEMSERVICO                NUMOS   NUMBER(6,0)                                                                             Indica o número ordem de serviço.    CHAVE PRIMÁRIA (PK)                        —
PCORDEMSERVICO               CODCOB   VARCHAR2(4)                                                                                  Indica o código de cobrança.            OPERACIONAL                        —
PCORDEMSERVICO             CODPLPAG   NUMBER(4,0)                                                                           Indica o código plano de pagamento.            OPERACIONAL                        —
PCORDEMSERVICO               CODCLI   NUMBER(6,0)                                                                                   Indica o código do cliente.            OPERACIONAL                        —
PCORDEMSERVICO               CODRCA   NUMBER(6,0)                                                                                          Indica o código RCA.            OPERACIONAL                        —
PCORDEMSERVICO          CODEMITENTE   NUMBER(8,0)                                                                                     Indica o código emitente.            OPERACIONAL                        —
PCORDEMSERVICO           DTCADASTRO          DATE                                                                                    Indica a data de cadastro.            OPERACIONAL                        —
PCORDEMSERVICO             SITUACAO   NUMBER(1,0)                                                                                         Indica a situação OS.            OPERACIONAL                        —
PCORDEMSERVICO           DTPREVTERM          DATE                                                                             Indica a data previsão término. .            OPERACIONAL                        —
PCORDEMSERVICO               TIPOOS   NUMBER(6,0)                                                                                             Indica o tipo OS.            OPERACIONAL                        —
PCORDEMSERVICO            CODFILIAL   VARCHAR2(2)                                                                                      Indica o código filial .            OPERACIONAL                        —
PCORDEMSERVICO    NUMTRANSVENDASERV  NUMBER(10,0)                                                               Indica o número da transação de venda serviços.            OPERACIONAL                        —
PCORDEMSERVICO    NUMTRANSVENDAPROD  NUMBER(10,0)                                                               Indica o número da transação de venda produtos.            OPERACIONAL                        —
PCORDEMSERVICO               NUMPED  NUMBER(10,0)                                                                           Indica o número do pedido de venda.            OPERACIONAL                        —
PCORDEMSERVICO              DTFECHA          DATE                                                                                  Indica a data de fechamento.            OPERACIONAL                        —
PCORDEMSERVICO             DTCANCEL          DATE                                                                                Indica a data de cancelamento.            OPERACIONAL                        —
PCORDEMSERVICO         MOTIVOCANCEL VARCHAR2(200)                                                                                 Indica o motivo cancelamento.            OPERACIONAL                        —
PCORDEMSERVICO                  OBS VARCHAR2(200)                                                                     Indica a observação da orderm de serviço.            OPERACIONAL                        —
PCORDEMSERVICO         CODPRODPRINC   NUMBER(6,0)                                                                         Indica o código do produto principal.            OPERACIONAL                        —
PCORDEMSERVICO             NUMSERIE  VARCHAR2(30)                                                                         Indica o código do produto principal.            OPERACIONAL                        —
PCORDEMSERVICO        NUMOSPRIMARIA   NUMBER(6,0)                                                                      Indica o número da ordem de serviço pai.            OPERACIONAL                        —
PCORDEMSERVICO NUMTRANVENDACOMODATO  NUMBER(10,0) Campo para armazenar o número de transação da remessa de comodato que é gerada ao faturar a ordem de serviço.            OPERACIONAL                        —
PCORDEMSERVICO  NUMTRANSDEVCOMODATO  NUMBER(10,0)                               Campo para armazenar o número de transação da remessa de devolução de comodato.            OPERACIONAL                        —
PCORDEMSERVICO      REMESSACOMODATO  NUMBER(10,0)               Campo para armazenar o número da remessa de comodato que o funcionário irá instalar no cliente.            OPERACIONAL                        —
PCORDEMSERVICO      GERADAAUTOMATIC   VARCHAR2(1)                                        Campo para armazenar se a ordem de serviço foi gerada automaticamente.            OPERACIONAL                        —
PCORDEMSERVICO  NUMCONTRATOCOMODATO   NUMBER(8,0)                               Campo para armazenar o número de transação da remessa de devolução de comodato.            OPERACIONAL                        —
PCORDEMSERVICO       DATAEXPORTACAO          DATE                                                            Armazena a data de exportação da ordem de serviço.            OPERACIONAL                        —
PCORDEMSERVICO                   KM  NUMBER(10,0)                                                                                                            km            OPERACIONAL                        —
PCORDEMSERVICO         CODOSVEICULO   NUMBER(6,0)                                                                                                código veiculo            OPERACIONAL                        —
PCORDEMSERVICO          NUMNOTAPREF  NUMBER(18,0)                                                                                    Número da NF da Prefeitura            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*