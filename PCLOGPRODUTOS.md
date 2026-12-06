# 📊 Tabela: PCLOGPRODUTOS

### Estrutura de Colunas e Restrições

       Tabela               Coluna Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGPRODUTOS              CODUSUR  NUMBER(8,0)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLOGPRODUTOS        DATAALTERACAO         DATE                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLOGPRODUTOS        CAMPOALTERADO VARCHAR2(20)                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLOGPRODUTOS VALORANTERIORDOCAMPO VARCHAR2(80)                                  Sem descrição            OPERACIONAL                        —
PCLOGPRODUTOS    VALORATUALDOCAMPO VARCHAR2(80)                                  Sem descrição            OPERACIONAL                        —
PCLOGPRODUTOS              CODPROD  NUMBER(6,0) Código do Produto que foi alterado.     CHAVE PRIMÁRIA (PK)                        —
PCLOGPRODUTOS           ROTINALANC VARCHAR2(40)      Indica a rotina dos lançamento.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*