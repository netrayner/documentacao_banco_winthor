# 📊 Tabela: PCRECEITAOP

### Estrutura de Colunas e Restrições

     Tabela          Coluna  Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRECEITAOP           NUMOP  NUMBER(10,0)                 Código da ordem de produção    CHAVE PRIMÁRIA (PK)                        —
PCRECEITAOP       CODFILIAL   VARCHAR2(2)                            Código da filial            OPERACIONAL                        —
PCRECEITAOP   DTAGENDAMENTO          DATE                         Data de agendamento            OPERACIONAL                        —
PCRECEITAOP DTINICIALIZACAO          DATE     Data inicilaização da ordem de produção            OPERACIONAL                        —
PCRECEITAOP   DTFINALIZACAO          DATE       Data finalização da ordem de produção            OPERACIONAL                        —
PCRECEITAOP     DTCANCELADO          DATE                        Data de cancelamento            OPERACIONAL                        —
PCRECEITAOP MOTIVOCANCELADO VARCHAR2(500) Motivo do cancelamento da ordem de produção            OPERACIONAL                        —
PCRECEITAOP      DTCADASTRO          DATE                            Data de cadastro            OPERACIONAL                        —
PCRECEITAOP     DTALTERACAO          DATE                           Data de alteração            OPERACIONAL                        —
PCRECEITAOP   CODUSUARIOINC   NUMBER(8,0)               Código do usuário que incluiu            OPERACIONAL                        —
PCRECEITAOP   CODUSUARIOALT   NUMBER(8,0)               Código do usuário que alterou            OPERACIONAL                        —
PCRECEITAOP   CODUSUARIOCAN   NUMBER(8,0)              Código do usuário que cancelou            OPERACIONAL                        —
PCRECEITAOP     QTPRODUZIDO  NUMBER(22,6)                        Quantidade produzido            OPERACIONAL                        —
PCRECEITAOP   CODUSUARIOEST   NUMBER(8,0)    Código do usuário que estorno a produção            OPERACIONAL                        —
PCRECEITAOP     DTESTORNADO          DATE                 Data de estorno da produção            OPERACIONAL                        —
PCRECEITAOP   MOTIVOESTORNO VARCHAR2(500)               Motivo do estorno da produção            OPERACIONAL                        —
PCRECEITAOP     NUMOPORIGEM  NUMBER(10,0)    Código do usuário que estorno a produção            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*