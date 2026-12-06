# 📊 Tabela: PCESTRUTURALAYOUTREGISTRO

### Estrutura de Colunas e Restrições

                   Tabela           Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTRUTURALAYOUTREGISTRO           CODIGO NUMBER(10,0)    Código do layout    CHAVE PRIMÁRIA (PK)                        —
PCESTRUTURALAYOUTREGISTRO CODIGO_ESTRUTURA NUMBER(10,0) Código da estrutura CHAVE ESTRANGEIRA (FK)          PCESTRUTURALAYOUT
PCESTRUTURALAYOUTREGISTRO             NOME VARCHAR2(32)   Nome da estrutura            OPERACIONAL                        —
PCESTRUTURALAYOUTREGISTRO            ORDEM  NUMBER(3,0)  Ordem da estrutura            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*