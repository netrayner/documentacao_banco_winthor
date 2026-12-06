# 📊 Tabela: PCFILTROAVANCADOCONDICAO

### Estrutura de Colunas e Restrições

                  Tabela         Coluna  Tipo/Tamanho       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILTROAVANCADOCONDICAO         CODIGO  NUMBER(10,0) Código do filtro avançado            OPERACIONAL                        —
PCFILTROAVANCADOCONDICAO      CODCONFIG   NUMBER(4,0)    Código da configuração            OPERACIONAL                        —
PCFILTROAVANCADOCONDICAO       OPERADOR  VARCHAR2(15)       Operador Relacional            OPERACIONAL                        —
PCFILTROAVANCADOCONDICAO  VALOR_VARCHAR VARCHAR2(100)             Valor Varchar            OPERACIONAL                        —
PCFILTROAVANCADOCONDICAO INICIAL_NUMBER  NUMBER(10,2)            Inicial Number            OPERACIONAL                        —
PCFILTROAVANCADOCONDICAO   FINAL_NUMBER  NUMBER(10,2)              Final Number            OPERACIONAL                        —
PCFILTROAVANCADOCONDICAO   INICIAL_DATE          DATE              Inicial Date            OPERACIONAL                        —
PCFILTROAVANCADOCONDICAO     FINAL_DATE          DATE                Final Date            OPERACIONAL                        —
PCFILTROAVANCADOCONDICAO  DATA_CORRENTE   VARCHAR2(1)             Data Corrente            OPERACIONAL                        —
PCFILTROAVANCADOCONDICAO    NUMCRITERIO   NUMBER(2,0)        Número do Critério            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*