# 📊 Tabela: PCPEDIDADOSVEICULOS

### Estrutura de Colunas e Restrições

             Tabela         Coluna Tipo/Tamanho            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPEDIDADOSVEICULOS         NUMPED NUMBER(10,0)               Número do pedido            OPERACIONAL                        —
PCPEDIDADOSVEICULOS        CODPROD  NUMBER(6,0)              Código do produto            OPERACIONAL                        —
PCPEDIDADOSVEICULOS         NUMSEQ NUMBER(20,0) Número da sequencia do produto            OPERACIONAL                        —
PCPEDIDADOSVEICULOS         CHASSI VARCHAR2(17)              Chassi do Veículo            OPERACIONAL                        —
PCPEDIDADOSVEICULOS         CODCOR  NUMBER(4,0)                  Código da Cor            OPERACIONAL                        —
PCPEDIDADOSVEICULOS        DESCCOR VARCHAR2(40)               Descrição da Cor            OPERACIONAL                        —
PCPEDIDADOSVEICULOS       POTMOTOR VARCHAR2(10)                 Potência Motor            OPERACIONAL                        —
PCPEDIDADOSVEICULOS    CILINDRADAS  VARCHAR2(4)           Cilindradas do Motor            OPERACIONAL                        —
PCPEDIDADOSVEICULOS    PESOLIQUIDO NUMBER(18,4)                   Peso Liquido            OPERACIONAL                        —
PCPEDIDADOSVEICULOS      PESOBRUTO NUMBER(18,4)                     Peso Bruto            OPERACIONAL                        —
PCPEDIDADOSVEICULOS          SERIE  VARCHAR2(9)                          Série            OPERACIONAL                        —
PCPEDIDADOSVEICULOS  TPCOMBUSTIVEL  VARCHAR2(2)            Tipo de Comnustível            OPERACIONAL                        —
PCPEDIDADOSVEICULOS       NUMMOTOR VARCHAR2(21)                Número do Motor            OPERACIONAL                        —
PCPEDIDADOSVEICULOS            CMT NUMBER(18,4)    Capacidade Maxima de Tração            OPERACIONAL                        —
PCPEDIDADOSVEICULOS  DISTANCIAEIXO NUMBER(18,4)          Distância entre eixos            OPERACIONAL                        —
PCPEDIDADOSVEICULOS         ANOMOD  NUMBER(4,0)                     Ano Modelo            OPERACIONAL                        —
PCPEDIDADOSVEICULOS         ANOFAB  NUMBER(4,0)                 Ano Fabricação            OPERACIONAL                        —
PCPEDIDADOSVEICULOS      TPPINTURA  NUMBER(1,0)                Tipo de Pintura            OPERACIONAL                        —
PCPEDIDADOSVEICULOS      TPVEICULO  VARCHAR2(2)                Tipo de veículo            OPERACIONAL                        —
PCPEDIDADOSVEICULOS ESPECIEVEICULO  VARCHAR2(1)                Espécie veículo            OPERACIONAL                        —
PCPEDIDADOSVEICULOS            VIN  VARCHAR2(1)          VIN(chassi) remarcado            OPERACIONAL                        —
PCPEDIDADOSVEICULOS    CONDVEICULO  VARCHAR2(1)               Condição Veículo            OPERACIONAL                        —
PCPEDIDADOSVEICULOS      CODMODELO VARCHAR2(10)            Código Marca Modelo            OPERACIONAL                        —
PCPEDIDADOSVEICULOS CODCORDENATRAM  NUMBER(2,0)            Código cor Denatram            OPERACIONAL                        —
PCPEDIDADOSVEICULOS        LOTACAO  NUMBER(3,0)                        Lotação            OPERACIONAL                        —
PCPEDIDADOSVEICULOS    TPRESTRICAO  NUMBER(1,0)              Tipo de restrição            OPERACIONAL                        —
PCPEDIDADOSVEICULOS     TPOPERACAO  NUMBER(1,0)               Tipo da Operação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*