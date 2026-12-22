# 📊 Tabela: PCDADOSGENERICOS

> **Descrição (Oracle):** Tabela p/ grav.de qualquer tipo de informação, colunas em registros

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODREGISTRO | NUMBER(10,0) | Código do registro | CHAVE PRIMÁRIA (PK) | — |
| CODREGISTROPAI | NUMBER(10,0) | Código do registro pai | OPERACIONAL | — |
| DADOSID | VARCHAR2(10) | Identificador dos dados | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| DATA | DATE | Data do registro (período a qual vai pertencer) | OPERACIONAL | — |
| REGISTRO | VARCHAR2(10) | Identificador do registro | OPERACIONAL | — |
| CAMPO | VARCHAR2(30) | Nome do campo | CHAVE PRIMÁRIA (PK) | — |
| TIPOCAMPO | CHAR(1) | Tipo do campo | OPERACIONAL | — |
| VALOR_TEXTO | VARCHAR2(1000) | Valor do campo, se tipo alfanumerico | OPERACIONAL | — |
| VALOR_DATA | DATE | Valor do campo, se tipo data | OPERACIONAL | — |
| VALOR_NUM | NUMBER(20,6) | Valor do campo, se tipo numerico | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
