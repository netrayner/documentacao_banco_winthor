# 📊 Tabela: PCAJUSTEPERSONALIZADOFILTROS

### Estrutura de Colunas e Restrições

                      Tabela            Coluna   Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAJUSTEPERSONALIZADOFILTROS CODCADASTROAJUSTE    NUMBER(9,0)               Código do registro principal            OPERACIONAL                        —
PCAJUSTEPERSONALIZADOFILTROS          REGISTRO   VARCHAR2(15)               Identifica o tpo do registro            OPERACIONAL                        —
PCAJUSTEPERSONALIZADOFILTROS             CAMPO   VARCHAR2(20) Identifica o campo  que está sendo gravado            OPERACIONAL                        —
PCAJUSTEPERSONALIZADOFILTROS       VALOR_TEXTO VARCHAR2(1000)            Define o valor no formato texto            OPERACIONAL                        —
PCAJUSTEPERSONALIZADOFILTROS        VALOR_DATA           DATE             Define o valor no formato Data            OPERACIONAL                        —
PCAJUSTEPERSONALIZADOFILTROS         VALOR_NUM   NUMBER(20,6)           Define o valor no formato Numero            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*