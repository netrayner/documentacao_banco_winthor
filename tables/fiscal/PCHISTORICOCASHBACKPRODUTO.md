# 📊 Tabela: PCHISTORICOCASHBACKPRODUTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMDOCTOPDV | VARCHAR2(11) | Numero de identificação de venda do PDV Supermercados | CHAVE PRIMÁRIA (PK) | — |
| CODEMPRESAPDV | NUMBER(3,0) | Numero da filial que realizou a venda no PDV Supermercados | CHAVE PRIMÁRIA (PK) | — |
| CODCHECKOUTPDV | NUMBER(3,0) | Numero do caixa que realizou a venda no PDV Supermercado | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Codigo do produto que originou cashback | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Código do cliente que originou cashback | CHAVE PRIMÁRIA (PK) | — |
| VALORCASHBACK | NUMBER(12,2) | Valor do cahsback gerado | OPERACIONAL | — |
| VALORCONSUMIDO | NUMBER(12,2) | Valor consumido no ato da venda | OPERACIONAL | — |
| VALORCANCELADO | NUMBER(12,2) | Valor cancelado na venda ou em devolução posterior | OPERACIONAL | — |
| NUMDOCTOPDVBAIXA | NUMBER(11,0) | Numero de identificação de venda do PDV Supermercados que consumiu o cashback | OPERACIONAL | — |
| CODEMPRESAPDVBAIXA | NUMBER(3,0) | Numero da filial que utilizou o cashback no PDV Supermercados | OPERACIONAL | — |
| CODCHECKOUTPDVBAIXA | NUMBER(3,0) | Numero do caixa que utilizou cashback no PDV Supermercado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
