# 📊 Tabela: PCPEDGERABONIF

### Estrutura de Colunas e Restrições

        Tabela         Coluna Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPEDGERABONIF         NUMPED NUMBER(10,0)  Número do pedido de entrada.    CHAVE PRIMÁRIA (PK)                        —
PCPEDGERABONIF        CODPROD  NUMBER(6,0) Código do produto bonificado.    CHAVE PRIMÁRIA (PK)                        —
PCPEDGERABONIF           QTDE NUMBER(20,6)        Quantidade bonificada.            OPERACIONAL                        —
PCPEDGERABONIF        VLPRECO NUMBER(18,6)  Preço do produto bonificado.            OPERACIONAL                        —
PCPEDGERABONIF CODPRODBONIFIC  NUMBER(6,0)                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*