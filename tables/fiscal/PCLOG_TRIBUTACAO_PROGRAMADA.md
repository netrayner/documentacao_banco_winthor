# 📊 Tabela: PCLOG_TRIBUTACAO_PROGRAMADA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | Identificador do registro | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data de registro do log | OPERACIONAL | — |
| TABELA | VARCHAR2(100) | Tabela de origem do log | OPERACIONAL | — |
| COLUNA1 | VARCHAR2(100) | Coluna referente a chave primária da tabela | OPERACIONAL | — |
| CHAVE1 | VARCHAR2(100) | Valor referente da chave primária da tabela | OPERACIONAL | — |
| COLUNA2 | VARCHAR2(100) | Coluna referente a chave primária da tabela caso seja composta | OPERACIONAL | — |
| CHAVE2 | VARCHAR2(100) | Valor referente da chave primária da tabela caso seja composta | OPERACIONAL | — |
| COLUNA3 | VARCHAR2(100) | Coluna referente a chave primária da tabela caso seja composta | OPERACIONAL | — |
| CHAVE3 | VARCHAR2(100) | Valor referente da chave primária da tabela caso seja composta | OPERACIONAL | — |
| DADOSANTERIORES | CLOB | Dados anteriores que estavam no registro da tabela | OPERACIONAL | — |
| DADOSNOVOS | CLOB | Dados novos que foram imputados no registro da tabela | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
