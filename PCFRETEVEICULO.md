# 📊 Tabela: PCFRETEVEICULO

### Estrutura de Colunas e Restrições

        Tabela        Coluna   Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFRETEVEICULO    CODVEICULO    NUMBER(4,0)                        Código do veículo.            OPERACIONAL                        —
PCFRETEVEICULO        NUMCAR    NUMBER(8,0)                   Código do carregamento.            OPERACIONAL                        —
PCFRETEVEICULO         QTPED    NUMBER(4,0)                  Qtde. Pedidos entregues.            OPERACIONAL                        —
PCFRETEVEICULO       VLTOTAL   NUMBER(14,2)        Vl. total dos pedidos entregues. .            OPERACIONAL                        —
PCFRETEVEICULO         EXTRA   NUMBER(14,2)       Vl. extras para o cálculo de frete.            OPERACIONAL                        —
PCFRETEVEICULO       PEDAGIO   NUMBER(14,2)                         Valor de pedágio.            OPERACIONAL                        —
PCFRETEVEICULO  VLTOTALFRETE   NUMBER(14,2)                     Valor final do frete.            OPERACIONAL                        —
PCFRETEVEICULO       DTFRETE           DATE                 Data de geração do frete.            OPERACIONAL                        —
PCFRETEVEICULO    DTALTFRETE           DATE               Data de alteração do frete.            OPERACIONAL                        —
PCFRETEVEICULO        ROTINA   VARCHAR2(40)                 Rotina geradora do frete.            OPERACIONAL                        —
PCFRETEVEICULO       USUARIO   VARCHAR2(30)                 Usuário gerador do frete.            OPERACIONAL                        —
PCFRETEVEICULO      DESCARGA   NUMBER(14,2)                        Valor de descarga.            OPERACIONAL                        —
PCFRETEVEICULO        VLFIXO   NUMBER(14,2)           Valor fixo de entrega da carga.            OPERACIONAL                        —
PCFRETEVEICULO         VLPED   NUMBER(14,2)              Valor de entrega por pedido.            OPERACIONAL                        —
PCFRETEVEICULO        RECNUM    NUMBER(8,0)                     Número de lançamento.            OPERACIONAL                        —
PCFRETEVEICULO     CODFILIAL    VARCHAR2(2)               Número da filial do pedido.            OPERACIONAL                        —
PCFRETEVEICULO        VLGRIS   NUMBER(14,2)                    Valor Gris do Veículo.            OPERACIONAL                        —
PCFRETEVEICULO      VLSEGURO   NUMBER(14,2)               Valor do seguro do veiculo.            OPERACIONAL                        —
PCFRETEVEICULO PESOVSVALORKG   NUMBER(14,2) Peso em relação ao valor kg transportado.            OPERACIONAL                        —
PCFRETEVEICULO      OBSFRETE VARCHAR2(4000)               Observação de frete veículo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*