# 📊 Tabela: PCLOGEVENTO

### Estrutura de Colunas e Restrições

     Tabela         Coluna  Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGEVENTO             ID  NUMBER(10,0)             idenficador incremental    CHAVE PRIMÁRIA (PK)                        —
PCLOGEVENTO    CODEXECUCAO  VARCHAR2(80)            código único de execução            OPERACIONAL                        —
PCLOGEVENTO      CODMODULO  VARCHAR2(64) identificador do módulo de execução            OPERACIONAL                        —
PCLOGEVENTO      CODFILIAL   VARCHAR2(3)         codigo da filial processada            OPERACIONAL                        —
PCLOGEVENTO       CODOPCAO  VARCHAR2(32)          código da opção processada            OPERACIONAL                        —
PCLOGEVENTO         STATUS  VARCHAR2(32)                  Status de execução            OPERACIONAL                        —
PCLOGEVENTO           TIPO  VARCHAR2(32)                    tipo da execução            OPERACIONAL                        —
PCLOGEVENTO      TENTATIVA   NUMBER(2,0)     número da tentativa de execução            OPERACIONAL                        —
PCLOGEVENTO        DATALOG  TIMESTAMP(6)                      data do evento            OPERACIONAL                        —
PCLOGEVENTO         MOTIVO VARCHAR2(256)          motivo de erro da execução            OPERACIONAL                        —
PCLOGEVENTO DADOSORIGINAIS          CLOB            dados iniciais do evento            OPERACIONAL                        —
PCLOGEVENTO  DADOSTRATADOS          CLOB         dados processados do evento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*