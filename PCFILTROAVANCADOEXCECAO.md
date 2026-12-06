# 📊 Tabela: PCFILTROAVANCADOEXCECAO

### Estrutura de Colunas e Restrições

                 Tabela         Coluna  Tipo/Tamanho       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILTROAVANCADOEXCECAO         CODIGO  NUMBER(10,0) Código do filtro avançado            OPERACIONAL                        —
PCFILTROAVANCADOEXCECAO      CODCONFIG   NUMBER(4,0)    Código da configuração            OPERACIONAL                        —
PCFILTROAVANCADOEXCECAO       NUMREGRA   NUMBER(2,0)           Número da regra            OPERACIONAL                        —
PCFILTROAVANCADOEXCECAO       OPERADOR  VARCHAR2(15)       Operador da exceção            OPERACIONAL                        —
PCFILTROAVANCADOEXCECAO  VALOR_VARCHAR VARCHAR2(100)             Valor varchar            OPERACIONAL                        —
PCFILTROAVANCADOEXCECAO INICIAL_NUMBER  NUMBER(10,2)            Inicial number            OPERACIONAL                        —
PCFILTROAVANCADOEXCECAO   FINAL_NUMBER  NUMBER(10,2)              Final number            OPERACIONAL                        —
PCFILTROAVANCADOEXCECAO   INICIAL_DATE          DATE              Inicial date            OPERACIONAL                        —
PCFILTROAVANCADOEXCECAO     FINAL_DATE          DATE                Final date            OPERACIONAL                        —
PCFILTROAVANCADOEXCECAO  DATA_CORRENTE   VARCHAR2(1)             Data corrente            OPERACIONAL                        —
PCFILTROAVANCADOEXCECAO    NUMCRITERIO   NUMBER(2,0)        Número do Critério            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*