# 📊 Tabela: PCRESTRICAOAVANCADACONDICAO

### Estrutura de Colunas e Restrições

                     Tabela         Coluna  Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRESTRICAOAVANCADACONDICAO         CODIGO  NUMBER(10,0) Código da Restrição Avançada            OPERACIONAL                        —
PCRESTRICAOAVANCADACONDICAO      CODCONFIG   NUMBER(4,0)       Código da Configuração            OPERACIONAL                        —
PCRESTRICAOAVANCADACONDICAO       OPERADOR  VARCHAR2(15)          Operador Relacional            OPERACIONAL                        —
PCRESTRICAOAVANCADACONDICAO  VALOR_VARCHAR VARCHAR2(100)                Valor Varchar            OPERACIONAL                        —
PCRESTRICAOAVANCADACONDICAO INICIAL_NUMBER  NUMBER(10,2)               Inicial Number            OPERACIONAL                        —
PCRESTRICAOAVANCADACONDICAO   FINAL_NUMBER  NUMBER(10,2)                 Final Number            OPERACIONAL                        —
PCRESTRICAOAVANCADACONDICAO   INICIAL_DATE          DATE                 Inicial Date            OPERACIONAL                        —
PCRESTRICAOAVANCADACONDICAO     FINAL_DATE          DATE                   Final Date            OPERACIONAL                        —
PCRESTRICAOAVANCADACONDICAO  DATA_CORRENTE   VARCHAR2(1)                Data Corrente            OPERACIONAL                        —
PCRESTRICAOAVANCADACONDICAO    NUMCRITERIO   NUMBER(2,0)           Número do Critério            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*