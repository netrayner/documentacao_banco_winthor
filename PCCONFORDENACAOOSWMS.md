# 📊 Tabela: PCCONFORDENACAOOSWMS

### Estrutura de Colunas e Restrições

              Tabela                  Coluna  Tipo/Tamanho                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFORDENACAOOSWMS            CODORDENACAO   NUMBER(4,0)                                      Código da ordenação    CHAVE PRIMÁRIA (PK)                        —
PCCONFORDENACAOOSWMS                   CODOS   NUMBER(4,0)                                   Código do tipo da o.s.            OPERACIONAL                        —
PCCONFORDENACAOOSWMS                TIPO_DOC   VARCHAR2(2)                        Tipo do documento - o.s./etiqueta            OPERACIONAL                        —
PCCONFORDENACAOOSWMS                OPERACAO   VARCHAR2(1)                         Tipo da operação - entrada/saída            OPERACIONAL                        —
PCCONFORDENACAOOSWMS             AGRUPAMENTO   VARCHAR2(2)                            Agrupamento definito - vários            OPERACIONAL                        —
PCCONFORDENACAOOSWMS                 ORDERBY VARCHAR2(250)                                  Cláusula order by final            OPERACIONAL                        —
PCCONFORDENACAOOSWMS           ORDERBY_ITENS VARCHAR2(250)                                Ordenação dos itens da OS            OPERACIONAL                        —
PCCONFORDENACAOOSWMS TIPO_CONF_ORDERBY_ITENS       CHAR(2) Tipo de configuração utilizada para ordernação dos itens            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*