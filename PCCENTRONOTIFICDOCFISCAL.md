# 📊 Tabela: PCCENTRONOTIFICDOCFISCAL

> **Descrição (Oracle):** Central de notificações do DocFiscal

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODNOTIFICACAO | NUMBER(10,0) | Sequencial do registro na tabela | CHAVE PRIMÁRIA (PK) | — |
| TIPONOTIFICACAO | VARCHAR2(8) | Identificador do tipo da notificação (warning(amarelo), danger=(vermelho), success(verde), info(azul)) | OPERACIONAL | — |
| NOTIFICACAO | VARCHAR2(1000) | Texto da notificação | OPERACIONAL | — |
| TEXTOADICIONAL | CLOB | Texto adicional a notificação | OPERACIONAL | — |
| VISUALIZADO | VARCHAR2(1) | Marca a mensagem como visualizada | OPERACIONAL | — |
| DATANOTIFICACAO | DATE | Data da notificação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
