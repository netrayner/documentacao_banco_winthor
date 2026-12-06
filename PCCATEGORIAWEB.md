# 📊 Tabela: PCCATEGORIAWEB

### Estrutura de Colunas e Restrições

        Tabela       Coluna  Tipo/Tamanho       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCATEGORIAWEB CODCATEGORIA  NUMBER(10,0)       Codigo da Categoria    CHAVE PRIMÁRIA (PK)                        —
PCCATEGORIAWEB    DESCRICAO VARCHAR2(100)    Descrição da Categoria            OPERACIONAL                        —
PCCATEGORIAWEB     CODSECAO  NUMBER(10,0)           Codigo da Seção            OPERACIONAL                        —
PCCATEGORIAWEB  SITUACAOWEB   VARCHAR2(1)               VARCHAR2(1)            OPERACIONAL                        —
PCCATEGORIAWEB   DTCADASTRO          DATE          Data de cadastro            OPERACIONAL                        —
PCCATEGORIAWEB   DTULTALTER          DATE Data de ultima alteração             OPERACIONAL                        —

---
*Documentação gerada automaticamente.*