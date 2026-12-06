# 📊 Tabela: PCFORMULA

### Estrutura de Colunas e Restrições

   Tabela         Coluna  Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFORMULA     CODFORMULA VARCHAR2(200)             Código da formula    CHAVE PRIMÁRIA (PK)                        —
PCFORMULA      DESCRICAO VARCHAR2(300)          Descrição da formula            OPERACIONAL                        —
PCFORMULA        FORMULA          CLOB                       Formula            OPERACIONAL                        —
PCFORMULA CODTIPOFORMULA   NUMBER(8,0)     Código do tipo da fórmula CHAVE ESTRANGEIRA (FK)              PCFORMULATIPO
PCFORMULA     DTCADASTRO          DATE              Data de cadastro            OPERACIONAL                        —
PCFORMULA  CODUSUARIOINC   NUMBER(8,0) Código do usuário de inclusão            OPERACIONAL                        —
PCFORMULA    DTALTERACAO          DATE             Data de alteração            OPERACIONAL                        —
PCFORMULA  CODUSUARIOALT   NUMBER(8,0) Código do usuario que alterou            OPERACIONAL                        —
PCFORMULA         CODIGO   NUMBER(4,0)          Indice para pesquisa            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*