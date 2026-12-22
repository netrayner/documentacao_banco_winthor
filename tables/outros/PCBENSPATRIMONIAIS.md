# 📊 Tabela: PCBENSPATRIMONIAIS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| SEQUENCIA | NUMBER(10,0) | Sequência de lançamento patrimonial. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código filial do bem. | OPERACIONAL | — |
| NUMTRANSACAO | NUMBER(10,0) | Número de transação do bem. | OPERACIONAL | — |
| TIPOTRANSACAO | VARCHAR2(2) | Tipo de transação que foi dado entrada. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do bem patrimonial. | OPERACIONAL | — |
| CODRESPONSAVELBEM | NUMBER(8,0) | Código do responsável pelo bem. | OPERACIONAL | — |
| CODLOCALIZACAOBEM | NUMBER(6,0) | Código da localização do bem. | OPERACIONAL | — |
| NUMPATRIMONIO | VARCHAR2(20) | Número do patrimônio do bem. | OPERACIONAL | — |
| VLRATUALBEM | NUMBER(26,6) | Valor atual do bem. | OPERACIONAL | — |
| DATAULTDEPRECIACAO | DATE | Data da última depreciação do bem. | OPERACIONAL | — |
| CONTABILIZABEM | VARCHAR2(1) | Contabiliza bem no módulo contábil. | OPERACIONAL | — |
| DATAENTRADA | DATE | Data de entrada do bem. | OPERACIONAL | — |
| TAXADEPRECIACAO | NUMBER(12,2) | Taxa de depreciação do bem. | OPERACIONAL | — |
| DATABAIXA | DATE | Data da baixa do bem. | OPERACIONAL | — |
| TIPOBAIXA | VARCHAR2(2) | Tipo da baixa do bem. | OPERACIONAL | — |
| VLRDEPRECACUMULADA | NUMBER(22,2) | Valor depreciação acumulada do bem. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota de entrada do bem. | OPERACIONAL | — |
| DESCCOMPLEMENTAR | VARCHAR2(1500) | Descrição complementar para entrada do bem. | OPERACIONAL | — |
| VLCORRIGIDO | NUMBER(26,6) | Valor de ST da nota fiscal | OPERACIONAL | — |
| VLRDEPRECACUMULADACORRIGIDO | NUMBER(22,2) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da Transação | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor | OPERACIONAL | — |
| DTTERMINOCIAP | DATE | Data de término do CIAP | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento | OPERACIONAL | — |
| TAXADEPRECIACAOCORRIGIDO | NUMBER(10,2) | Taxa de Depreciação do Valor Corrigido | OPERACIONAL | — |
| TAXADEPRECIACAOATRIBUIDO | NUMBER(10,2) | Taxa de Depreciação do Valor Atribuído | OPERACIONAL | — |
| VLBEMATRIBUIDO | NUMBER(26,6) | Valor do Bem Atribuído | OPERACIONAL | — |
| VLRDEPRECACUMULADAATRIBUIDO | NUMBER(22,2) | Valor Depreciação Acumulada Atribuído | OPERACIONAL | — |
| VLRBEMRESIDUAL | NUMBER(22,2) | Valor residual do bem para a depreciação do valor do bem | OPERACIONAL | — |
| VLCORRIGIDORES | NUMBER(22,2) | Valor residual do bem para a depreciação do valor corrigido | OPERACIONAL | — |
| VLRATRIBUIDORES | NUMBER(22,2) | Valor residual do bem para a depreciação do valor atribuído | OPERACIONAL | — |
| VLRADEPRECBEM | NUMBER(22,2) | Valor a depreciar do valor do bem | OPERACIONAL | — |
| VLRADEPRECCORRIGIDO | NUMBER(22,2) | Valor a depreciar do valor corrigido | OPERACIONAL | — |
| VLRADEPRECATRIBUIDO | NUMBER(22,2) | Valor a depreciar do valor atribuído | OPERACIONAL | — |
| DTINIDEPRECIACAO | DATE | Data de início da depreciação | OPERACIONAL | — |
| CODPRODIMOPRI | NUMBER(6,0) | Código de produto do bem imobilizado principal. | OPERACIONAL | — |
| DESCONSIDERARLEASING | VARCHAR2(1) | desconsiderar bens de imobilizado em leasing S-SIM N-NÃO | OPERACIONAL | — |
| TIPOBAIXAANT | VARCHAR2(2) | Tipo de baixa anterior | OPERACIONAL | — |
| DATABAIXAANT | DATE | Data de baixa anterior | OPERACIONAL | — |
| ITEMDUPLICADO | VARCHAR2(1) | Indica se o produto recebeu duas ou mais entradas em uma mesma transação, ao preencher este campo o campo CODPRODSEQ deve conter o seu sub identificador sequencial. | OPERACIONAL | — |
| CODPRODSEQ | VARCHAR2(17) | Esta coluna diferencia um produto que recebeu mais de uma entrada em uma mesma transação, quando esse campo estiver preenchido o  ITEMDUPLICADO deve estar com o valor S | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
