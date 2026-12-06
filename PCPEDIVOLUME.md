# 📊 Tabela: PCPEDIVOLUME

### Estrutura de Colunas e Restrições

      Tabela        Coluna Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPEDIVOLUME        NUMPED NUMBER(10,0)                        Numero do pedido            OPERACIONAL                        —
PCPEDIVOLUME        VOLUME  NUMBER(4,0)                          Volume montado            OPERACIONAL                        —
PCPEDIVOLUME       NUMNOTA NUMBER(10,0)      Numero da nota referente ao volume            OPERACIONAL                        —
PCPEDIVOLUME NUMTRANSVENDA NUMBER(10,0) Numero da transação referente ao volume            OPERACIONAL                        —
PCPEDIVOLUME   VOLUMECAIXA VARCHAR2(14)                 Volume da caixa montada            OPERACIONAL                        —
PCPEDIVOLUME      AGRUPADO  VARCHAR2(1)      Determina se o Volume foi agrupado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*