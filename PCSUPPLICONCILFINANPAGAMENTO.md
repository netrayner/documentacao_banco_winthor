# 📊 Tabela: PCSUPPLICONCILFINANPAGAMENTO

### Estrutura de Colunas e Restrições

                      Tabela          Coluna  Tipo/Tamanho                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSUPPLICONCILFINANPAGAMENTO         AGENCIA   VARCHAR2(9)           Número da agência para onde foi enviado o pagamento            OPERACIONAL                        —
PCSUPPLICONCILFINANPAGAMENTO           BANCO   VARCHAR2(3)             Número do banco para onde foi enviado o pagamento            OPERACIONAL                        —
PCSUPPLICONCILFINANPAGAMENTO         BORDERO  VARCHAR2(50)                                             Número do bôrdero            OPERACIONAL                        —
PCSUPPLICONCILFINANPAGAMENTO   CODIGOEMPRESA   VARCHAR2(2)                                  Código da empresa do cliente            OPERACIONAL                        —
PCSUPPLICONCILFINANPAGAMENTO      CODIGOLOJA   VARCHAR2(4)                                     Código da loja do cliente            OPERACIONAL                        —
PCSUPPLICONCILFINANPAGAMENTO           CONTA  VARCHAR2(20)             Número da conta para onde foi enviado o pagamento            OPERACIONAL                        —
PCSUPPLICONCILFINANPAGAMENTO   DATAPAGAMENTO          DATE                                    Data de envio do pagamento            OPERACIONAL                        —
PCSUPPLICONCILFINANPAGAMENTO          EVENTO   VARCHAR2(7)                                                Tipo de evento            OPERACIONAL                        —
PCSUPPLICONCILFINANPAGAMENTO       HISTORICO VARCHAR2(100)                   Histórico informado referente ao lançamento            OPERACIONAL                        —
PCSUPPLICONCILFINANPAGAMENTO              ID   NUMBER(8,0)                                               Chave da tabela    CHAVE PRIMÁRIA (PK)                        —
PCSUPPLICONCILFINANPAGAMENTO     NOMECREDITO  VARCHAR2(60)                                       Razão social do cliente            OPERACIONAL                        —
PCSUPPLICONCILFINANPAGAMENTO           SINAL   NUMBER(2,0) Sinal que indica se o lançamento é a Débito (-) ou Crédito(+)            OPERACIONAL                        —
PCSUPPLICONCILFINANPAGAMENTO VALORLANCAMENTO  NUMBER(16,4)                                            Valor do pagamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*