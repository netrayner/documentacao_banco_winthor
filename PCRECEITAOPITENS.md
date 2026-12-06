# 📊 Tabela: PCRECEITAOPITENS

### Estrutura de Colunas e Restrições

          Tabela        Coluna Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRECEITAOPITENS         NUMOP NUMBER(10,0)               Código da ordem de produção    CHAVE PRIMÁRIA (PK)                        —
PCRECEITAOPITENS       CODPROD  NUMBER(6,0)               Código do produto produzido    CHAVE PRIMÁRIA (PK)                        —
PCRECEITAOPITENS   QTAPRODUZIR NUMBER(22,6)                Quantidade a ser produzida            OPERACIONAL                        —
PCRECEITAOPITENS   QTPRODUZIDO NUMBER(22,6) Quantidade produzido no final do processo            OPERACIONAL                        —
PCRECEITAOPITENS    DTCADASTRO         DATE                          Data de cadastro            OPERACIONAL                        —
PCRECEITAOPITENS   DTALTERACAO         DATE                         Data de alteração            OPERACIONAL                        —
PCRECEITAOPITENS CODUSUARIOINC  NUMBER(8,0)             Código do usuário que incluiu            OPERACIONAL                        —
PCRECEITAOPITENS CODUSUARIOALT  NUMBER(8,0)             Código do usuário que alterou            OPERACIONAL                        —
PCRECEITAOPITENS CODUSUARIOCAN  NUMBER(8,0)            Código do usuário que cancelou            OPERACIONAL                        —
PCRECEITAOPITENS         CICLO  NUMBER(4,0)              Ciclo de produção do produto    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*