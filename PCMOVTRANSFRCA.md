# 📊 Tabela: PCMOVTRANSFRCA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODRCAORIGEM | NUMBER(4,0) | Código do RCA de origem | CHAVE PRIMÁRIA (PK) | — |
| CODRCADESTINO | NUMBER(4,0) | Código do RCA de destino | CHAVE PRIMÁRIA (PK) | — |
| DTTRANSFERENCIA | DATE | Data da transferência | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Código do cliente | CHAVE PRIMÁRIA (PK) | — |
| CODROTINA | NUMBER(6,0) | Código da rtoina que realizou | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do funcionário que realizou | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(300) | Observação | OPERACIONAL | — |
| COLUNA | VARCHAR2(30) | Coluna de origem do RCA no cadastro de cliente | CHAVE PRIMÁRIA (PK) | — |
| DTRETORNO | DATE | Indica a data que será feito o retorno automático da transferência de cliente | OPERACIONAL | — |
| EFETUOURETORNO | VARCHAR2(1) | Indica se foi feito o retorno automático dos registros | OPERACIONAL | — |
| DTCANCELTRANSF | DATE | Data que houve o cancelamento da transferência pela rotina 328 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
