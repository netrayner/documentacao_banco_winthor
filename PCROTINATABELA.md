# 📊 Tabela: PCROTINATABELA

### Estrutura de Colunas e Restrições

        Tabela             Coluna  Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCROTINATABELA          CODROTINA   NUMBER(4,0)                          Código da rotina    CHAVE PRIMÁRIA (PK)                        —
PCROTINATABELA         NOMEOBJETO  VARCHAR2(40)         Nome da tabela vinculado a rotina    CHAVE PRIMÁRIA (PK)                        —
PCROTINATABELA    USARCADGENERICO       CHAR(1) Verifica se aceita usar cadastro generico            OPERACIONAL                        —
PCROTINATABELA WHEREADICIONALPESQ VARCHAR2(250)   Clausula adiciona no select de pesquisa            OPERACIONAL                        —
PCROTINATABELA       TITULOROTINA VARCHAR2(150)                                       Sem descrição            OPERACIONAL                        —
PCROTINATABELA     PERMITEINCLUIR   VARCHAR2(1)                                       Sem descrição            OPERACIONAL                        —
PCROTINATABELA     PERMITEALTERAR   VARCHAR2(1)                                       Sem descrição            OPERACIONAL                        —
PCROTINATABELA     PERMITEEXCLUIR   VARCHAR2(1)                                       Sem descrição            OPERACIONAL                        —
PCROTINATABELA         DTCADASTRO          DATE                                       Sem descrição            OPERACIONAL                        —
PCROTINATABELA ATUALIZARPERMISSAO   VARCHAR2(1)                                       Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*