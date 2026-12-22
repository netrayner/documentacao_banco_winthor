# 📊 Tabela: PCORIGEMPRECOECF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| EXPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Campo para armazenar o número do pedido ao qual os dados da origem de preço se referem. | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCCX | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXA | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Campo para armazenar o código do produto da origem de preço. | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Campo para armazenar o número da seqüência do produto no pedido. | CHAVE PRIMÁRIA (PK) | — |
| TIPOBROKER | VARCHAR2(3) | Campo para armazenar o tipo de Broker utilizado: Padrão ou Mabel. | OPERACIONAL | — |
| USATRIBUTPORUF | VARCHAR2(1) | Campo para indicar se o produto usa ou não tributação por estado. | OPERACIONAL | — |
| ORIGEMPRECO | VARCHAR2(3) | Campo para armazenar o código da origem do preço de tabela. Valores possíveis são: 1, 2, 3, 4, 5, 6, 7, 8, 9 e 10. | OPERACIONAL | — |
| COLUNAPRECO | NUMBER(2,0) | Campo para armazenar o número da coluna de preço utilizada. | OPERACIONAL | — |
| TIPOFRETE | VARCHAR2(2) | Campo para armazenar o tipo de frete aplicado no preço de venda. Valores possíveis: 1-Abate frete no balcão e 2-Abate frete FOB. | OPERACIONAL | — |
| PERCFRETE | NUMBER(8,4) | Campo para armazenar o percentual de frete aplicado no preço de venda. | OPERACIONAL | — |
| CODAUTORIZACAO | NUMBER(10,0) | Campo para armazenar o código da autorização utilizado. | OPERACIONAL | — |
| PERCDESCAUTOR | NUMBER(18,6) | Campo para armazenar o percentual de desconto da autorização. | OPERACIONAL | — |
| PERCACRESCPF | NUMBER(8,4) | Campo para armazenar o percentual de acréscimo ao preço de venda caso o cliente seja pessoa física. | OPERACIONAL | — |
| PERCRAMOATIV | NUMBER(8,4) | Campo para armazenar o percentual de acréscimo aplicado no preço de venda, registrado no ramo de atividade do cliente. | OPERACIONAL | — |
| TIPODESCFLEX | VARCHAR2(3) | Campo para armazenar o tipo de desconto flexível aplicado no preço de venda. Valores possíveis: 1, 2, 3 e 4. | OPERACIONAL | — |
| CODDESCFLEX | NUMBER(8,0) | Campo para armazenar o código da política de desconto flexível utilizada. | OPERACIONAL | — |
| CODDESCVOLUME | NUMBER(8,0) | Campo para armazenar o código da política de desconto automático por volume. | OPERACIONAL | — |
| PERCDESCVOLUME | NUMBER(8,4) | Campo para armazenar o percentual de desconto automático por volume. | OPERACIONAL | — |
| CODDESCPTABELA | NUMBER(8,0) | Campo para armazenar o código da política de desconto que influenciou o preço de tabela. | OPERACIONAL | — |
| CODDESCVOLPTABELA | NUMBER(8,0) | Campo para armazenar o código da política de desconto por volume que influenciou o preço de tabela. | OPERACIONAL | — |
| PERCDESCPTABELA | NUMBER(8,4) | Campo para armazenar o percentual de desconto que influencia sobre o preço de tabela. | OPERACIONAL | — |
| PERCDESCFLEX | NUMBER(8,4) | Campo para armazenar o percentual de desconto flexível utilizado. | OPERACIONAL | — |
| CODPRECOFIXO | NUMBER(6,0) | Campo para armazenar o código da política de preço fixo utilizado. | OPERACIONAL | — |
| FATORPRECO | NUMBER(18,6) | Campo para armazenar o fator de preço por embalagem utilizado sobre o preço de tabela normal. | OPERACIONAL | — |
| PORIGINAL | NUMBER(18,6) | Campo para armazenar o preço original do produto. | OPERACIONAL | — |
| DTINICIOAUTOR | DATE | Campo para armazenar a data inicial da autorização. | OPERACIONAL | — |
| DTFIMAUTOR | DATE | Campo para armazenar a data final da autorização. | OPERACIONAL | — |
| DTINICIODESCFLEX | DATE | Campo para armazenar a data inicial do desconto flexível. | OPERACIONAL | — |
| DTFIMDESCFLEX | DATE | Campo para armazenar a data final do desconto Flexível. | OPERACIONAL | — |
| DTINICIODESCVOLUME | DATE | Campo para armazenar a data inicial do desconto automático por volume. | OPERACIONAL | — |
| DTFIMDESCVOLUME | DATE | Campo para armazenar a data final do desconto automático por volume. | OPERACIONAL | — |
| DTINICIODESCPTABELA | DATE | Campo para armazenar a data inicial da política de preço de influenciou no preço de tabela. | OPERACIONAL | — |
| DTFIMDESCPTABELA | DATE | Campo para armazenar a data final da política de preço de influenciou no preço de tabela. | OPERACIONAL | — |
| DTINICIOOFERTA | DATE | Campo para armazenar a data inicial do preço de oferta. | OPERACIONAL | — |
| DTFIMOFERTA | DATE | Campo para armazenar a data final do preço de oferta. | OPERACIONAL | — |
| PERCPLPAG | NUMBER(8,4) | Campo para armazenar o percentual de acréscimo para os planos de pagamento. | OPERACIONAL | — |
| PERCACRESCBALCAO | NUMBER(8,4) | Campo para armazenar o percentual de acréscimo das vendas balcão. | OPERACIONAL | — |
| QTMINATACADO | NUMBER(18,6) | Campo para armazenar a quantidade mínima para aplicação do preço de varejo ou de atacado. | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Campo para armazenar o valor da substituição tributária aplicado ao preço de venda. | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Campo para armazenar o valor do ipi tributária aplicado ao preço de venda. | OPERACIONAL | — |
| VLSUFRAMA | NUMBER(18,6) | Campo para armazenar o valor do suframa aplicado ao preço de venda. | OPERACIONAL | — |
| VLDESCICMS | NUMBER(18,6) | Campo para armazenar o valor do desconto de icms aplicado ao preço de venda. | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Indica a origem do pedido de venda. | OPERACIONAL | — |
| INICIOINTERVALO | NUMBER(18,6) | Indica a qtde inicial. | OPERACIONAL | — |
| FIMINTERVALO | NUMBER(18,6) | Indica a qtde Final. | OPERACIONAL | — |
| DATA | DATE | Indica a data da inclusão do Item. | OPERACIONAL | — |
| CODEMITENTE | NUMBER(8,0) | Indica o funcionário que incluiu o item. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial de venda. | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Indica o código da filial virtual. | OPERACIONAL | — |
| INICIOINTERVALOAUTORI | NUMBER(18,6) | Indica o início da quantidade da autorização. | OPERACIONAL | — |
| FIMINTERVALOAUTORI | NUMBER(18,6) | Indica o fim da quantidade da autorização. | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Indica a região tabela de preço. | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Numero do Pedido. | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Valor do diferencial de alíquotas. | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data em que a expportação do BD local ocorreu. | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | CODIGO BARRAS | OPERACIONAL | — |
| QTMULTIPLO | NUMBER(6,0) | QUANTIDADE MULTIPLA | OPERACIONAL | — |
| CODDESCONTO | NUMBER(8,0) | CODIGO DESCONTO | OPERACIONAL | — |
| CODCAMPANHA | NUMBER(8,0) | CODIGO CAMPANHA | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | CODIGO PLANO PAGAMENTO | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | CODIGO CLIENTE | OPERACIONAL | — |
| PERCDESC | NUMBER(18,6) | % DESCONTO | OPERACIONAL | — |
| PERCACRESC | NUMBER(18,6) | % ACRESCIMO | OPERACIONAL | — |
| PRECOECF | NUMBER(18,6) | PRECO ECF | OPERACIONAL | — |
| POFERTA | NUMBER(18,6) | VALOR DA OFERTA | OPERACIONAL | — |
| VLDESC | NUMBER(18,6) | VALOR DESCONTO | OPERACIONAL | — |
| VLACRESC | NUMBER(18,6) | VALOR ACRESCIMO | OPERACIONAL | — |
| CODFIDELIDADE | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DTFIMFIDELIDADE | DATE | Sem descrição | OPERACIONAL | — |
| DTINIFIDELIDADE | DATE | Sem descrição | OPERACIONAL | — |
| PERCDESCCOFINS | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESCFIDELIDADE | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| PERCDESCPIS | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLDESCREDUCAOCOFINS | NUMBER(24,6) | Sem descrição | OPERACIONAL | — |
| VLDESCREDUCAOPIS | NUMBER(24,6) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
