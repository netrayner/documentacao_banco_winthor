# 📊 Tabela: PCERROMENSAGEM

### Estrutura de Colunas e Restrições

        Tabela              Coluna   Tipo/Tamanho  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCERROMENSAGEM          CODIGOERRO    NUMBER(4,0)          Codigoerro             OPERACIONAL                        —
PCERROMENSAGEM           DESCRICAO  VARCHAR2(100)    Descricao do erro            OPERACIONAL                        —
PCERROMENSAGEM             DETALHE VARCHAR2(2000)      Detalhe do erro            OPERACIONAL                        —
PCERROMENSAGEM DATAULTIMAALTERACAO           DATE Dataultimaalteracao             OPERACIONAL                        —

---
*Documentação gerada automaticamente.*