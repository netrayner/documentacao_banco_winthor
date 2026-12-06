# 📊 Tabela: PCMETAVALOR

### Estrutura de Colunas e Restrições

     Tabela               Coluna Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMETAVALOR         CODMETAVALOR  NUMBER(6,0)               Cód. oo valor da meta cadastrada.    CHAVE PRIMÁRIA (PK)                        —
PCMETAVALOR CODMETAPRODUTIVIDADE  NUMBER(6,0) Cód. da produtividade que meta está relacionada            OPERACIONAL                        —
PCMETAVALOR            VLINICIAL NUMBER(20,6)                                   Valor inicial            OPERACIONAL                        —
PCMETAVALOR              VLFINAL NUMBER(20,6)                                     Valor final            OPERACIONAL                        —
PCMETAVALOR             VLAPAGAR NUMBER(20,6)                                   Valor a pagar            OPERACIONAL                        —
PCMETAVALOR                 TIPO  VARCHAR2(1)                                    Tipo de meta            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*