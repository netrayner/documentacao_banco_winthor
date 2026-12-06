# 📊 Tabela: PCPEDIDOECOMMERCE

### Estrutura de Colunas e Restrições

           Tabela                 Coluna  Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPEDIDOECOMMERCE                     ID  NUMBER(10,0)        Identificador de registro    CHAVE PRIMÁRIA (PK)                        —
PCPEDIDOECOMMERCE  NUMEROPEDIDOECOMMERCE  NUMBER(10,0)      Número de pedido ecommerce            OPERACIONAL                        —
PCPEDIDOECOMMERCE              CODFILIAL   VARCHAR2(2)                Código da filial            OPERACIONAL                        —
PCPEDIDOECOMMERCE           ORIGEMPEDIDO VARCHAR2(500)                 Origem do pedido            OPERACIONAL                        —
PCPEDIDOECOMMERCE             PEDIDOJSON          CLOB                   Pedido em JSON            OPERACIONAL                        —
PCPEDIDOECOMMERCE      ULTIMAATUALIZACAO          DATE    Data da última atualização            OPERACIONAL                        —
PCPEDIDOECOMMERCE                 STATUS  VARCHAR2(50)                 Status do pedido            OPERACIONAL                        —
PCPEDIDOECOMMERCE       DATACANCELAMENTO          DATE             Data de cancelamento            OPERACIONAL                        —
PCPEDIDOECOMMERCE NUMEROPEDIDOMARKTPLACE VARCHAR2(150) Número de pedido do marketplace            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*