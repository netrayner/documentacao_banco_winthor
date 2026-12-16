# 📊 Tabela: PCVARIAVEISBOLEPIX

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Chave primária | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(15) | Nome da variável | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(50) | Descrição da variável | OPERACIONAL | — |
| CONSULTA | BLOB | Campo Consulta | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status da variável, sendo V para válido e I para inválido. | OPERACIONAL | — |
| SCRIPTSQL | CLOB | Armazenar o script da consulta | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
