# 📊 Tabela: PCPRODUTNESTLE

### Estrutura de Colunas e Restrições

        Tabela            Coluna Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODUTNESTLE           CODPROD VARCHAR2(15)                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTNESTLE         DESCRICAO VARCHAR2(40)                                               Sem descrição            OPERACIONAL                        —
PCPRODUTNESTLE    CODGRUPONESTLE  NUMBER(4,0)                                               Sem descrição            OPERACIONAL                        —
PCPRODUTNESTLE CODSUBGRUPONESTLE  NUMBER(4,0)                                               Sem descrição            OPERACIONAL                        —
PCPRODUTNESTLE  CODFAMILIANESTLE  NUMBER(4,0)                                               Sem descrição            OPERACIONAL                        —
PCPRODUTNESTLE       CODAUXILIAR NUMBER(16,0)                                               Sem descrição            OPERACIONAL                        —
PCPRODUTNESTLE      CODAUXILIAR2 NUMBER(16,0)                                               Sem descrição            OPERACIONAL                        —
PCPRODUTNESTLE      CODAUXILIAR3 NUMBER(16,0)                                               Sem descrição            OPERACIONAL                        —
PCPRODUTNESTLE      CODAUXILIAR4 NUMBER(16,0)                                               Sem descrição            OPERACIONAL                        —
PCPRODUTNESTLE     FATORQTUNITCX  NUMBER(8,2) Indica o fator de conversão da quantidade master.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*