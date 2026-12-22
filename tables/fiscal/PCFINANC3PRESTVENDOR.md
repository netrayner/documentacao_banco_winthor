# 📊 Tabela: PCFINANC3PRESTVENDOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAREFERENCIA | DATE | Data de referencia dos dados (data) | CHAVE PRIMÁRIA (PK) | — |
| DATAGERACAO | DATE | Data de geração dos dados (data/hora)\tData de geração dos dados (data/hora) | OPERACIONAL | — |
| CODROTINAGERACAO | NUMBER(4,0) | Códido da rotina que gerou os dados\tCódido da rotina que gerou os dados | CHAVE PRIMÁRIA (PK) | — |
| TIPODADO | VARCHAR2(10) | Tipo de dado gerado como na PCFINANC2\tTipo de dado gerado como na PCFINANC2 | CHAVE PRIMÁRIA (PK) | — |
| CODROTINA | NUMBER(4,0) | Código da rotina que lançou o título\tCódigo da rotina que lançou o título | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial do título\tCódigo da filial do título | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação de venda do título\tNúmero de transação de venda do título | CHAVE PRIMÁRIA (PK) | — |
| DUPLIC | NUMBER(10,0) | Número da nota de venda do título\tNúmero da nota de venda do título | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Prestação (parcela) do título\tPrestação (parcela) do título | CHAVE PRIMÁRIA (PK) | — |
| VALOR | NUMBER(24,8) | Valor do título\tValor do título | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código da cobrança do título\tCódigo da cobrança do título | OPERACIONAL | — |
| DTVENC | DATE | Data de venciamento do título (data)\tData de venciamento do título (data) | OPERACIONAL | — |
| DTPAG | DATE | Data de pagamento do título (data)\tData de pagamento do título (data) | OPERACIONAL | — |
| VPAGO | NUMBER(24,8) | Valor que foi pago no título\tValor que foi pago no título | OPERACIONAL | — |
| TXPERM | NUMBER(10,2) | Valor da taxa de juros do título\tValor da taxa de juros do título | OPERACIONAL | — |
| DTEMISSAO | DATE | Data de emissão do título (data)\tData de emissão do título (data) | OPERACIONAL | — |
| VALORDESC | NUMBER(24,8) | Valor de desconto aplicado no título\tValor de desconto aplicado no título | OPERACIONAL | — |
| DTDESD | DATE | Data de desdobramento do título (data)\tData de desdobramento do título (data) | OPERACIONAL | — |
| DTBAIXA | DATE | Data de baixa do título (data)\tData de baixa do título (data) | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento do título (data)\tData de cancelamento do título (data) | OPERACIONAL | — |
| DTFECHA | DATE | Data de fechamento do título (data)\tData de fechamento do título (data) | OPERACIONAL | — |
| NUMTRANS | NUMBER(8,0) | Número de transação de movimentação\tNúmero de transação de movimentação | OPERACIONAL | — |
| DTDEVOL | DATE | Data de devolução da nota do título (data)\tData de devolução da nota do título (data) | OPERACIONAL | — |
| VLDEVOL | NUMBER(24,8) | Valor de devolução da nota do título\tValor de devolução da nota do título | OPERACIONAL | — |
| DTESTORNO | DATE | Data de estorno de pagamento do título (data)\tData de estorno de pagamento do título (data) | OPERACIONAL | — |
| VALORMULTA | NUMBER(24,8) | Valor de multa aplicada no título\tValor de multa aplicada no título | OPERACIONAL | — |
| NUMTRANSVENDOR | NUMBER(8,0) | Número de transação de negociação/vendor | CHAVE PRIMÁRIA (PK) | — |
| DTFECHAVENDOR | DATE | Data de fechamento de negociação/vendor | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
