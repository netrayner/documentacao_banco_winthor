# 📊 Tabela: PCINVENTENDERECO

### Estrutura de Colunas e Restrições

          Tabela         Coluna Tipo/Tamanho                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINVENTENDERECO      NUMINVENT  NUMBER(8,0)                                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINVENTENDERECO      CODFILIAL  VARCHAR2(2)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTENDERECO           DATA         DATE                                                         Sem descrição            OPERACIONAL                        —
PCINVENTENDERECO        CODFUNC  NUMBER(8,0)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTENDERECO    CODENDERECO NUMBER(10,0)                                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINVENTENDERECO  DTATUALIZACAO         DATE                                                         Sem descrição            OPERACIONAL                        —
PCINVENTENDERECO         VERSAO    NVARCHAR2                                            VERSAO DA ROTINA            OPERACIONAL                        —
PCINVENTENDERECO       INVENTOS  NUMBER(6,0)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTENDERECO       BLOQUEIO  VARCHAR2(1)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTENDERECO           TIPO  VARCHAR2(1)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTENDERECO  VALIDAESTOQUE  VARCHAR2(1)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTENDERECO     DIGITACEGA  VARCHAR2(1)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTENDERECO TODOSENDERECOS  VARCHAR2(2)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTENDERECO             RF  VARCHAR2(1)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTENDERECO     ATUALIZADO  VARCHAR2(1)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTENDERECO       CODPARAM NUMBER(10,0)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTENDERECO         STATUS  VARCHAR2(2)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTENDERECO  CODFUNCCANCEL  NUMBER(8,0) Indica a matricula do funcionário que cancelou o inventário            OPERACIONAL                        —
PCINVENTENDERECO       DTCANCEL         DATE               Indica a data que o inventário foi cancelado.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*