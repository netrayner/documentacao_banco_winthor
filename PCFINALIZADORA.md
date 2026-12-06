# 📊 Tabela: PCFINALIZADORA

### Estrutura de Colunas e Restrições

        Tabela              Coluna  Tipo/Tamanho                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFINALIZADORA     CODFINALIZADORA   NUMBER(4,0)                                     Codigo da Finalizadora.    CHAVE PRIMÁRIA (PK)                        —
PCFINALIZADORA           DESCRICAO VARCHAR2(100)                                  Descrição da Finalizadora.            OPERACIONAL                        —
PCFINALIZADORA            CODPLPAG   NUMBER(4,0)                               Codigo do Plano de Pagamento.            OPERACIONAL                        —
PCFINALIZADORA              CODCOB   VARCHAR2(4)                                         Codigo da Cobrança.            OPERACIONAL                        —
PCFINALIZADORA            VLMINIMO  NUMBER(15,2)                                              Valor Minimo .            OPERACIONAL                        —
PCFINALIZADORA            VLMAXIMO  NUMBER(15,2)                                               Valor Maximo.            OPERACIONAL                        —
PCFINALIZADORA    IMPRIMEVINCULADO   VARCHAR2(1)                                          Imprime Vinculado.            OPERACIONAL                        —
PCFINALIZADORA             NUMVIAS   NUMBER(3,0)                           Numero de Vias a serem impressas.            OPERACIONAL                        —
PCFINALIZADORA             ESPECIE   VARCHAR2(6)                                                   Especie .            OPERACIONAL                        —
PCFINALIZADORA      VERIFICALIMITE   VARCHAR2(1)                                           Verificar Limite.            OPERACIONAL                        —
PCFINALIZADORA      AUTORIZALIMITE   VARCHAR2(1)                                           Autorizar Limite.            OPERACIONAL                        —
PCFINALIZADORA             LERCMC7   VARCHAR2(1)                        Ler CMC7(Tarja Magnetica do cheque).            OPERACIONAL                        —
PCFINALIZADORA     PERMITEDESCONTO   VARCHAR2(1)                                           Permite Desconto.            OPERACIONAL                        —
PCFINALIZADORA           CODFILIAL   VARCHAR2(2)                                            Código da Filial            OPERACIONAL                        —
PCFINALIZADORA        PERMITETROCO   VARCHAR2(1)                             Permitir efetuar troco na venda            OPERACIONAL                        —
PCFINALIZADORA PERMITEPARCELAMENTO   VARCHAR2(1)                                  Permite parcelar pagamento            OPERACIONAL                        —
PCFINALIZADORA  VALORMINIMOPARCELA  NUMBER(18,2)                                    Valor mínimo por parcela            OPERACIONAL                        —
PCFINALIZADORA     SOLICITACLIENTE   VARCHAR2(1)                         Cliente deve ser informado na venda            OPERACIONAL                        —
PCFINALIZADORA      USACOMOENTRADA   VARCHAR2(1)                                            Usa como entrada            OPERACIONAL                        —
PCFINALIZADORA CONSULTACHEQUESITEF   VARCHAR2(1)                      Indicação de uso de consulta de cheque            OPERACIONAL                        —
PCFINALIZADORA        DTINATIVACAO          DATE                                          Data da Inativação            OPERACIONAL                        —
PCFINALIZADORA   CODFUNCINATIVACAO  NUMBER(10,0)                           Funcionário que inativou cadastro            OPERACIONAL                        —
PCFINALIZADORA       QTMAXPARCELAS   NUMBER(4,0)                               Quantidade Máxima de parcelas            OPERACIONAL                        —
PCFINALIZADORA            PERTXFIN   NUMBER(8,4)       Valor para definir acréscimo/desconto da finalizadora            OPERACIONAL                        —
PCFINALIZADORA    PARCELAMENTOLOJA   VARCHAR2(1)       Identifica se o parcelamento será realizado pela loja            OPERACIONAL                        —
PCFINALIZADORA           TIPOJUROS   VARCHAR2(1)        Identifica se o Juros sera simples(S) ou composto(C)            OPERACIONAL                        —
PCFINALIZADORA  PARCELAINICIOJUROS   NUMBER(2,0)                 A partir de qual parcela será cobrado Juros            OPERACIONAL                        —
PCFINALIZADORA CODFILIALINTEGRACAO   NUMBER(3,0)                              Código da Filial de Integração            OPERACIONAL                        —
PCFINALIZADORA    CODCOBINTEGRACAO   VARCHAR2(4)           Código de cobrança para integração Consinco (TEF)            OPERACIONAL                        —
PCFINALIZADORA  CODPLPAGINTEGRACAO   NUMBER(4,0) Código de plano de pagamento para integração Consinco (TEF)            OPERACIONAL                        —
PCFINALIZADORA          DTULTALTER          DATE                           Data da ultima alteracao do campo            OPERACIONAL                        —
PCFINALIZADORA           DTALTERC5  TIMESTAMP(6)                                              Data alteracao            OPERACIONAL                        —
PCFINALIZADORA        NUMBINCARTAO   VARCHAR2(9)                                     Numero do BIN de Cartão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*