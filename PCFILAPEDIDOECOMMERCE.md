# 📊 Tabela: PCFILAPEDIDOECOMMERCE

### Estrutura de Colunas e Restrições

               Tabela       Coluna Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILAPEDIDOECOMMERCE           ID NUMBER(10,0)  Identificador de registro    CHAVE PRIMÁRIA (PK)                        —
PCFILAPEDIDOECOMMERCE   TIPOPEDIDO VARCHAR2(50)             Tipo de pedido            OPERACIONAL                        —
PCFILAPEDIDOECOMMERCE STATUSPEDIDO VARCHAR2(50)           Status do pedido            OPERACIONAL                        —
PCFILAPEDIDOECOMMERCE    CODFILIAL VARCHAR2(50)   Código da filial winthor            OPERACIONAL                        —
PCFILAPEDIDOECOMMERCE         ACAO VARCHAR2(50)             Ação do pedido            OPERACIONAL                        —
PCFILAPEDIDOECOMMERCE NUMEROPEDIDO NUMBER(10,0) Número do pedido ecommerce            OPERACIONAL                        —
PCFILAPEDIDOECOMMERCE         DATA         DATE Data de inclusão do pedido            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*