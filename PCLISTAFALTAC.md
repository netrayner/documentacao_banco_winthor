# 📊 Tabela: PCLISTAFALTAC

### Estrutura de Colunas e Restrições

       Tabela          Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLISTAFALTAC        NUMLISTA  NUMBER(6,0)   Numero da lista de compras    CHAVE PRIMÁRIA (PK)                        —
PCLISTAFALTAC       CODFILIAL  VARCHAR2(2)             Código da filial            OPERACIONAL                        —
PCLISTAFALTAC           LISTA VARCHAR2(40)                Nome da lista            OPERACIONAL                        —
PCLISTAFALTAC CODFUNCCADASTRO  NUMBER(6,0)        Código do funcionário            OPERACIONAL                        —
PCLISTAFALTAC      DTCADASTRO         DATE             Data do cadastro            OPERACIONAL                        —
PCLISTAFALTAC          STATUS  VARCHAR2(1) Data de exclusao do registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*