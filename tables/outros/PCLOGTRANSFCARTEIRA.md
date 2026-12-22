# 📊 Tabela: PCLOGTRANSFCARTEIRA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTRANSFERENCIA | NUMBER(6,0) | Código da transação de transferência | CHAVE PRIMÁRIA (PK) | — |
| CODUSURANTERIOR | NUMBER(4,0) | Código do RCA antigo | CHAVE PRIMÁRIA (PK) | — |
| CODUSURATUAL | NUMBER(4,0) | Código do RCA atual | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente a transferido | OPERACIONAL | — |
| MOTIVO | VARCHAR2(200) | Motivo da transferência | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão no log, data de transferência | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que realizou a transferência | OPERACIONAL | — |
| DTESTORNO | DATE | Data de estorno da transferência | OPERACIONAL | — |
| CODUSUARIOEST | NUMBER(8,0) | Código do usuário que realizou o estorno da transferência | OPERACIONAL | — |
| ORIGEMTRANSF | VARCHAR2(1) | Guarda a origem da transferencia | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
