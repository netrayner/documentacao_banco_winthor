# 📊 Tabela: PCORIGEMDESC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido no Winthor | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Origem do pedido, se 'T' Telemarketing, se  'F' Força de vendas, se 'W' Web, etc. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código de barras auxiliar | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Sequência de inserção | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Preço de tabela encontrado e utilizado  como base para validação de preço | OPERACIONAL | — |
| PEMBALAGEM | VARCHAR2(1) | Se o preço do produto é por embalagem "S"    ou pela 201 "N" | OPERACIONAL | — |
| PERDESC | NUMBER(18,6) | Percentual de desconto aplicado no item | OPERACIONAL | — |
| PERCBASERCA | NUMBER(18,6) | Percentual de desconto aplicado no Flex  do RCA | OPERACIONAL | — |
| PERCDESCPCATIVI | NUMBER(5,2) | Percentual de desconto aplicado por Ramo  de Atividade | OPERACIONAL | — |
| PERTXFIM | NUMBER(8,4) | Se o preço sofreu alteração de taxa do  plano de pagamento | OPERACIONAL | — |
| PERACRESPF | NUMBER(8,4) | Percentual de acréscimo Pessoa Física /  Jurídica Isenta aplicado ao preço de  tabela | OPERACIONAL | — |
| TIPODESC | VARCHAR2(1) | Se o tipo de desconto é Automático "A" ou Flexível "F" | OPERACIONAL | — |
| PRECOFIXO | VARCHAR2(1) | Indica se o ptabela gravado é preço fixo | OPERACIONAL | — |
| CODROTINADESC | VARCHAR2(4) | Rotina utilizada para lançamento da  política de desconto | OPERACIONAL | — |
| CODPOLITICADESC | NUMBER(10,0) | Código do registro da política de desconto  validado | OPERACIONAL | — |
| CODROTINABASERCA | VARCHAR2(4) | Rotina utilizada para validar o preço base   de venda para movimentação do Flex do RCA | OPERACIONAL | — |
| CODPOLITICABASERCA | NUMBER(10,0) | Código do registro da política de desconto  validado para movimentação do Flex do RCA | OPERACIONAL | — |
| BASEDEBCREDRCA | VARCHAR2(1) | Indica se o percentual de desconto é  descontado ou não do saldo Flex do RCA | OPERACIONAL | — |
| CREDITASOBREPOLITICABASERCA | VARCHAR2(1) | Indica se a diferença do preço de tabela e o preço com o desconto é creditado no  Flex do RCA | OPERACIONAL | — |
| PRIORITARIA | VARCHAR2(1) | Indica se a política de desconto validado estava ou não parametrizada como Prioritária | OPERACIONAL | — |
| PRIORITARIAGERAL | VARCHAR2(1) | Indica se a política de desconto validado estava ou não parametrizada como Prioritária Geral | OPERACIONAL | — |
| ALTERAPTABELA | VARCHAR2(1) | Indica se a política de desconto altera o  preço de tabela | OPERACIONAL | — |
| VALIDARPOLITICASDESCCLIBLOQ | VARCHAR2(1) | Indica se o parâmetro 2618 da rotina 132  estava marcado "S" ou "N" | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data em que o registro foi inserido na   tabela | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
