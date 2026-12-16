# 📊 Tabela: PCVENDAGIFTCARDECF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDECF | NUMBER(10,0) | Número do pedido do caixa. | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do caixa. | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Número de série da impressora fiscal. | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data da venda. | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCCX | NUMBER(8,0) | Código do operador. | OPERACIONAL | — |
| NUMCOO | NUMBER(8,0) | Número do COO. | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Código do cliente. | OPERACIONAL | — |
| VALOR | NUMBER(16,3) | Valor da venda. | OPERACIONAL | — |
| NUMGIFTCARD | NUMBER(25,0) | Número do cartão giftcard. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda. | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Controle de exportação | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data de exportação. | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(255) | Assinatura da rotina. | OPERACIONAL | — |
| NUMFECHAMENTOMOVCX | NUMBER(10,0) | Numero de fechamento | OPERACIONAL | — |
| DTMOVIMENTOCX | DATE | Data de fechamento | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do RCA da venda | OPERACIONAL | — |
| NUMPEDHUB | VARCHAR2(50) | Identificador do pedido Web | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
