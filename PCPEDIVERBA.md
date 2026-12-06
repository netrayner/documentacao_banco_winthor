# 📊 Tabela: PCPEDIVERBA

### Estrutura de Colunas e Restrições

     Tabela       Coluna Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPEDIVERBA       NUMPED NUMBER(10,0)                         Número do pedido    CHAVE PRIMÁRIA (PK)                        —
PCPEDIVERBA      CODPROD  NUMBER(6,0)    Código do produto que recebeu rebaixa    CHAVE PRIMÁRIA (PK)                        —
PCPEDIVERBA       NUMSEQ NUMBER(20,0)            Número sequencial de inserção    CHAVE PRIMÁRIA (PK)                        —
PCPEDIVERBA     NUMVERBA  NUMBER(6,0)                 Número da verba aplicada    CHAVE PRIMÁRIA (PK)                        —
PCPEDIVERBA VLREBAIXACMV NUMBER(18,6) Valor da rebaixa de CMV aplicada no item            OPERACIONAL                        —
PCPEDIVERBA         DATA         DATE             Data da aplicação da rebaixa            OPERACIONAL                        —
PCPEDIVERBA     DTCANCEL         DATE      Data de cancelamento do pedido/item            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*