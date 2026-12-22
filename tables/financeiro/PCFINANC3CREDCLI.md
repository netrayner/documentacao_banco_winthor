# 📊 Tabela: PCFINANC3CREDCLI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAREFERENCIA | DATE | Data de referencia dos dados (data) | CHAVE PRIMÁRIA (PK) | — |
| DATAGERACAO | DATE | Data de geração dos dados (data/hora) | OPERACIONAL | — |
| CODROTINAGERACAO | NUMBER(4,0) | Códido da rotina que gerou os dados | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial do título | CHAVE PRIMÁRIA (PK) | — |
| TIPODADO | VARCHAR2(10) | Tipo de dado gerado como na PCFINANC2 | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Código do cliente vinculado ao crédito | OPERACIONAL | — |
| DTDESCONTO | DATE | Data de quitação do crédito do cliente (data) | OPERACIONAL | — |
| DTESTORNO | DATE | Data de estorno do credito de cliente (data) | OPERACIONAL | — |
| VALOR | NUMBER(24,8) | Valor do credito de cliente | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação da venda que gerou o crédito | OPERACIONAL | — |
| NUMTRANSVENDADESC | NUMBER(12,0) | Número de transação da venda que utilizou o crédito | OPERACIONAL | — |
| NUMTRANSENTDEVCLI | NUMBER(10,0) | Número de transação de entrada de devolução que gerou o credito | OPERACIONAL | — |
| NUMLANCBAIXA | NUMBER(8,0) | Número de lançamento de baixa do crédito | OPERACIONAL | — |
| NUMTRANSBAIXA | NUMBER(10,0) | Número de transação de baixa do credito | OPERACIONAL | — |
| NUMLANC | NUMBER(8,0) | Número de lançamento do crédito | OPERACIONAL | — |
| NUMTRANS | NUMBER(10,0) | Número de transação de movimentação do crédito | OPERACIONAL | — |
| NUMCRED | NUMBER(10,0) | Número de identificação do crédito | CHAVE PRIMÁRIA (PK) | — |
| DTVENC | DATE | Data de vencimento do crédito (data) | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Código da rotina que lançou o credito de cliente | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
