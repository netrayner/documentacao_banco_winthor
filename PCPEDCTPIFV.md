# 📊 Tabela: PCPEDCTPIFV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IMPORTADO | NUMBER(1,0) | 1 - Não importado, 2 - Importado com sucesso, 3 - Rejeição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido | CHAVE PRIMÁRIA (PK) | — |
| JSON_QRCODE | BLOB | JSON do qrCode | OPERACIONAL | — |
| JSON_STATUS | BLOB | JSON do Status | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data da inclusão | CHAVE PRIMÁRIA (PK) | — |
| DTPROCESSAMENTO | DATE | Data de processamento | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(4000) | Armazenará o status de importação ou o motivo de rejeição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
