# 📊 Tabela: PCSERVICO

### Estrutura de Colunas e Restrições

   Tabela             Coluna  Tipo/Tamanho                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSERVICO         CODSERVICO  NUMBER(10,0)                                           Código identificador do serviço    CHAVE PRIMÁRIA (PK)                        —
PCSERVICO          IDSERVICO VARCHAR2(255)                                    Identificador de fornecedor do serviço            OPERACIONAL                        —
PCSERVICO               NOME VARCHAR2(255)                                                           Nome do serviço            OPERACIONAL                        —
PCSERVICO          DESCRICAO VARCHAR2(255)                                                      Descrição do serviço            OPERACIONAL                        —
PCSERVICO MODELOPRECIFICACAO VARCHAR2(255)                                         Modelo de precificação do serviço            OPERACIONAL                        —
PCSERVICO              PRECO VARCHAR2(255)                                  Preço ofertado para aquisição do serviço            OPERACIONAL                        —
PCSERVICO       DATAVALIDADE          DATE                                        Data de validade do preço ofertado            OPERACIONAL                        —
PCSERVICO          ADQUIRIDO       CHAR(1)          Se o serviço foi adquirido, será igual a "S". Caso contrário "N"            OPERACIONAL                        —
PCSERVICO          UTILIZADO       CHAR(1)          Se o serviço foi utilizado, será igual a "S". Caso contrário "N"            OPERACIONAL                        —
PCSERVICO      OFERTAEXPIROU       CHAR(1) Se o preço ofertado está expirado, , será igual a "S". Caso contrário "N"            OPERACIONAL                        —
PCSERVICO        TIPOSERVICO VARCHAR2(255)                                                 Tipo de serviço adquirido            OPERACIONAL                        —
PCSERVICO      DATAAQUISICAO          DATE                                              Data da aquisição do serviço            OPERACIONAL                        —
PCSERVICO         QUANTIDADE  NUMBER(10,0)                                        Quantidade de registros adquiridos            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*