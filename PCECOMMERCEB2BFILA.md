# 📊 Tabela: PCECOMMERCEB2BFILA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial da integração B2B | OPERACIONAL | — |
| TIPOINTEGRACAO | NUMBER(4,0) | Tipo de integração do B2B | OPERACIONAL | — |
| TABELA | VARCHAR2(50) | Tabela a ser enviada para B2B | OPERACIONAL | — |
| ID | VARCHAR2(50) | Chave de pesquisa para localizar o registro | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do registro na fila | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(50) | Observações do registro a ser enviado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
