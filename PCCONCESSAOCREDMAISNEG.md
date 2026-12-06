# 📊 Tabela: PCCONCESSAOCREDMAISNEG

### Estrutura de Colunas e Restrições

                Tabela              Coluna  Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONCESSAOCREDMAISNEG      PROTOCOLNUMBER  VARCHAR2(50)                                 Número do Protocolo            OPERACIONAL                        —
PCCONCESSAOCREDMAISNEG     DATASOLICITACAO  TIMESTAMP(6)                                 Data da Solicitação            OPERACIONAL                        —
PCCONCESSAOCREDMAISNEG  LIMITECREDDESEJADO  NUMBER(12,2)                          Limite de Crédito Desejado            OPERACIONAL                        —
PCCONCESSAOCREDMAISNEG              CODCLI   NUMBER(9,0)                                   Código de Cliente            OPERACIONAL                        —
PCCONCESSAOCREDMAISNEG  LIMITECREDAPROVADO  NUMBER(12,2)                          Limite de Crédito Aprovado            OPERACIONAL                        —
PCCONCESSAOCREDMAISNEG   DATAHORAAVALIACAO  TIMESTAMP(6)                            Data e Hora da Avaliação            OPERACIONAL                        —
PCCONCESSAOCREDMAISNEG              STATUS   VARCHAR2(2)                      Status da concessão de crédito            OPERACIONAL                        —
PCCONCESSAOCREDMAISNEG                  ID  NUMBER(10,0)               Identificação da Concessão de Crédito    CHAVE PRIMÁRIA (PK)                        —
PCCONCESSAOCREDMAISNEG               ERPID  VARCHAR2(50)                            Identificação do Cliente            OPERACIONAL                        —
PCCONCESSAOCREDMAISNEG                 OBS VARCHAR2(100)                                          Observação            OPERACIONAL                        —
PCCONCESSAOCREDMAISNEG DATAHORACONFIRMACAO  TIMESTAMP(6)                          Data e Hora da Confirmação            OPERACIONAL                        —
PCCONCESSAOCREDMAISNEG          REQUISICAO          CLOB                                Requisição de Limite            OPERACIONAL                        —
PCCONCESSAOCREDMAISNEG             RETORNO          CLOB                              Retorno da Solicitação            OPERACIONAL                        —
PCCONCESSAOCREDMAISNEG   RETORNO_CONCESSAO          CLOB                                Retorno da Concessão            OPERACIONAL                        —
PCCONCESSAOCREDMAISNEG       STATUSPROCESS   VARCHAR2(1) Status do processamento de solicitação de concessão            OPERACIONAL                        —
PCCONCESSAOCREDMAISNEG          DTEXECUCAO  TIMESTAMP(6)                                    Data da execução            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*