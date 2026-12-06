# 📊 Tabela: PCFILASTATUSPEDIDOECOMMERCE

### Estrutura de Colunas e Restrições

                     Tabela                Coluna  Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILASTATUSPEDIDOECOMMERCE                    ID  NUMBER(10,0)                         Identificador do registro    CHAVE PRIMÁRIA (PK)                        —
PCFILASTATUSPEDIDOECOMMERCE NUMEROPEDIDOECOMMERCE  NUMBER(10,0)                     Número do pedido do ecommerce            OPERACIONAL                        —
PCFILASTATUSPEDIDOECOMMERCE       NUMEROPEDIDOERP  NUMBER(10,0)                           Número do pedido do ERP            OPERACIONAL                        —
PCFILASTATUSPEDIDOECOMMERCE             CODFILIAL   VARCHAR2(2)                                  Código da filial            OPERACIONAL                        —
PCFILASTATUSPEDIDOECOMMERCE                  DATA          DATE                                  Data de inclusão            OPERACIONAL                        —
PCFILASTATUSPEDIDOECOMMERCE                  ACAO VARCHAR2(100)                                              Ação            OPERACIONAL                        —
PCFILASTATUSPEDIDOECOMMERCE          STATUSPEDIDO VARCHAR2(100)                                  Status do pedido            OPERACIONAL                        —
PCFILASTATUSPEDIDOECOMMERCE   STATUSPROCESSAMENTO VARCHAR2(100)                           Status do processamento            OPERACIONAL                        —
PCFILASTATUSPEDIDOECOMMERCE             TENTATIVA  NUMBER(10,0)                                         Tentativa            OPERACIONAL                        —
PCFILASTATUSPEDIDOECOMMERCE     DATAPROCESSAMENTO          DATE                             Data do processamento            OPERACIONAL                        —
PCFILASTATUSPEDIDOECOMMERCE     TIPOSINCRONIZACAO VARCHAR2(100)                             Tipo de sincronização            OPERACIONAL                        —
PCFILASTATUSPEDIDOECOMMERCE          IDREMESSAWEB  NUMBER(22,0) id da remessa web quando pedido for multi remessa            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*