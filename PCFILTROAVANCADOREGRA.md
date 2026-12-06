# 📊 Tabela: PCFILTROAVANCADOREGRA

### Estrutura de Colunas e Restrições

               Tabela         Coluna  Tipo/Tamanho       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILTROAVANCADOREGRA         CODIGO  NUMBER(10,0) Código do filtro avançado            OPERACIONAL                        —
PCFILTROAVANCADOREGRA      CODCONFIG   NUMBER(4,0)    Código da Configuração            OPERACIONAL                        —
PCFILTROAVANCADOREGRA       NUMREGRA   NUMBER(2,0)           Número da Regra            OPERACIONAL                        —
PCFILTROAVANCADOREGRA       OPERADOR  VARCHAR2(15)       Operador Relacional            OPERACIONAL                        —
PCFILTROAVANCADOREGRA  VALOR_VARCHAR VARCHAR2(100)             Valor Varchar            OPERACIONAL                        —
PCFILTROAVANCADOREGRA INICIAL_NUMBER  NUMBER(10,2)            Inicial Number            OPERACIONAL                        —
PCFILTROAVANCADOREGRA   FINAL_NUMBER  NUMBER(10,2)              Final Number            OPERACIONAL                        —
PCFILTROAVANCADOREGRA   INICIAL_DATE          DATE              Inicial Date            OPERACIONAL                        —
PCFILTROAVANCADOREGRA     FINAL_DATE          DATE                Final Date            OPERACIONAL                        —
PCFILTROAVANCADOREGRA  DATA_CORRENTE   VARCHAR2(1)             Data Corrente            OPERACIONAL                        —
PCFILTROAVANCADOREGRA    NUMCRITERIO   NUMBER(2,0)        Número do Critério            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*