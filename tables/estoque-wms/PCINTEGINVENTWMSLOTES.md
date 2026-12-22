# 📊 Tabela: PCINTEGINVENTWMSLOTES

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDENTIFICADOR | VARCHAR2(265) | Identificador | OPERACIONAL | — |
| NUMINVENT | NUMBER(8,0) | Numero inventario | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(20) | Numero do lote | OPERACIONAL | — |
| QTWMS | NUMBER(20,8) | Quantidade no wms | OPERACIONAL | — |
| DTVAL | DATE | Data de validade | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| QTAVARIAWMS | NUMBER(20,6) | Quantidade avariada do lote | OPERACIONAL | — |
| QTBLOQUEADAWMS | NUMBER(20,6) | Quantidade bloqueada do lote | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
