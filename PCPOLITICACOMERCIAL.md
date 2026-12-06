# 📊 Tabela: PCPOLITICACOMERCIAL

### Estrutura de Colunas e Restrições

             Tabela             Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPOLITICACOMERCIAL          PERCDESC1 NUMBER(12,4)           1º Desconto progressivo            OPERACIONAL                        —
PCPOLITICACOMERCIAL          PERCDESC2 NUMBER(12,4)           2º Desconto progressivo            OPERACIONAL                        —
PCPOLITICACOMERCIAL          PERCDESC3 NUMBER(12,4)           3º Desconto progressivo            OPERACIONAL                        —
PCPOLITICACOMERCIAL          PERCDESC4 NUMBER(12,4)           4º Desconto progressivo            OPERACIONAL                        —
PCPOLITICACOMERCIAL          PERCDESC5 NUMBER(12,4)           5º Desconto progressivo            OPERACIONAL                        —
PCPOLITICACOMERCIAL          PERCDESC6 NUMBER(12,4)           6º Desconto progressivo            OPERACIONAL                        —
PCPOLITICACOMERCIAL          PERCDESC7 NUMBER(12,4)           7º Desconto progressivo            OPERACIONAL                        —
PCPOLITICACOMERCIAL          PERCDESC8 NUMBER(12,4)           8º Desconto progressivo            OPERACIONAL                        —
PCPOLITICACOMERCIAL          PERCDESC9 NUMBER(12,4)           9º Desconto progressivo            OPERACIONAL                        —
PCPOLITICACOMERCIAL         PERCDESC10 NUMBER(12,4)          10º Desconto progressivo            OPERACIONAL                        —
PCPOLITICACOMERCIAL           PERCDESC NUMBER(12,4)              Desconto pregressivo            OPERACIONAL                        —
PCPOLITICACOMERCIAL           CUSTOREP NUMBER(18,6)                   Custo reposição            OPERACIONAL                        —
PCPOLITICACOMERCIAL          PERCACRES NUMBER(12,6)           Percentual de acrescimo            OPERACIONAL                        —
PCPOLITICACOMERCIAL      PTABELAFORNEC NUMBER(12,6)                  Preço fornecedor            OPERACIONAL                        —
PCPOLITICACOMERCIAL         PERCREDPMC NUMBER(12,4) Percentual preço médio consumidor            OPERACIONAL                        —
PCPOLITICACOMERCIAL        CUSTOFORNEC NUMBER(12,6)                  Custo fornecedor            OPERACIONAL                        —
PCPOLITICACOMERCIAL CUSTOPROXIMACOMPRA NUMBER(18,6)              Custo proxima compra            OPERACIONAL                        —
PCPOLITICACOMERCIAL          MATRICULA  NUMBER(8,0)       Matricula do usuario logado            OPERACIONAL                        —
PCPOLITICACOMERCIAL             ROTINA VARCHAR2(40)        Rotina que fez a alteração            OPERACIONAL                        —
PCPOLITICACOMERCIAL          DATAALTER         DATE                 Data da alteração            OPERACIONAL                        —
PCPOLITICACOMERCIAL            CODPROD  NUMBER(6,0)                 Código do produto            OPERACIONAL                        —
PCPOLITICACOMERCIAL          CODFILIAL  VARCHAR2(2)                  Código da filial            OPERACIONAL                        —
PCPOLITICACOMERCIAL             TABELA VARCHAR2(30)     Tabela que disparou a trigger            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*