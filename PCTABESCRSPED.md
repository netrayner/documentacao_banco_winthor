# 📊 Tabela: PCTABESCRSPED

### Estrutura de Colunas e Restrições

       Tabela        Coluna   Tipo/Tamanho                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTABESCRSPED     SEQUENCIA   NUMBER(10,0)                                Sequência da tabela    CHAVE PRIMÁRIA (PK)                        —
PCTABESCRSPED        TABELA   VARCHAR2(20)                           Número da tabela no SPED            OPERACIONAL                        —
PCTABESCRSPED   DATAINIESCR           DATE Data Inicial da Escrituração conforme leiaute SPED            OPERACIONAL                        —
PCTABESCRSPED   DATAFINESCR           DATE   Data Final da Escrituração conforme leiaute SPED            OPERACIONAL                        —
PCTABESCRSPED     CODNATREC    VARCHAR2(3)    Código da Natureza da Receita da tabela no SPED            OPERACIONAL                        —
PCTABESCRSPED       CODPROD    NUMBER(6,0)                                  Código do Produto            OPERACIONAL                        —
PCTABESCRSPED  DESCRPRODUTO VARCHAR2(1000)                               Descrição do Produto            OPERACIONAL                        —
PCTABESCRSPED           NCM   VARCHAR2(20)               NCM - Nomenclatura Comum do Mercosul            OPERACIONAL                        —
PCTABESCRSPED     EMBALAGEM   VARCHAR2(50)                             Descrição da embalagem            OPERACIONAL                        —
PCTABESCRSPED        VOLUME  VARCHAR2(100)                                Descrição do volume            OPERACIONAL                        —
PCTABESCRSPED VOLUMEINICIAL   NUMBER(18,6)                   Valor numérico do Volume inicial            OPERACIONAL                        —
PCTABESCRSPED   VOLUMEFINAL   NUMBER(18,6)                     Valor numérico do Volume final            OPERACIONAL                        —
PCTABESCRSPED  TIPOREGISTRO    VARCHAR2(5) Tipo do Registro para ser filtrado caso necessário            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*