# 📊 Tabela: PCECOMMERCEB2B

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| MATRICULA | NUMBER(10,0) | Matricula do usuário do irá gravar como emitente do pedido de venda. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo da filial | CHAVE PRIMÁRIA (PK) | — |
| TIPOINTEGRACAO | NUMBER(4,0) | Tipo de integração | CHAVE PRIMÁRIA (PK) | — |
| NUMREGIAO | NUMBER(4,0) | Numero da regiao para tabela de preço | OPERACIONAL | — |
| NUMTABELA_AVISTA | NUMBER(1,0) | Coluna da tabela de preço a ser utilizada com plano de pagto a vista | OPERACIONAL | — |
| NUMTABELA_07DIAS | NUMBER(1,0) | Coluna da tabela de preço a ser utilizada com plano de pagamento com prazo de 7 dias. | OPERACIONAL | — |
| NUMTABELA_14DIAS | NUMBER(1,0) | Coluna da tabela de preço a ser utilizada com plano de pagamento com prazo de 14 dias. | OPERACIONAL | — |
| NUMTABELA_21DIAS | NUMBER(1,0) | Coluna da tabela de preço a ser utilizada com plano de pagamento com prazo de 21 dias. | OPERACIONAL | — |
| NUMTABELA_28DIAS | NUMBER(1,0) | Coluna da tabela de preço a ser utilizada com plano de pagamento com prazo de 28 dias. | OPERACIONAL | — |
| NUMTABELA_CARTAO | NUMBER(1,0) | Coluna da tabela de preço a ser utilizada quando a forma de pagamento for cartão | OPERACIONAL | — |
| NUMDIASESTOQUE | NUMBER(4,0) | Dias de estoque | OPERACIONAL | — |
| PRCESTOQUE | NUMBER(12,4) | Percentual de estoque a ser considerado para e-commerce | OPERACIONAL | — |
| PRODUTO_DISTRIB | VARCHAR2(1) | Se o produto é de distribuição | OPERACIONAL | — |
| CODDISTRIB | VARCHAR2(4) | Código da distribuição do produto | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Codigo do RCA a ser utilizado na integraçào do B2B | OPERACIONAL | — |
| CODPLPAG_AVISTA | NUMBER(12,4) | Codigo do plano de pagamento a vista | OPERACIONAL | — |
| CODPLPAG_07DIAS | NUMBER(6,0) | Código do plano de pagamento 7 dias | OPERACIONAL | — |
| CODPLPAG_14DIAS | NUMBER(6,0) | Código do plano de pagamento 14 dias | OPERACIONAL | — |
| CODPLPAG_21DIAS | NUMBER(6,0) | Código do plano de pagamento 21 dias | OPERACIONAL | — |
| CODPLPAG_28DIAS | NUMBER(6,0) | Código do plano de pagamento 28 dias | OPERACIONAL | — |
| CODPLPAG_CARTAO | NUMBER(6,0) | Código do plano de pagamento para cartão | OPERACIONAL | — |
| CODPLPAG_TROCA | NUMBER(6,0) | Código do palno de pagamento para troca | OPERACIONAL | — |
| CODCOB_AVISTA | VARCHAR2(4) | Código de cobrança para venda a vista | OPERACIONAL | — |
| CODCOB_07DIAS | VARCHAR2(4) | Código de cobrança para venda 7 dias | OPERACIONAL | — |
| CODCOB_14DIAS | VARCHAR2(4) | Código de cobrança para venda 14 dias | OPERACIONAL | — |
| CODCOB_21DIAS | VARCHAR2(4) | Código de cobrança para venda 21 dias | OPERACIONAL | — |
| CODCOB_28DIAS | VARCHAR2(4) | Código de cobrança para venda 28 dias | OPERACIONAL | — |
| CODCOB_CARTAO | VARCHAR2(4) | Código de cobrança para venda com cartão | OPERACIONAL | — |
| CODCOB_TROCA | VARCHAR2(4) | Código de cobrança para troca | OPERACIONAL | — |
| CODPLPAG_BONIFICACAO | NUMBER(6,0) | Código do plano de pagamento para Bonificação | OPERACIONAL | — |
| CODCOB_BONIFICACAO | VARCHAR2(4) | Código de cobrança para bonificação | OPERACIONAL | — |
| CODATIVI | NUMBER(4,0) | Código do ramos de atividade padrão para B2B | OPERACIONAL | — |
| CODCONTABCLIENTE | VARCHAR2(12) | Código da conta contábil padrão | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Código da praça padrão para B2B | OPERACIONAL | — |
| INTERMEDIADOR | VARCHAR2(60) | Descrição Intermediador | OPERACIONAL | — |
| CNPJ_INTERMEDIADOR | NUMBER(14,0) | CNPJ Intermediador | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
