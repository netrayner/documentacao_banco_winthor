# 📊 Tabela: PCLFREGE360

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODREG | NUMBER(6,0) | Código do Registro.\|Campo do tipo numérico, de tamanho 6, sem casas decimais. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial do relacionamento.\|Campo do tipo caracter, de tamanho 2. | OPERACIONAL | — |
| DATAINI | DATE | Data Inicial do período, conforme rotina.\|Campo do tipo data. | OPERACIONAL | — |
| DATAFIM | DATE | Data Final do período, conforme rotina.\|Campo do tipo data. | OPERACIONAL | — |
| CREDITOENTRADA | NUMBER(15,2) | Valor de crédito por entrada no período.\|Campo do tipo numérico, de tamanho 15, com 2 casas decimais. | OPERACIONAL | — |
| DEBITOSAIDA | NUMBER(15,2) | Valor de débito por saída no período.\|Campo do tipo numérico, de tamanho 15, com 2 casas decimais. | OPERACIONAL | — |
| OUTROSDEBITOS | NUMBER(15,2) | Valor de outros débitos no período.\|Campo do tipo numérico, de tamanho 15, com 2 casas decimais. | OPERACIONAL | — |
| ESTCREDITO | NUMBER(15,2) | Valor do estorno de crédito no período.\|Campo do tipo numérico, de tamanho 15, com 2 casas decimais. | OPERACIONAL | — |
| OUTROSCREDITOS | NUMBER(15,2) | Valor de outros créditos no período.\|Campo do tipo numérico, de tamanho 15, com 2 casas decimais. | OPERACIONAL | — |
| ESTDEBITO | NUMBER(15,2) | Valor do estorno de débito no período.\|Campo do tipo numérico, de tamanho 15, com 2 casas decimais. | OPERACIONAL | — |
| SALDOANT | NUMBER(15,2) | Valor do saldo anterior no período.\|Campo do tipo numérico, de tamanho 15, com 2 casas decimais. | OPERACIONAL | — |
| DEDUCOES | NUMBER(15,2) | Valor de deduções no período.\|Campo do tipo numérico, de tamanho 15, com 2 casas decimais. | OPERACIONAL | — |
| ICMSSTENTRADA | NUMBER(15,2) | Valor de ICMS ST de Entradas no período.\|Campo do tipo numérico, de tamanho 15, com 2 casas decimais. | OPERACIONAL | — |
| ICMSSTSAIDAEST | NUMBER(15,2) | Valor de ICMS ST de Saídas Estaduais no período.\|Campo do tipo numérico, de tamanho 15, com 2 casas decimais. | OPERACIONAL | — |
| DIFALIQICMS | NUMBER(15,2) | Valor de diferença de alíquota no período.\|Campo do tipo numérico, de tamanho 15, com 2 casas decimais. | OPERACIONAL | — |
| ICMSIMPORTACAO | NUMBER(15,2) | Valor de ICMS de importação no período.\|Campo do tipo numérico, de tamanho 15, com 2 casas decimais. | OPERACIONAL | — |
| OUTRASOBRICMS | NUMBER(15,2) | Valor de Outras Obrigações de ICMS no período.\|Campo do tipo numérico, de tamanho 15, com 2 casas decimais. | OPERACIONAL | — |
| ICMSSTSAIDAINTEREST | NUMBER(15,2) | Valor de ICMS ST de Saídas Interestaduais no período.\|Campo do tipo numérico, de tamanho 15, com 2 casas decimais. | OPERACIONAL | — |
| VLAJDEBITOS | NUMBER(15,2) | Valor total dos ajustes a débito decorrentes do documento fiscal. | OPERACIONAL | — |
| VLAJCREDITOS | NUMBER(15,2) | Valor total dos ajustes a crédito decorrentes do documento fiscal. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
