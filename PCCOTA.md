# 📊 Tabela: PCCOTA

### Estrutura de Colunas e Restrições

Tabela              Coluna  Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOTA          CODCOTACAO   NUMBER(8,0)                                Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOTA             CODPROD   NUMBER(8,0)                                Sem descrição            OPERACIONAL                        —
PCCOTA             CODCONC   VARCHAR2(4)                                Sem descrição            OPERACIONAL                        —
PCCOTA              CODCLI   NUMBER(8,0)                                Sem descrição            OPERACIONAL                        —
PCCOTA               PUNIT  NUMBER(18,6)                       Vlr unitário            OPERACIONAL                        —
PCCOTA                DATA          DATE                                Sem descrição            OPERACIONAL                        —
PCCOTA             CODUSUR   NUMBER(8,0)                                Sem descrição            OPERACIONAL                        —
PCCOTA           NUMREGIAO   NUMBER(4,0)                                Sem descrição            OPERACIONAL                        —
PCCOTA           CODFILIAL   VARCHAR2(2)                                Sem descrição            OPERACIONAL                        —
PCCOTA             PTABELA  NUMBER(18,6)                                Sem descrição            OPERACIONAL                        —
PCCOTA            CODPLPAG   NUMBER(4,0)                                Sem descrição            OPERACIONAL                        —
PCCOTA               FONTE   VARCHAR2(1)                                Sem descrição            OPERACIONAL                        —
PCCOTA            CUSTOFIN  NUMBER(18,6)                                Sem descrição            OPERACIONAL                        —
PCCOTA           CUSTOREAL  NUMBER(18,6)                                Sem descrição            OPERACIONAL                        —
PCCOTA               PRAZO   NUMBER(4,0)                                Sem descrição            OPERACIONAL                        —
PCCOTA             DATADOC          DATE                                Sem descrição            OPERACIONAL                        —
PCCOTA           PRECOCON1  NUMBER(10,2)                                Sem descrição            OPERACIONAL                        —
PCCOTA           PRECOCON2  NUMBER(10,2)                                Sem descrição            OPERACIONAL                        —
PCCOTA           PRECOCON3  NUMBER(10,2)                                Sem descrição            OPERACIONAL                        —
PCCOTA           PRECOCON4  NUMBER(10,2)                                Sem descrição            OPERACIONAL                        —
PCCOTA           PRECOCON5  NUMBER(10,2)                                Sem descrição            OPERACIONAL                        —
PCCOTA                 OBS  VARCHAR2(30)                                Sem descrição            OPERACIONAL                        —
PCCOTA             ESTOQUE   VARCHAR2(1)                                Sem descrição            OPERACIONAL                        —
PCCOTA         CODAUXILIAR  NUMBER(16,0)                                Sem descrição            OPERACIONAL                        —
PCCOTA               LISTA   NUMBER(6,0)                                Sem descrição            OPERACIONAL                        —
PCCOTA  PERCMAXDESCMERCADO   NUMBER(7,4) Percentual máximo desconto mercado            OPERACIONAL                        —
PCCOTA                OBS2 VARCHAR2(500)                       OBSEVAÇÃO 2.            OPERACIONAL                        —
PCCOTA         CODPRODCONC   NUMBER(6,0)       Gravar o produto concorrente            OPERACIONAL                        —
PCCOTA           PUNITATAC  NUMBER(18,6)        Preço de atacado na cotação            OPERACIONAL                        —
PCCOTA         NUMPESQUISA  NUMBER(10,0)                 Número da pesquisa            OPERACIONAL                        —
PCCOTA TIPOEMBALAGEMPEDIDO   VARCHAR2(1)         Tipo da embalagem do item.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*