# 📊 Tabela: PCCOTAC

### Estrutura de Colunas e Restrições

 Tabela        Coluna Tipo/Tamanho                                                                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOTAC   NUMPESQUISA NUMBER(10,0)                                                                                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOTAC       CODPROD  NUMBER(6,0)                                                                                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCOTAC   DATAGERACAO         DATE                                                                                                  Sem descrição            OPERACIONAL                        —
PCCOTAC     CODFILIAL  VARCHAR2(2)                                                                                                  Sem descrição            OPERACIONAL                        —
PCCOTAC      CODPLPAG  NUMBER(4,0)                                                                                                  Sem descrição            OPERACIONAL                        —
PCCOTAC     NUMREGIAO  NUMBER(4,0)                                                                                                  Sem descrição            OPERACIONAL                        —
PCCOTAC     DESCRICAO VARCHAR2(40)                                                                                                  Sem descrição            OPERACIONAL                        —
PCCOTAC     EMBALAGEM VARCHAR2(12)                                                                                                  Sem descrição            OPERACIONAL                        —
PCCOTAC   CODFUNCGERA  NUMBER(8,0)                                                                                                  Sem descrição            OPERACIONAL                        —
PCCOTAC DESCRICAOPESQ VARCHAR2(40)                                                                                                  Sem descrição            OPERACIONAL                        —
PCCOTAC          TIPO  VARCHAR2(2)                                                                                                  Sem descrição            OPERACIONAL                        —
PCCOTAC   CODAUXILIAR NUMBER(16,0)                                                            Código auxiliar da embalagem a ser cotada    CHAVE PRIMÁRIA (PK)                        —
PCCOTAC      SITUACAO  VARCHAR2(2) Este campo é para dizer qual a situação da cotação que está sendo feita, se é Em edição e concluída.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*