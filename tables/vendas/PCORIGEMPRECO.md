# 📊 Tabela: PCORIGEMPRECO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Campo para armazenar o número do pedido ao qual os dados da origem de preço se referem. | CHAVE PRIMÁRIA (PK) | — |
| TIPOBROKER | VARCHAR2(3) | Campo para armazenar o tipo de Broker utilizado: Padrão ou Mabel. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Campo para armazenar o código do produto da origem de preço. | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Campo para armazenar o número da seqüência do produto no pedido. | CHAVE PRIMÁRIA (PK) | — |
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
| CODPRECOFIXO | NUMBER(10,0) | Campo para armazenar o código da política de preço fixo utilizado. | OPERACIONAL | — |
| FATORPRECO | NUMBER(18,6) | Campo para armazenar o fator de preço por embalagem utilizado sobre o preço de tabela normal. | OPERACIONAL | — |
| PORIGINAL | NUMBER(18,6) | Campo para armazenar o preço original do produto. | OPERACIONAL | — |
| DTINICIOAUTOR | DATE | Campo para armazenar a data inicial da autorização. | OPERACIONAL | — |
| DTFIMAUTOR | DATE | Campo para armazenar a data final da autorização | OPERACIONAL | — |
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
| INCIOINTERVALOAUTORI | NUMBER(18,6) | Indica o início do intervalo para preço autorizado. | OPERACIONAL | — |
| PERCDESCPIS | NUMBER(12,4) | Indica o % de desconto PIS aplicado na venda. | OPERACIONAL | — |
| PERCDESCCOFINS | NUMBER(12,4) | Indica o % de desconto COFINS aplicado na venda. | OPERACIONAL | — |
| VLDESCREDUCAOPIS | NUMBER(24,6) | Indica o valor de desconto PIS aplicado na venda. | OPERACIONAL | — |
| VLDESCREDUCAOCOFINS | NUMBER(24,6) | Indica o valor de desconto COFINS aplicado na venda. | OPERACIONAL | — |
| CODPRODSUBST | NUMBER(6,0) | Indica o código do produto substituído. | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Valor do Diferencial de Alíquotas. | OPERACIONAL | — |
| VLREDPVENDASIMPLESNA | NUMBER(18,6) | Valor da Redução para simples nacional. | OPERACIONAL | — |
| VLREDCMVSIMPLESNAC | NUMBER(18,6) | Valor de redução preço de venda simples Nascional. | OPERACIONAL | — |
| PERBONIFIC | NUMBER(12,4) | Percentual de bonificação. | OPERACIONAL | — |
| VLBONIFIC | NUMBER(18,6) | Valor da bonificação. | OPERACIONAL | — |
| PERDESCCOM | NUMBER(12,4) | Percentual de desconto comercial. | OPERACIONAL | — |
| VLDESCCOM | NUMBER(18,6) | Valor do desconto comercial. | OPERACIONAL | — |
| VLREPASSE | NUMBER(18,6) | Valor do repasse. | OPERACIONAL | — |
| PERCDESCABATIMENTO | NUMBER(18,6) | Percentual de desconto referente ao abatimento | OPERACIONAL | — |
| VLDESCABATIMENTO | NUMBER(18,6) | Valor do desconto referente ao abatimento. | OPERACIONAL | — |
| PERCACRESCIMOTELEMARKETING | NUMBER(18,6) | Percentual de acréscimo para telemarketing | OPERACIONAL | — |
| PERCREDALIQIPI | NUMBER(18,6) | % de Redução da Alíquota de IPI | OPERACIONAL | — |
| VLICMSPARTILHA | NUMBER(18,6) | Valor do ICMS partilha | OPERACIONAL | — |
| VLICMSDIFALIQPART | NUMBER(22,6) | Alíquota de  ICMS da UF de origem | OPERACIONAL | — |
| CODDESCPBASE | NUMBER(8,0) | Código de Desconto do PBASE | OPERACIONAL | — |
| PERCDESCPBASE | NUMBER(8,4) | Percentual de Desconto do PBASE | OPERACIONAL | — |
| DTINICIODESCPBASE | DATE | Data de Inicio da politica do PBASE | OPERACIONAL | — |
| DTFIMDESCPBASE | DATE | Data de Fim da Política do PBASE | OPERACIONAL | — |
| NAODEBITAPOLITICAPBASE | VARCHAR2(1) | Política do PBASE não debita do CC do RCA | OPERACIONAL | — |
| CREDITAPOLITICAPBASE | VARCHAR2(1) | Política do PBASE credita no CC do RCA | OPERACIONAL | — |
| ORIGEMPEDPBASE | VARCHAR2(3) | Origem do Preço do PBASE | OPERACIONAL | — |
| CODROTINADESCPTABELA | NUMBER(8,0) | Código da rotina de cadastro da Politica de Desconto do PTABELA | OPERACIONAL | — |
| CODROTINADESCFLEX | NUMBER(8,0) | Código da rotina de cadastro da Politica de Desconto do Desconto Flexivel | OPERACIONAL | — |
| CODROTINAPBASE | NUMBER(8,0) | Código da rotina de cadastro da Politica de Desconto do PBASE | OPERACIONAL | — |
| TIPODESCPTABELA | VARCHAR2(3) | Tipo de desconto a ser aplicado no PTABELA | OPERACIONAL | — |
| TIPODESCPBASE | VARCHAR2(3) | Tipo de desconto a ser aplicado no PBASE | OPERACIONAL | — |
| ORIGEMPEDPTABELA | VARCHAR2(3) | Origem Do Preço da Politica do PTABELA | OPERACIONAL | — |
| ORIGEMPEDFLEX | VARCHAR2(3) | Origem do preço do Desconto Flexivel | OPERACIONAL | — |
| INICIOINTERVALOPTABELA | NUMBER(18,6) | Inicio do intervalo que contemplou a politica PTABELA | OPERACIONAL | — |
| FIMINTERVALOPTABELA | NUMBER(18,6) | Fim do intervalo que contemplou a politica PTABELA | OPERACIONAL | — |
| INICIOINTERVALOPBASE | NUMBER(18,6) | inicio do intervalo que contemplou a politica PBASE | OPERACIONAL | — |
| FIMINTERVALOPBASE | NUMBER(18,6) | Fim do intervalo que contemplou a politica PBASE | OPERACIONAL | — |
| CODFIGVENDATRIANGULAR | NUMBER(4,0) | Define o código da figura tributária para venda triangular | OPERACIONAL | — |
| PERACRESCISMOSIMPNAC | NUMBER(18,6) | % Acréscimo Simples Nacional" na aba "Vendas - Acréscimos e Descontos | OPERACIONAL | — |
| TIPODESCONTO | VARCHAR2(1) | TIPO DE DESCONTO APLICADO NO PEDIDO | OPERACIONAL | — |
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
| SITTRIBUT | VARCHAR2(3) | Situação Tributária para o item | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Código Fiscal do Item | OPERACIONAL | — |
| VALORCARCACA | NUMBER(18,6) | Valor da carcaça de inservível no ato da venda | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor do Fundo de Combate à probreza do ICMS ST | OPERACIONAL | — |
| PERCACRESCBENFFIS | NUMBER(6,0) | Percentual para calculo de beneficio fiscal | OPERACIONAL | — |
| PERCMARKUPMED | NUMBER(18,6) | Percentual de Markup Farma | OPERACIONAL | — |
| TIPOCUSTOMARKUPMED | VARCHAR2(2) | Tipo de Custo do Markup Farma | OPERACIONAL | — |
| CUSTOMARKUPMED | NUMBER(18,6) | Custo do Markup Farma | OPERACIONAL | — |
| VLICMSSTRETANTERIOR | NUMBER(18,6) | Valor do ST recolhido anteriormente | OPERACIONAL | — |
| VLCBS | NUMBER(23,10) | Valor do imposto CBS | OPERACIONAL | — |
| VLIBS | NUMBER(23,10) | Valor do imposto IBS | OPERACIONAL | — |
| VLIS | NUMBER(23,10) | Valor do imposto IS | OPERACIONAL | — |
| CODCBS | NUMBER(10,0) | Código da tributação do imposto CBS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| CODIBS | NUMBER(10,0) | Código da tributação do imposto IBS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| CODIS | NUMBER(10,0) | Código da tributação do imposto IS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| CODFIDELIDADE | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCCX | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Sem descrição | OPERACIONAL | — |
| DTFIMFIDELIDADE | DATE | Sem descrição | OPERACIONAL | — |
| DTINIFIDELIDADE | DATE | Sem descrição | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| PERCDESCFIDELIDADE | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
