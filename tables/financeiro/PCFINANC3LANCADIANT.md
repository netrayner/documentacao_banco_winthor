# 📊 Tabela: PCFINANC3LANCADIANT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAREFERENCIA | DATE | Data de referencia dos dados (data)\tData de referencia dos dados (data) | CHAVE PRIMÁRIA (PK) | — |
| DATAGERACAO | DATE | Data de geração dos dados (data/hora)\tData de geração dos dados (data/hora) | OPERACIONAL | — |
| CODROTINAGERACAO | NUMBER(4,0) | Códido da rotina que gerou os dados\tCódido da rotina que gerou os dados | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial do título\tCódigo da filial do título | CHAVE PRIMÁRIA (PK) | — |
| TIPODADO | VARCHAR2(10) | Tipo de dado gerado como na PCFINANC2\tTipo de dado gerado como na PCFINANC2 | CHAVE PRIMÁRIA (PK) | — |
| RECNUM | NUMBER(8,0) | Número de lançamento do título\tNúmero de lançamento do título | CHAVE PRIMÁRIA (PK) | — |
| RECNUMPRINC | NUMBER(8,0) | Número de lançamento principal do título\tNúmero de lançamento principal do título | OPERACIONAL | — |
| DTLANC | DATE | Data de lançamento do título no sistema (data)\tData de lançamento do título no sistema (data) | OPERACIONAL | — |
| CODGRUPO | NUMBER(4,0) | Código do grupo da conta do título\tCódigo do grupo da conta do título | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da conta do título\tCódigo da conta do título | OPERACIONAL | — |
| CODFORNEC | NUMBER(8,0) | Código do parceiro vinculado ao título\tCódigo do parceiro vinculado ao título | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota de entrada vinculada ao título\tNúmero da nota de entrada vinculada ao título | OPERACIONAL | — |
| DUPLIC | VARCHAR2(1) | Número da duplicata (parcela) a pagar\tNúmero da duplicata (parcela) a pagar | OPERACIONAL | — |
| VALOR | NUMBER(24,8) | Valor do título\tValor do título | OPERACIONAL | — |
| DTVENC | DATE | Data de vencimento do título (data)\tData de vencimento do título (data) | OPERACIONAL | — |
| VPAGO | NUMBER(24,8) | Valor que foi pago no título\tValor que foi pago no título | OPERACIONAL | — |
| DTPAGTO | DATE | Data de pagamento do título (data)\tData de pagamento do título (data) | OPERACIONAL | — |
| TIPOPARCEIRO | VARCHAR2(1) | Tipo do parceiro vinculado ao título\tTipo do parceiro vinculado ao título | OPERACIONAL | — |
| DTDESD | DATE | Data de desdobramento do título (data)\tData de desdobramento do título (data) | OPERACIONAL | — |
| ADIANTAMENTO | VARCHAR2(1) | Identifica se lançamento é ou não de adiantamento | OPERACIONAL | — |
| DTESTORNOBAIXA | DATE | Data de estorno de baixa de lançamento | OPERACIONAL | — |
| VLRUTILIZADOADIANTFORNEC | NUMBER(12,2) | Valor que já foi utilizado pelo adiantamento a Fornecedor | OPERACIONAL | — |
| VLVARIACAOCAMBIAL | NUMBER(18,6) | Valor da variação cambial | OPERACIONAL | — |
| CODROTINABAIXA | NUMBER(6,0) | Código da rotina que efetuou a baixa do lançamento | OPERACIONAL | — |
| NUMTRANSADIANTFOR | NUMBER(10,0) | Número de transação de adiantamento de fornecedor | OPERACIONAL | — |
| CODCONTAADIANTFOR | NUMBER(10,0) | Conta definida para lançamentos de adiantamento a fornecedor na rotina 132 | OPERACIONAL | — |
| CODCONTAADIANTFOROUTROS | NUMBER(10,0) | Conta definida para lançamentos de adiantamento a outros fornecedores na rotina 132 | OPERACIONAL | — |
| VALORDEV | NUMBER(24,8) | Valor de devolução da nota do título\tValor de devolução da nota do título | OPERACIONAL | — |
| TXPERM | NUMBER(14,2) | Valor da taxa de juros do título\tValor da taxa de juros do título | OPERACIONAL | — |
| DESCONTOFIN | NUMBER(8,0) | Valor de desconto aplicado ao título\tValor de desconto aplicado ao título | OPERACIONAL | — |
| NUMBORDERO | NUMBER(6,0) | Número de borderô do título\tNúmero de borderô do título | OPERACIONAL | — |
| VPAGOBORDERO | NUMBER(14,2) | Valor pago no borderô\tValor pago no borderô | OPERACIONAL | — |
| INVESTIMENTO | VARCHAR2(1) | Identifica se conta do lançamento é ou não de investimento\tIdentifica se o fornecedor é ou não cadastrado | OPERACIONAL | — |
| CODROTINA | VARCHAR2(40) | Código da rotina que lançou o título | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
