# 📊 Tabela: PCCOTAI

### Estrutura de Colunas e Restrições

 Tabela          Coluna  Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOTAI     NUMPESQUISA  NUMBER(10,0)                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOTAI       CODCONCOR   VARCHAR2(4)                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOTAI         CODPROD   NUMBER(6,0)                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOTAI           PUNIT  NUMBER(18,6)                                           Sem descrição            OPERACIONAL                        —
PCCOTAI        DATALANC          DATE                                           Sem descrição            OPERACIONAL                        —
PCCOTAI         PTABELA  NUMBER(18,6)                                           Sem descrição            OPERACIONAL                        —
PCCOTAI     CODFUNCLANC   NUMBER(8,0)                                           Sem descrição            OPERACIONAL                        —
PCCOTAI        CUSTOFIN  NUMBER(18,6)                                           Sem descrição            OPERACIONAL                        —
PCCOTAI       CUSTOREAL  NUMBER(18,6)                                           Sem descrição            OPERACIONAL                        —
PCCOTAI       DESCRICAO  VARCHAR2(40)                                           Sem descrição            OPERACIONAL                        —
PCCOTAI     CUSTOULTENT  NUMBER(18,6)                                           Sem descrição            OPERACIONAL                        —
PCCOTAI PVENDAEMBALAGEM  NUMBER(18,6) Preço de venda atual da embalagem do produto.            OPERACIONAL                        —
PCCOTAI   PVENDAPRODUTO  NUMBER(18,6)              Preço de venda atual do produto.            OPERACIONAL                        —
PCCOTAI     CODAUXILIAR  NUMBER(16,0)  Código auxiliar da embalagem que foi cotada.    CHAVE PRIMÁRIA (PK)                        —
PCCOTAI       CODFILIAL   VARCHAR2(2) Código da filial que foi realizado a cotação.            OPERACIONAL                        —
PCCOTAI       PUNITATAC  NUMBER(18,6)                   Preço de atacado na cotação            OPERACIONAL                        —
PCCOTAI   PVENDAATACADO  NUMBER(18,6) Valor para gravar o preço de venda do atacado            OPERACIONAL                        —
PCCOTAI      OBSDECISAO VARCHAR2(100)           Observação sobre tomada de decisão.            OPERACIONAL                        —
PCCOTAI        PDECISAO  NUMBER(18,6)                   Preço de tomada de decisão.            OPERACIONAL                        —
PCCOTAI        EMOFERTA   VARCHAR2(1)                                     Em Oferta            OPERACIONAL                        —
PCCOTAI  GATILHOATACADO  VARCHAR2(50)                               Gatilho Atacado            OPERACIONAL                        —
PCCOTAI    VALORGATILHO  NUMBER(18,6)                                 Valor Gatilho            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*