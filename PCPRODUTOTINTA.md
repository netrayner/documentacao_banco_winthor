# 📊 Tabela: PCPRODUTOTINTA

### Estrutura de Colunas e Restrições

        Tabela                 Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODUTOTINTA             CODMAQUINA  NUMBER(4,0)                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTOTINTA               CODLINHA VARCHAR2(40)                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTOTINTA           CODPRODTINTA VARCHAR2(40)                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTOTINTA               CODTCOMP  VARCHAR2(2)                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTOTINTA               DESCPROD VARCHAR2(70)                               Sem descrição            OPERACIONAL                        —
PCPRODUTOTINTA         PESOESPECIFICO NUMBER(10,6)                               Sem descrição            OPERACIONAL                        —
PCPRODUTOTINTA   CAPACIDADEVOLUMELATA NUMBER(18,6)                               Sem descrição            OPERACIONAL                        —
PCPRODUTOTINTA         CODPRODWINTHOR  NUMBER(6,0)                               Sem descrição            OPERACIONAL                        —
PCPRODUTOTINTA                   TIPO  VARCHAR2(1)                               Sem descrição            OPERACIONAL                        —
PCPRODUTOTINTA            CODBASETIPO VARCHAR2(10)        CÓD. DO TIPO BASE DA TINTA            OPERACIONAL                        —
PCPRODUTOTINTA       CODAUXILIARTINTA VARCHAR2(20)          CÓDIGO AUXILIAR DA TINTA            OPERACIONAL                        —
PCPRODUTOTINTA DESCONSIDERARPIGMENTOS  VARCHAR2(1) DESCONSIDERAR PREÇO DOS PIGMENTOS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*