# 📊 Tabela: PCTRIBUTEXCECAO

### Estrutura de Colunas e Restrições

         Tabela          Coluna  Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTRIBUTEXCECAO           CODST   NUMBER(4,0)               Código da tributação de origem    CHAVE PRIMÁRIA (PK)                        —
PCTRIBUTEXCECAO    CODSTEXCECAO   NUMBER(4,0)              Código da tributação da exceção    CHAVE PRIMÁRIA (PK)                        —
PCTRIBUTEXCECAO        CODREGRA   NUMBER(6,0)                   Código da regra de exceção    CHAVE PRIMÁRIA (PK)                        —
PCTRIBUTEXCECAO      DTCADASTRO          DATE                             Data de cadastro            OPERACIONAL                        —
PCTRIBUTEXCECAO   CODUSUARIOINC   NUMBER(8,0)               Código o usuário que cadastrou            OPERACIONAL                        —
PCTRIBUTEXCECAO     DTALTERACAO          DATE                            Data de alteração            OPERACIONAL                        —
PCTRIBUTEXCECAO   CODUSUARIOALT   NUMBER(8,0)                Código do usuário que alterou            OPERACIONAL                        —
PCTRIBUTEXCECAO       DESCRICAO VARCHAR2(400)                         Descrição da Exceção            OPERACIONAL                        —
PCTRIBUTEXCECAO ORDEMPRIORIDADE   NUMBER(4,0) Ordem de Prioridade de Aplicação da Exceção             OPERACIONAL                        —

---
*Documentação gerada automaticamente.*