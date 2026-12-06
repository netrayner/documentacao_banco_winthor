# 📊 Tabela: PCRECEITAINGREDIENTE

### Estrutura de Colunas e Restrições

              Tabela           Coluna Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRECEITAINGREDIENTE        CODFILIAL  VARCHAR2(2)                                  Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCRECEITAINGREDIENTE          CODPROD  NUMBER(6,0)                       Código do produto produzido    CHAVE PRIMÁRIA (PK)                        —
PCRECEITAINGREDIENTE  CODMATERIAPRIMA NUMBER(10,0)                Código do produto de materia prima    CHAVE PRIMÁRIA (PK)                        —
PCRECEITAINGREDIENTE     QTNECESSARIA NUMBER(22,6)             Quantidade necessária para a produção            OPERACIONAL                        —
PCRECEITAINGREDIENTE    PRCNECESSARIA NUMBER(22,6)    Percentual que a produto representa na receita            OPERACIONAL                        —
PCRECEITAINGREDIENTE       VLUNITARIO NUMBER(22,6)                         Valor unitário do produto            OPERACIONAL                        —
PCRECEITAINGREDIENTE            ETAPA VARCHAR2(15)       Etapa da produção que o produto e utilizado    CHAVE PRIMÁRIA (PK)                        —
PCRECEITAINGREDIENTE    QTFRAGMENTADA NUMBER(22,6)                            Quantidade fragmentada            OPERACIONAL                        —
PCRECEITAINGREDIENTE PRODUTOPRINCIPAL  VARCHAR2(1) Valida se o produto e a base principal da receita            OPERACIONAL                        —
PCRECEITAINGREDIENTE       DTCADASTRO         DATE                                  Data de cadastro            OPERACIONAL                        —
PCRECEITAINGREDIENTE      DTALTERACAO         DATE                                 Data de alteração            OPERACIONAL                        —
PCRECEITAINGREDIENTE    CODUSUARIOINC  NUMBER(8,0)                     Código do usuário que incluiu            OPERACIONAL                        —
PCRECEITAINGREDIENTE    CODUSUARIOALT  NUMBER(8,0)                     Código do usuário que alterou            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*