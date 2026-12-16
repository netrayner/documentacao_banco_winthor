# 📊 Tabela: PCFINANC3VERBAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAREFERENCIA | DATE | Data de referencia dos dados (data) | CHAVE PRIMÁRIA (PK) | — |
| DATAGERACAO | DATE | Data de geração dos dados (data/hora) | OPERACIONAL | — |
| CODROTINAGERACAO | NUMBER(4,0) | Códido da rotina que gerou os dados | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial do título | CHAVE PRIMÁRIA (PK) | — |
| TIPODADO | VARCHAR2(10) | Tipo de dado gerado como na PCFINANC2 | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(10,0) | Código do fornecedor vinculado a verba | CHAVE PRIMÁRIA (PK) | — |
| CODFORNECPRINC | NUMBER(10,0) | Código do fornecedor principal vinculado a verba | OPERACIONAL | — |
| DTEMISSAO | DATE | Data de emissão da verba (data) | OPERACIONAL | — |
| DTVENC | DATE | Data de vencimento da verba (data) | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo do lançamento de verba (debito ou credito) | OPERACIONAL | — |
| VALOR | NUMBER(24,8) | Valor da verba | OPERACIONAL | — |
| NUMVERBA | NUMBER(10,0) | Número da verba | CHAVE PRIMÁRIA (PK) | — |
| CODROTINA | NUMBER(6,0) | Código da rotina que lançou a verba | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Numero de transação de entrada da verba | OPERACIONAL | — |
| NUMTRANSCRFOR | NUMBER(10,0) | Numero de transação de movimentação da verba | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
