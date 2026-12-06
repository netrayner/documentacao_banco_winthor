# 📊 Tabela: PCINDICEMULTIPLICADOR

### Estrutura de Colunas e Restrições

               Tabela     Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINDICEMULTIPLICADOR     CODIGO  NUMBER(6,0)                            CODIGO    CHAVE PRIMÁRIA (PK)                        —
PCINDICEMULTIPLICADOR  DESCRICAO VARCHAR2(40)                         DESCRICAO            OPERACIONAL                        —
PCINDICEMULTIPLICADOR     INDICE  NUMBER(4,2)                            INDICE            OPERACIONAL                        —
PCINDICEMULTIPLICADOR      VALOR NUMBER(18,6)                             VALOR            OPERACIONAL                        —
PCINDICEMULTIPLICADOR TIPOINDICE  VARCHAR2(1)                    TIPO DO INDICE            OPERACIONAL                        —
PCINDICEMULTIPLICADOR   VALORMIN  NUMBER(6,0) Valor Mínimo Indice Multiplicador            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*