# 📊 Tabela: PCLOGFORMULA

### Estrutura de Colunas e Restrições

      Tabela         Coluna  Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGFORMULA          DTLOG          DATE               Data de geração do log            OPERACIONAL                        —
PCLOGFORMULA  CODUSUARIOLOG   NUMBER(8,0) Códigod o usuário alterou a registro            OPERACIONAL                        —
PCLOGFORMULA     CODFORMULA VARCHAR2(200)                    Código da formula            OPERACIONAL                        —
PCLOGFORMULA      DESCRICAO VARCHAR2(300)                 Descrição da formula            OPERACIONAL                        —
PCLOGFORMULA        FORMULA          CLOB                              Fórmula            OPERACIONAL                        —
PCLOGFORMULA CODTIPOFORMULA   NUMBER(8,0)               Código tipo da fórmula            OPERACIONAL                        —
PCLOGFORMULA     DTCADASTRO          DATE                     Data de cadastro            OPERACIONAL                        —
PCLOGFORMULA  CODUSUARIOINC   NUMBER(8,0)              Código usuario inclusão            OPERACIONAL                        —
PCLOGFORMULA    DTALTERACAO          DATE                    Data de alteração            OPERACIONAL                        —
PCLOGFORMULA  CODUSUARIOALT   NUMBER(8,0)             Código usuario alteração            OPERACIONAL                        —
PCLOGFORMULA         CODIGO   NUMBER(4,0)                   Índice de pesquisa            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*