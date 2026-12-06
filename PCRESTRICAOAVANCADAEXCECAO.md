# 📊 Tabela: PCRESTRICAOAVANCADAEXCECAO

### Estrutura de Colunas e Restrições

                    Tabela         Coluna  Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRESTRICAOAVANCADAEXCECAO         CODIGO  NUMBER(10,0)                 Código da restrição avançada            OPERACIONAL                        —
PCRESTRICAOAVANCADAEXCECAO      CODCONFIG   NUMBER(4,0) Código da configuração da restrição avançada            OPERACIONAL                        —
PCRESTRICAOAVANCADAEXCECAO       NUMREGRA   NUMBER(2,0)                              Número da regra            OPERACIONAL                        —
PCRESTRICAOAVANCADAEXCECAO       OPERADOR  VARCHAR2(15)                          Operador da exceção            OPERACIONAL                        —
PCRESTRICAOAVANCADAEXCECAO  VALOR_VARCHAR VARCHAR2(100)             Valor em alfanumérico da exceção            OPERACIONAL                        —
PCRESTRICAOAVANCADAEXCECAO INICIAL_NUMBER  NUMBER(10,2)         Valor inicial em numérico da exceção            OPERACIONAL                        —
PCRESTRICAOAVANCADAEXCECAO   FINAL_NUMBER  NUMBER(10,2)           Valor final em numérico da exceção            OPERACIONAL                        —
PCRESTRICAOAVANCADAEXCECAO   INICIAL_DATE          DATE           Valor inicial em data da restrição            OPERACIONAL                        —
PCRESTRICAOAVANCADAEXCECAO     FINAL_DATE          DATE               Valor final em data da exceção            OPERACIONAL                        —
PCRESTRICAOAVANCADAEXCECAO  DATA_CORRENTE   VARCHAR2(1)                          Usa a data corrente            OPERACIONAL                        —
PCRESTRICAOAVANCADAEXCECAO    NUMCRITERIO   NUMBER(2,0)                           Número do Critério            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*