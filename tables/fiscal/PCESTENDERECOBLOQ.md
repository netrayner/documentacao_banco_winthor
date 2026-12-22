# 📊 Tabela: PCESTENDERECOBLOQ

> **Descrição (Oracle):** Tabela que Armazena Estoque de Eendereço Bloqueado

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | NUMBER(5,0) | CÓDIGO DA ROTINA DE INSERT | OPERACIONAL | — |
| DATA | DATE | DATA E HORA DE ENTRADA DE INSERT DO REGISTRO | OPERACIONAL | — |
| DATAALT | DATE | DATA E HORA DE ALTERAÇÃO DO REGISTRO | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | CÓDIGO DO PRODUTO | OPERACIONAL | — |
| CODENDERECO | NUMBER(8,0) | CÓDIGO DO ENDEREÇO | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(20) | NÚMERO DO LOTE | OPERACIONAL | — |
| NUMOS | NUMBER(10,0) | NÚMERO DA ORDEM DE SERVIÇO | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | CÓDIGO DA FILIAL DE ESTOQUE | OPERACIONAL | — |
| QT | NUMBER(20,8) | QUANTIDADE | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | MT PARA MOVIMENTAÇÃO EM TRÂSITO, E B PARA BLOQUEIO SIMPLES | OPERACIONAL | — |
| DTVAL | DATE | Data de validade do endereço bloqueado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
