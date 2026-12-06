# 📊 Tabela: PCRESTRICAOAVANCADAREGRA

### Estrutura de Colunas e Restrições

                  Tabela         Coluna  Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRESTRICAOAVANCADAREGRA         CODIGO  NUMBER(10,0) Código da Restrição Avançada            OPERACIONAL                        —
PCRESTRICAOAVANCADAREGRA      CODCONFIG   NUMBER(4,0)       Código da Configuração            OPERACIONAL                        —
PCRESTRICAOAVANCADAREGRA       NUMREGRA   NUMBER(2,0)              Número da Regra            OPERACIONAL                        —
PCRESTRICAOAVANCADAREGRA       OPERADOR  VARCHAR2(15)          Operador Relacional            OPERACIONAL                        —
PCRESTRICAOAVANCADAREGRA  VALOR_VARCHAR VARCHAR2(100)                Valor Varchar            OPERACIONAL                        —
PCRESTRICAOAVANCADAREGRA INICIAL_NUMBER  NUMBER(10,2)               Inicial Number            OPERACIONAL                        —
PCRESTRICAOAVANCADAREGRA   FINAL_NUMBER  NUMBER(10,2)                 Final Number            OPERACIONAL                        —
PCRESTRICAOAVANCADAREGRA   INICIAL_DATE          DATE                 Inicial Date            OPERACIONAL                        —
PCRESTRICAOAVANCADAREGRA     FINAL_DATE          DATE                   Final Date            OPERACIONAL                        —
PCRESTRICAOAVANCADAREGRA  DATA_CORRENTE   VARCHAR2(1)                Data Corrente            OPERACIONAL                        —
PCRESTRICAOAVANCADAREGRA    NUMCRITERIO   NUMBER(2,0)           Número do Critério            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*