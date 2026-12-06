# 📊 Tabela: PCSUBCATEGORIAWEB

### Estrutura de Colunas e Restrições

           Tabela          Coluna  Tipo/Tamanho      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSUBCATEGORIAWEB CODSUBCATEGORIA  NUMBER(15,0)     Codigo Sub categoria    CHAVE PRIMÁRIA (PK)                        —
PCSUBCATEGORIAWEB       DESCRICAO VARCHAR2(100)  Descrição Sub categoria            OPERACIONAL                        —
PCSUBCATEGORIAWEB        CODSECAO  NUMBER(10,0)          Codigo da Secao    CHAVE PRIMÁRIA (PK)                        —
PCSUBCATEGORIAWEB    CODCATEGORIA  NUMBER(10,0)      Codigo da Categoria    CHAVE PRIMÁRIA (PK)                        —
PCSUBCATEGORIAWEB     SITUACAOWEB   VARCHAR2(1)                      Sem descrição            OPERACIONAL                        —
PCSUBCATEGORIAWEB      DTCADASTRO          DATE         Data de cadastro            OPERACIONAL                        —
PCSUBCATEGORIAWEB      DTULTALTER          DATE Data de ultima alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*