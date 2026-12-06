# 📊 Tabela: PCINTEGINVENTWMSLOTES

### Estrutura de Colunas e Restrições

               Tabela         Coluna  Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGINVENTWMSLOTES  IDENTIFICADOR VARCHAR2(265)                Identificador            OPERACIONAL                        —
PCINTEGINVENTWMSLOTES      NUMINVENT   NUMBER(8,0)            Numero inventario            OPERACIONAL                        —
PCINTEGINVENTWMSLOTES        CODPROD   NUMBER(6,0)            Código do produto            OPERACIONAL                        —
PCINTEGINVENTWMSLOTES        NUMLOTE  VARCHAR2(20)               Numero do lote            OPERACIONAL                        —
PCINTEGINVENTWMSLOTES          QTWMS  NUMBER(20,8)            Quantidade no wms            OPERACIONAL                        —
PCINTEGINVENTWMSLOTES          DTVAL          DATE             Data de validade            OPERACIONAL                        —
PCINTEGINVENTWMSLOTES      CODFILIAL   VARCHAR2(2)             Código da filial            OPERACIONAL                        —
PCINTEGINVENTWMSLOTES    QTAVARIAWMS  NUMBER(20,6)  Quantidade avariada do lote            OPERACIONAL                        —
PCINTEGINVENTWMSLOTES QTBLOQUEADAWMS  NUMBER(20,6) Quantidade bloqueada do lote            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*