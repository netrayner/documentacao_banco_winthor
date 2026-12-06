# 📊 Tabela: PCESPECIFICACAOIMP

### Estrutura de Colunas e Restrições

            Tabela           Coluna  Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESPECIFICACAOIMP CODESPECIFICACAO  VARCHAR2(20)         Código do Atributo    CHAVE PRIMÁRIA (PK)                        —
PCESPECIFICACAOIMP        DESCRICAO VARCHAR2(100)      Descrição do Atributo            OPERACIONAL                        —
PCESPECIFICACAOIMP      CODATRIBUTO  VARCHAR2(20)    Código da especificação    CHAVE PRIMÁRIA (PK)                        —
PCESPECIFICACAOIMP       DTCADASTRO          DATE            Data do Vinculo            OPERACIONAL                        —
PCESPECIFICACAOIMP       CODUSUARIO   NUMBER(8,0) Código do usuário Cadastro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*