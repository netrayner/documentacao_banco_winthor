# 📊 Tabela: PCPRODUTOPOREQUIP

### Estrutura de Colunas e Restrições

           Tabela         Coluna Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODUTOPOREQUIP   CODPRODEQUIP  NUMBER(6,0)   Código do Produto Equipamento.    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTOPOREQUIP CODEQUIPAMENTO NUMBER(10,0)           Codigo do Equipamento.    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTOPOREQUIP   IDPATRIMONIO VARCHAR2(75)     Identificação do Patrimonio.            OPERACIONAL                        —
PCPRODUTOPOREQUIP        CODPROD  NUMBER(6,0)               Codigo do Produto.    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTOPOREQUIP         CODCLI  NUMBER(8,0)               Código do Cliente.    CHAVE PRIMÁRIA (PK)                        —
PCPRODUTOPOREQUIP  PERIODICIDADE  NUMBER(4,0)           Periodicidade em dias.            OPERACIONAL                        —
PCPRODUTOPOREQUIP             QT NUMBER(20,6)                      Quantidade.            OPERACIONAL                        —
PCPRODUTOPOREQUIP         DTLANC         DATE              Data do lançamento.            OPERACIONAL                        —
PCPRODUTOPOREQUIP    CODFUNCLANC  NUMBER(8,0)       Funcionário do lançamento.            OPERACIONAL                        —
PCPRODUTOPOREQUIP         STATUS  VARCHAR2(1) Situação do produto equipamento.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*