# 📊 Tabela: PCREGISTROREQUISICOESSERVICOS

### Estrutura de Colunas e Restrições

                       Tabela               Coluna   Tipo/Tamanho                                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCREGISTROREQUISICOESSERVICOS               CODIGO   NUMBER(10,0)                                              Código do registro e pk da tabela    CHAVE PRIMÁRIA (PK)                        —
PCREGISTROREQUISICOESSERVICOS   DATAHORAREQUISICAO           DATE                                          Data/ hora que a requisição foi feita            OPERACIONAL                        —
PCREGISTROREQUISICOESSERVICOS PROCESSOREQUISITANTE  VARCHAR2(200)                                              Processo que requisitou o serviço            OPERACIONAL                        —
PCREGISTROREQUISICOESSERVICOS   SERVICOREQUISITADO  VARCHAR2(200)                                 Nome/ descrição do serviço que foi requisitado            OPERACIONAL                        —
PCREGISTROREQUISICOESSERVICOS  RESULTADOREQUISICAO VARCHAR2(1000)                                     Texto/ mensagem de resultado da requisição            OPERACIONAL                        —
PCREGISTROREQUISICOESSERVICOS            CODFILIAL    VARCHAR2(2)                                  Código da filial onde o serviço foi executado            OPERACIONAL                        —
PCREGISTROREQUISICOESSERVICOS        IDENTIFICADOR  VARCHAR2(120) Identificador do registro ou grupo de registro, para facilitar busca dos dados            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*