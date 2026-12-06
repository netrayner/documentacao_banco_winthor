# 📊 Tabela: PCCOTACAOIMP

### Estrutura de Colunas e Restrições

      Tabela        Coluna   Tipo/Tamanho                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOTACAOIMP    NUMCOTACAO    NUMBER(8,0)                          Número da cotação    CHAVE PRIMÁRIA (PK)                        —
PCCOTACAOIMP DTINIVIGENCIA           DATE                 Data do início da vigência            OPERACIONAL                        —
PCCOTACAOIMP DTFIMVIGENCIA           DATE                       Data fim da vigência            OPERACIONAL                        —
PCCOTACAOIMP    DTCADASTRO           DATE                           Data de cadastro            OPERACIONAL                        —
PCCOTACAOIMP   CODFUNCLANC    NUMBER(8,0) Código do funonário que efetuou o cadastro            OPERACIONAL                        —
PCCOTACAOIMP     CODROTINA    NUMBER(8,0)    Código da rotina que efetuou o cadastro            OPERACIONAL                        —
PCCOTACAOIMP      SITUACAO        CHAR(1)  Situação do pedido (Aberto/Fechado/Ambos)            OPERACIONAL                        —
PCCOTACAOIMP  DTFECHAMENTO           DATE              Data de fechamento da cotação            OPERACIONAL                        —
PCCOTACAOIMP    OBSERVACAO VARCHAR2(4000)             Observação referente a cotação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*