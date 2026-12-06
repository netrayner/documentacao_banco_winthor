# 📊 Tabela: PCPESQATENDIMENTOBAIRROPDV

### Estrutura de Colunas e Restrições

                    Tabela    Coluna  Tipo/Tamanho   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPESQATENDIMENTOBAIRROPDV CODFILIAL   VARCHAR2(2)         Código filial            OPERACIONAL                        —
PCPESQATENDIMENTOBAIRROPDV CODBAIRRO   NUMBER(6,0)         Código bairro            OPERACIONAL                        —
PCPESQATENDIMENTOBAIRROPDV NUMPEDECF  NUMBER(10,0)  Número do pedido ECF            OPERACIONAL                        —
PCPESQATENDIMENTOBAIRROPDV CODOPERCX   NUMBER(8,0) Código operador caixa            OPERACIONAL                        —
PCPESQATENDIMENTOBAIRROPDV      DATA          DATE                  Data            OPERACIONAL                        —
PCPESQATENDIMENTOBAIRROPDV    BAIRRO VARCHAR2(150)                Bairro            OPERACIONAL                        —
PCPESQATENDIMENTOBAIRROPDV  NUMCAIXA   NUMBER(4,0)       Número do caixa            OPERACIONAL                        —
PCPESQATENDIMENTOBAIRROPDV EXPORTADO   VARCHAR2(1)                   Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*