# 📊 Tabela: PCCLASSIFICMERCWEB

### Estrutura de Colunas e Restrições

            Tabela             Coluna Tipo/Tamanho                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCLASSIFICMERCWEB        CODAUXILIAR NUMBER(20,0)                                  Codigo Auxiliar da Embalagem    CHAVE PRIMÁRIA (PK)                        —
PCCLASSIFICMERCWEB          CODFILIAL  VARCHAR2(2)                                              Codigo da Filial    CHAVE PRIMÁRIA (PK)                        —
PCCLASSIFICMERCWEB        CODDEPTOWEB NUMBER(10,0)                                              Departamento Web            OPERACIONAL                        —
PCCLASSIFICMERCWEB        CODSECAOWEB NUMBER(10,0)                                                     Seção Web            OPERACIONAL                        —
PCCLASSIFICMERCWEB    CODCATEGORIAWEB NUMBER(10,0)                                                  CategoriaWeb            OPERACIONAL                        —
PCCLASSIFICMERCWEB CODSUBCATEGORIAWEB NUMBER(10,0)                                              Subcategoria Web            OPERACIONAL                        —
PCCLASSIFICMERCWEB             NUMSEQ NUMBER(20,0) Número sequencial de cadastro de classificação mercadológica.    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*