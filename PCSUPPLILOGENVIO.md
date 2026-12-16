# 📊 Tabela: PCSUPPLILOGENVIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(22,0) | Código do cliente | OPERACIONAL | — |
| DTHORAERRO | DATE | Data de gravação do erro | OPERACIONAL | — |
| ERROS | VARCHAR2(4000) | Erros gerados no envio dos arquivos | OPERACIONAL | — |
| ID | NUMBER(22,0) | Chave da tabela | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
