# 📊 Tabela: PCSERVICOCLIENTE

### Estrutura de Colunas e Restrições

          Tabela                     Coluna  Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSERVICOCLIENTE                       CNPJ  VARCHAR2(50)                                      Cnpj do cliente            OPERACIONAL                        —
PCSERVICOCLIENTE                 CODSERVICO  NUMBER(10,0) Código do serviço utilizado para consulta do cliente CHAVE ESTRANGEIRA (FK)                  PCSERVICO
PCSERVICOCLIENTE            ESTIMATIVAPORTE  VARCHAR2(50)                                  Estimativa de porte            OPERACIONAL                        —
PCSERVICOCLIENTE ESTIMATIVAQTDEFUNCIONARIOS  VARCHAR2(50)             Estimativa de quantidade de funcionários            OPERACIONAL                        —
PCSERVICOCLIENTE             SCOREATIVIDADE  VARCHAR2(50)                                   Score da atividade            OPERACIONAL                        —
PCSERVICOCLIENTE ESTIMATIVAFAIXAFATURAMENTO  VARCHAR2(50)                   Estimativa de faixa de faturamento            OPERACIONAL                        —
PCSERVICOCLIENTE               NOMEFANTASIA VARCHAR2(255)                             Nome fantasia do cliente            OPERACIONAL                        —
PCSERVICOCLIENTE                RAZAOSOCIAL VARCHAR2(255)                              Razão social do cliente            OPERACIONAL                        —
PCSERVICOCLIENTE        CAPITALINVESTIMENTO VARCHAR2(255)                              Capital de investimento            OPERACIONAL                        —
PCSERVICOCLIENTE                 CODCLIENTE  NUMBER(10,0)                             Identificador do cliente    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*