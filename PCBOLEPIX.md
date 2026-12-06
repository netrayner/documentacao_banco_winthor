# 📊 Tabela: PCBOLEPIX

### Estrutura de Colunas e Restrições

   Tabela               Coluna  Tipo/Tamanho                                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBOLEPIX            CODFILIAL   VARCHAR2(2)                               Código da filial do titulo a receber            OPERACIONAL                        —
PCBOLEPIX               CODCLI   NUMBER(9,0)                              Código do cliente do titulo a receber            OPERACIONAL                        —
PCBOLEPIX        NUMTRANSVENDA  NUMBER(10,0) Número de transação da nota de saída vinculada ao titulo a receber            OPERACIONAL                        —
PCBOLEPIX                PREST   VARCHAR2(2)                            Número da prestação do titulo a receber            OPERACIONAL                        —
PCBOLEPIX            QRCODEPIX          CLOB                                         QrCode gerado pelo bolepix            OPERACIONAL                        —
PCBOLEPIX           COPIAECOLA          CLOB                         Copia e Cola gerado pelo bolepix em base64            OPERACIONAL                        —
PCBOLEPIX      NUMTRANSBOLEPIX  VARCHAR2(50)                   Número de transação única do bolepix junto a API            OPERACIONAL                        —
PCBOLEPIX       NUMTRANSSHIPAY  VARCHAR2(50)             Número de transação único vinculado a SHIPAY com a API            OPERACIONAL                        —
PCBOLEPIX            DTBOLEPIX  TIMESTAMP(6)                           Data de geração e atualização do bolepix            OPERACIONAL                        —
PCBOLEPIX        STATUSBOLEPIX  VARCHAR2(30)                       Status do bolepix: ENVIADO, GERADO, IMPRESSO            OPERACIONAL                        —
PCBOLEPIX           ARQUIVOB64          CLOB                                    PDF gerado do bolepix em base64            OPERACIONAL                        —
PCBOLEPIX      NOSSONUMBOLEPIX  NUMBER(14,0)                                     Nosso número gerado no bolepix    CHAVE PRIMÁRIA (PK)                        —
PCBOLEPIX             LINHADIG VARCHAR2(100)                                  Linha digitável gerado no bolepix            OPERACIONAL                        —
PCBOLEPIX             CODBARRA  VARCHAR2(44)                                  Código de barra gerado no bolepix            OPERACIONAL                        —
PCBOLEPIX           LOGGERACAO          CLOB             Log com a informação do processo de geração do bolepix            OPERACIONAL                        —
PCBOLEPIX        STATUSRETORNO  VARCHAR2(30)                                          Status do bolepix gerado             OPERACIONAL                        —
PCBOLEPIX             LOGBAIXA          CLOB                     Mensagem de log ao executar a baixa do bolepix            OPERACIONAL                        —
PCBOLEPIX     FORMARECEBIMENTO  VARCHAR2(30)                                    Forma de recebimento do bolepix            OPERACIONAL                        —
PCBOLEPIX MENSAGEMPROCESSADORA          CLOB                       Mensagem recebida da processadora do bolepix            OPERACIONAL                        —
PCBOLEPIX      MENSAGEMTECHFIN          CLOB                                      Mensagem recebida da techfin             OPERACIONAL                        —
PCBOLEPIX                VPAGO  NUMBER(14,2)                                              Valor pago do bolepix            OPERACIONAL                        —
PCBOLEPIX                DTPAG          DATE                                       Data do pagamento do bolepix            OPERACIONAL                        —
PCBOLEPIX        DATAEXPIRACAO  TIMESTAMP(6)                                       Data de expiração do bolepix            OPERACIONAL                        —
PCBOLEPIX           NSUBOLEPIX VARCHAR2(100)                                       Numero sequencial do bolepix            OPERACIONAL                        —
PCBOLEPIX       NOSSONUMEROBCO  VARCHAR2(30)                                       Descrição coluna NOSSONUMBCO            OPERACIONAL                        —
PCBOLEPIX      REFERENCENUMBER VARCHAR2(100)                                   Descricao coluna REFERENCENUMBER            OPERACIONAL                        —
PCBOLEPIX             DTCANCEL          DATE                                    Data de cancelamento do Bolepix            OPERACIONAL                        —
PCBOLEPIX      LOGCANCELAMENTO          CLOB                   Grava a o resultado do processo de cancelamento.            OPERACIONAL                        —
PCBOLEPIX            CODCOBPIX   VARCHAR2(4)                           Código de cobrança da geração do bolepix            OPERACIONAL                        —
PCBOLEPIX          CODBANCOPIX   NUMBER(4,0)                                  Código do banco gerado no bolepix            OPERACIONAL                        —
PCBOLEPIX              TXJUROS   NUMBER(6,2)  Taxa de juros obtida da cobrança no momento da geração do bolepix            OPERACIONAL                        —
PCBOLEPIX            PERCMULTA   NUMBER(7,4)  Taxa de multa obtida da cobrança no momento da geração do bolepix            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*