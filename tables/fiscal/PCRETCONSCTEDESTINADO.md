# 📊 Tabela: PCRETCONSCTEDESTINADO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código sequencial da tabela | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| NUMCTE | NUMBER(10,0) | Número do CTe | OPERACIONAL | — |
| CHAVECTE | VARCHAR2(44) | Chave do CTe | OPERACIONAL | — |
| NSU | NUMBER(15,0) | Número do sequencial único | OPERACIONAL | — |
| DATAREQUISICAO | DATE | Data da requisição | OPERACIONAL | — |
| AMBIENTE | VARCHAR2(1) | Ambiente do CTe | OPERACIONAL | — |
| SITUACAOCTE | NUMBER(10,0) | Situação do CTe | OPERACIONAL | — |
| IDLOTE | NUMBER(10,0) | Identificador do lote | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(1000) | Descrição do registro | OPERACIONAL | — |
| XMLRETORNO | CLOB | Xml de retorno da Sefaz | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
