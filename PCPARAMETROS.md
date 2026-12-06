# 📊 Tabela: PCPARAMETROS

### Estrutura de Colunas e Restrições

      Tabela       Coluna   Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPARAMETROS CODRELATORIO    NUMBER(6,0)     Código do Relatório\tCódigo do Relatório            OPERACIONAL                        —
PCPARAMETROS        ORDEM    NUMBER(4,0) Ordem de apresentação\tOrdem de apresentação            OPERACIONAL                        —
PCPARAMETROS         NOME   VARCHAR2(30)               Nome da coluna\tNome da coluna            OPERACIONAL                        —
PCPARAMETROS   COMPONENTE   VARCHAR2(30)       Tipo de Componente\tTipo de Componente            OPERACIONAL                        —
PCPARAMETROS      LEGENDA   VARCHAR2(30)         Legendo da Coluna\tLegendo da Coluna            OPERACIONAL                        —
PCPARAMETROS        VALOR   VARCHAR2(30)             Valor da Coluna\tValor da Coluna            OPERACIONAL                        —
PCPARAMETROS        ITENS VARCHAR2(1000)               Itens Contidos\tItens Contidos            OPERACIONAL                        —
PCPARAMETROS     CONSULTA VARCHAR2(1000)                   SQL Consulta\tSQL Consulta            OPERACIONAL                        —
PCPARAMETROS        BUSCA VARCHAR2(1000)     Utiliza na Consulta\tUtiliza na Consulta            OPERACIONAL                        —
PCPARAMETROS      TAMANHO    NUMBER(4,0)         Tamanho da Coluna\tTamanho da Coluna            OPERACIONAL                        —
PCPARAMETROS  POSESQUERDA    NUMBER(4,0)           Posição Esquerda\tPosição Esquerda            OPERACIONAL                        —
PCPARAMETROS  OBRIGATORIO    VARCHAR2(1)       Coluna Obrigatoria\tColuna Obrigatoria            OPERACIONAL                        —
PCPARAMETROS   DTMXSALTER           DATE                                          Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*