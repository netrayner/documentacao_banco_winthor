# 📊 Tabela: PCCLASSIFICMERC

### Estrutura de Colunas e Restrições

         Tabela           Coluna Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCLASSIFICMERC CODCLASSIFICMERC  NUMBER(6,0)                    Chave primaria para a tabela.    CHAVE PRIMÁRIA (PK)                        —
PCCLASSIFICMERC        CODFILIAL  VARCHAR2(2) Representa para qual filial sera válido a regra.            OPERACIONAL                        —
PCCLASSIFICMERC         CODDEPTO  NUMBER(6,0)          Departamento vinculado a classificacao.            OPERACIONAL                        —
PCCLASSIFICMERC           CODSEC  NUMBER(6,0)                 Seção vinculada a classificacao.            OPERACIONAL                        —
PCCLASSIFICMERC     CODCATEGORIA  NUMBER(6,0)             Categoria vinculada a classificacao.            OPERACIONAL                        —
PCCLASSIFICMERC  CODSUBCATEGORIA  NUMBER(6,0)         Sub Categoria vinculada a classificacao.            OPERACIONAL                        —
PCCLASSIFICMERC          CODPROD  NUMBER(6,0)               Produto vinculado a classificacao.            OPERACIONAL                        —
PCCLASSIFICMERC     MARGEMVAREJO  NUMBER(6,2)             Margem para sugerir preço de varejo.            OPERACIONAL                        —
PCCLASSIFICMERC       MARGEMATAC  NUMBER(6,2)            Margem para sugerir preço de atacado.            OPERACIONAL                        —
PCCLASSIFICMERC  MARGEMMINVAREJO  NUMBER(6,2)         Margem minima para sugerir preco varejo.            OPERACIONAL                        —
PCCLASSIFICMERC    MARGEMMINATAC  NUMBER(6,2)     Margem minima para sugerir preco de atacado.            OPERACIONAL                        —
PCCLASSIFICMERC            CODST  NUMBER(4,0)                   Codigo da Situacao tributaria.            OPERACIONAL                        —
PCCLASSIFICMERC     CODCOMPRADOR  NUMBER(8,0)                              Código do comprador            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*