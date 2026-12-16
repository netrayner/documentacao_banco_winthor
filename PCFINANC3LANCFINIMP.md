# 📊 Tabela: PCFINANC3LANCFINIMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAREFERENCIA | DATE | Data de referencia dos dados (data)\tData de referencia dos dados (data) | CHAVE PRIMÁRIA (PK) | — |
| DATAGERACAO | DATE | Data de geração dos dados (data/hora)\tData de geração dos dados (data/hora) | OPERACIONAL | — |
| CODROTINAGERACAO | NUMBER(4,0) | Códido da rotina que gerou os dados\tCódido da rotina que gerou os dados | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial do título\tCódigo da filial do título | CHAVE PRIMÁRIA (PK) | — |
| TIPODADO | VARCHAR2(10) | Tipo de dado gerado como na PCFINANC2\tTipo de dado gerado como na PCFINANC2 | CHAVE PRIMÁRIA (PK) | — |
| RECNUM | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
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
| DTPAGTO | DATE | Sem descrição | OPERACIONAL | — |
| TIPOPARCEIRO | VARCHAR2(1) | Tipo do parceiro vinculado ao título\tTipo do parceiro vinculado ao título | OPERACIONAL | — |
| DTDESD | DATE | Data de desdobramento do título (data)\tData de desdobramento do título (data) | OPERACIONAL | — |
| VALORDEV | NUMBER(24,8) | Valor de devolução da nota do título\tValor de devolução da nota do título | OPERACIONAL | — |
| TXPERM | NUMBER(14,2) | Valor da taxa de juros do título\tValor da taxa de juros do título | OPERACIONAL | — |
| DESCONTOFIN | NUMBER(8,0) | Valor de desconto aplicado ao título\tValor de desconto aplicado ao título | OPERACIONAL | — |
| NUMBORDERO | NUMBER(6,0) | Número de borderô do título\tNúmero de borderô do título | OPERACIONAL | — |
| VPAGOBORDERO | NUMBER(14,2) | Valor pago no borderô\tValor pago no borderô | OPERACIONAL | — |
| INVESTIMENTO | VARCHAR2(1) | Identifica se conta do lançamento é ou não de investimento\tIdentifica se o fornecedor é ou não cadastrado | OPERACIONAL | — |
| CON_CODCONTEMPREST | NUMBER(10,0) | Conta definida para lançamentos de empréstimos na rotina 132 | OPERACIONAL | — |
| CODCONTAEMPRESTIMONACIONAL | NUMBER(10,0) | Conta definida para lançamentos de empréstimo nacional na rotina 132 | OPERACIONAL | — |
| CODCONTAEMPRESTIMOESTRANGEIRO | NUMBER(10,0) | Conta definida para lançamentos de empréstimo estrangeiro na rotina 132 | OPERACIONAL | — |
| CODROTINA | VARCHAR2(40) | Código da rotina que lançou o título | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
