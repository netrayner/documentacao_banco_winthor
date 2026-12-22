# 📊 Tabela: PCLOTELOJA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| NUMLOTE | VARCHAR2(15) | Número do lote | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(22,6) | Quantidade | OPERACIONAL | — |
| DTULMOVSAI | DATE | Data da última movimentação de saída | OPERACIONAL | — |
| DTULMOVENT | DATE | Data da última movimentação de entrada | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade | OPERACIONAL | — |
| QTBLOQUEADA | NUMBER(22,6) | Quantidade bloqueada | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da transação de entrada | OPERACIONAL | — |
| CODAGREGACAO | VARCHAR2(20) | Responsavel por armazenar o código de agregação | OPERACIONAL | — |
| DTFABRICACAO | DATE | Data de fabricação do lote | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
