# 📊 Tabela: PCVASILHAMEEMB

### Estrutura de Colunas e Restrições

        Tabela          Coluna Tipo/Tamanho    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVASILHAMEEMB    CODVASILHAME  NUMBER(6,0)       Codigo Vasilhame            OPERACIONAL                        —
PCVASILHAMEEMB       DESCRICAO VARCHAR2(40) Descricao do vasilhame            OPERACIONAL                        —
PCVASILHAMEEMB    PERMITEVENDA  VARCHAR2(1)          Permite venda            OPERACIONAL                        —
PCVASILHAMEEMB          PVENDA NUMBER(12,3)         Preço de venda            OPERACIONAL                        —
PCVASILHAMEEMB     CODAUXILIAR NUMBER(20,0)        Codigo Auxiliar    CHAVE PRIMÁRIA (PK)                        —
PCVASILHAMEEMB       CODFILIAL  VARCHAR2(2)          Codigo Filial    CHAVE PRIMÁRIA (PK)                        —
PCVASILHAMEEMB      DTEXCLUSAO         DATE                    Sem descrição            OPERACIONAL                        —
PCVASILHAMEEMB USUARIOEXCLUSAO  VARCHAR2(4)                    Sem descrição            OPERACIONAL                        —
PCVASILHAMEEMB       ENGRADADO  VARCHAR2(1)            VARCHAR2(1)            OPERACIONAL                        —
PCVASILHAMEEMB CONTROLAESTOQUE  VARCHAR2(1)            VARCHAR2(1)            OPERACIONAL                        —
PCVASILHAMEEMB         CODPROD  NUMBER(6,0)              NUMBER(6)            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*