# 📊 Tabela: PCINTEGRACAOINVENTWMS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDENTIFICADOR | VARCHAR2(265) | Identificador | OPERACIONAL | — |
| NUMINVENT | NUMBER(8,0) | Numero inventario Winthor | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código de produto | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(20) | Numero do lote | OPERACIONAL | — |
| QTWMS | NUMBER(22,8) | Quantidade total do produto no wms | OPERACIONAL | — |
| DTVAL | DATE | Data de validade | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| QTAVARIAWMS | NUMBER(20,6) | Quantidade avariada no wms | OPERACIONAL | — |
| QTBLOQUEADAWMS | NUMBER(20,6) | Quantidade bloqueada no wms | OPERACIONAL | — |
| DTINTEGRACAO | DATE | Data de integração | OPERACIONAL | — |
| DTATUALIZACAO | DATE | Data de atualização do inventario | OPERACIONAL | — |
| ATUALIZARITEM | VARCHAR2(1) | Informa se o item foi atualizado no Winthor | OPERACIONAL | — |
| STATUSATUALIZACAO | VARCHAR2(60) | Status da atualização do item | OPERACIONAL | — |
| CUSTO | NUMBER(18,6) | Custo do Produto na atualização | OPERACIONAL | — |
| QTWINTHOR | NUMBER(22,8) | Quantidade no Winthor na atualização | OPERACIONAL | — |
| QTDISPWINTHOR | NUMBER(22,8) | Quantidade disponível no winthor na atualização | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
