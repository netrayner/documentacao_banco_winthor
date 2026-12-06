# 📊 Tabela: PCPESQUISA

### Estrutura de Colunas e Restrições

    Tabela       Coluna   Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPESQUISA  CODPESQUISA    NUMBER(8,0)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPESQUISA NOMEPESQUISA   VARCHAR2(60)                                  Sem descrição            OPERACIONAL                        —
PCPESQUISA    MATRICULA    NUMBER(8,0)                                  Sem descrição            OPERACIONAL                        —
PCPESQUISA         DATA           DATE                                  Sem descrição            OPERACIONAL                        —
PCPESQUISA TIPORESPOSTA    VARCHAR2(1)                                  Sem descrição            OPERACIONAL                        —
PCPESQUISA     NUMMANIF    NUMBER(8,0)                                  Sem descrição            OPERACIONAL                        —
PCPESQUISA       NUMSEQ    NUMBER(2,0)                                  Sem descrição            OPERACIONAL                        —
PCPESQUISA       SCRIPT VARCHAR2(4000)                                  Sem descrição            OPERACIONAL                        —
PCPESQUISA     DTINICIO           DATE Indica a data de inicio da pesquisa.            OPERACIONAL                        —
PCPESQUISA        DTFIM           DATE  Indica a data de final da pesquisa.            OPERACIONAL                        —
PCPESQUISA        ATIVA    VARCHAR2(1)     Indica se a pesquisa esta ativa.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*