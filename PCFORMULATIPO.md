# 📊 Tabela: PCFORMULATIPO

### Estrutura de Colunas e Restrições

       Tabela         Coluna  Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFORMULATIPO CODTIPOFORMULA   NUMBER(8,0)     Códigodo tipo  da formula    CHAVE PRIMÁRIA (PK)                        —
PCFORMULATIPO      DESCRICAO VARCHAR2(100)  Descrição do tipo da formula            OPERACIONAL                        —
PCFORMULATIPO     DTCADASTRO          DATE              Data de cadastro            OPERACIONAL                        —
PCFORMULATIPO  CODUSUARIOINC   NUMBER(8,0) Código do usuário de inclusão            OPERACIONAL                        —
PCFORMULATIPO    DTALTERACAO          DATE             Data de alteração            OPERACIONAL                        —
PCFORMULATIPO  CODUSUARIOALT   NUMBER(8,0) Código do usuario que alterou            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*