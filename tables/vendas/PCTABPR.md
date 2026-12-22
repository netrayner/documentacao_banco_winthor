# 📊 Tabela: PCTABPR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCPRODUT](../core/PCPRODUT.md) (lógica) |
| NUMREGIAO | NUMBER(4,0) | Número da região | CHAVE PRIMÁRIA (PK) | [PCREGIAO](../core/PCREGIAO.md) (lógica) |
| PTABELA | NUMBER(18,6) | Preço tabela | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Preço de venda | OPERACIONAL | — |
| PERDESCMAX | NUMBER(10,2) | Percentual máximo de desconto. | OPERACIONAL | — |
| PERDESCMAXTAB | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| POFERTA | NUMBER(12,3) | VALOR DA OFERTA | OPERACIONAL | — |
| POFERTATAB | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| MARGEM | NUMBER(6,2) | Campo indica o valor aceito na diferença durante a baixa automatica | OPERACIONAL | — |
| DTULTALTPVENDA | DATE | Sem descrição | OPERACIONAL | — |
| EXCLUIDO | VARCHAR2(1) | Campo que informa se coleção esta ativa | OPERACIONAL | — |
| PTABELA1 | NUMBER(18,6) | PTabela mais impostos | OPERACIONAL | — |
| PTABELA2 | NUMBER(18,6) | Preço tabela 2 | OPERACIONAL | — |
| PTABELA3 | NUMBER(18,6) | Preço tabela 3 | OPERACIONAL | — |
| PTABELA4 | NUMBER(18,6) | Preço tabela 4 | OPERACIONAL | — |
| PTABELA5 | NUMBER(18,6) | Preço tabela 5 | OPERACIONAL | — |
| PTABELA6 | NUMBER(18,6) | Preço tabela 6 | OPERACIONAL | — |
| PTABELA7 | NUMBER(18,6) | Preço tabela 7 | OPERACIONAL | — |
| PVENDA1 | NUMBER(18,6) | Valor do preço a vista, para realização de cálculo de comissão sobre preço a vista. | OPERACIONAL | — |
| PVENDA2 | NUMBER(18,6) | Preço venda 2 | OPERACIONAL | — |
| PVENDA3 | NUMBER(18,6) | Preço venda 3 | OPERACIONAL | — |
| PVENDA4 | NUMBER(18,6) | Preço venda 4 | OPERACIONAL | — |
| PVENDA5 | NUMBER(18,6) | Preço venda 5 | OPERACIONAL | — |
| PVENDA6 | NUMBER(18,6) | Preço venda 6 | OPERACIONAL | — |
| PVENDA7 | NUMBER(18,6) | Preço venda 7 | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Código do ST | OPERACIONAL | [PCTRIBUT](../fiscal/PCTRIBUT.md) (lógica) |
| MARGEM_ESP | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| PFRETE | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| TABELAEMITIDA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERDESCMAXESP | NUMBER(6,3) | Sem descrição | OPERACIONAL | — |
| PERDESCAUTOR | NUMBER(6,3) | Sem descrição | OPERACIONAL | — |
| COTAITEM | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QTDESCAUTOR | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| POFERTAAUX | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PERDESCAUTORTAB | NUMBER(6,3) | Sem descrição | OPERACIONAL | — |
| COTAITEMTAB | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QTDESCAUTORTAB | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| PERDESCMAXBALCAO | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| PERDESCMAXTABBALCAO | NUMBER(10,2) | % desconto futuro balcão | OPERACIONAL | — |
| PERDESCFOB | NUMBER(5,2) | Percentual de Desconto FOB. | OPERACIONAL | — |
| PTABELAMED | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PVENDAMED | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PTABELAMED1 | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PTABELAMED2 | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PTABELAMED3 | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PTABELAMED4 | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PTABELAMED5 | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PTABELAMED6 | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PTABELAMED7 | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PVENDAMED1 | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PVENDAMED2 | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PVENDAMED3 | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PVENDAMED4 | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PVENDAMED5 | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PVENDAMED6 | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| PVENDAMED7 | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| DESCONTAFRETE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTINICIOPTABELA | DATE | Sem descrição | OPERACIONAL | — |
| PTABELAFUTURO | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| DTULTALTPTABELAFUTURO | DATE | Sem descrição | OPERACIONAL | — |
| DTULTALTPTABELA | DATE | Sem descrição | OPERACIONAL | — |
| PCOMREP1 | NUMBER(6,2) | Taxa de comissão para representante. | OPERACIONAL | — |
| PCOMREP2 | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| PCOMREP3 | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| PERCACRESCIMOFRETE | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| DTEMISSAOETIQ | DATE | Data da emissão de etiqueta da oferta. | OPERACIONAL | — |
| NUMSEQATU | NUMBER | Numseqatu | OPERACIONAL | — |
| PRECOFAB | NUMBER(18,6) | Preço de Fábrica do produto | OPERACIONAL | — |
| ATUALIZAR | VARCHAR2(1) | Na rotina 201, indicará se o preço da região será atualizado pela tecla F11, ou não. | OPERACIONAL | — |
| PTABELAATAC | NUMBER(18,6) | Preço futuro atacado | OPERACIONAL | — |
| PTABELAATAC1 | NUMBER(18,6) | PTabelaAtac mais impostos | OPERACIONAL | — |
| PTABELAATAC2 | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PTABELAATAC3 | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PTABELAATAC4 | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PTABELAATAC5 | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PTABELAATAC6 | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PTABELAATAC7 | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PVENDAATAC | NUMBER(18,6) | Preço de Venda Atacado. | OPERACIONAL | — |
| PVENDAATAC1 | NUMBER(18,6) | Descricao coluna PVENDAATAC1 | OPERACIONAL | — |
| PVENDAATAC2 | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PVENDAATAC3 | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PVENDAATAC4 | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PVENDAATAC5 | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PVENDAATAC6 | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PVENDAATAC7 | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PRECOANTERIORATAC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLACRESFRETEKG | NUMBER(12,6) | Contém o valor do frete por kilo. | OPERACIONAL | — |
| DTINICIOVALIDADE | DATE | Sem descrição | OPERACIONAL | — |
| DTFIMVALIDADE | DATE | Data final de validade. | OPERACIONAL | — |
| INDICEPRECO | NUMBER(12,8) | Índice que será multiplicado ao preço de venda para que seja calculado o preço de Atacado ou de Varejo. | OPERACIONAL | — |
| DTIMPORTINTEGRACAO | DATE | Data da última importação do registro na filial de destino da informação. | OPERACIONAL | — |
| PERCIPIVENDATAB | NUMBER(18,6) | Indica o percentural do IPI venda futuro. | OPERACIONAL | — |
| VLPAUTAIPIVENDATAB | NUMBER(18,6) | Indica o valor do IPI venda futuro | OPERACIONAL | — |
| VLIPIPORKGVENDATAB | NUMBER(18,6) | Indica o valor do IPI/KG venda futuro. | OPERACIONAL | — |
| PRECOMAXCONSUM | NUMBER(18,6) | Indica o preço máximo ao consumidor. | OPERACIONAL | — |
| DTULTATUPVENDA | DATE | Data da última atualização do preço de venda. | OPERACIONAL | — |
| DTULTALTERSRVPRC | DATE | Indica a data da ultima alteração nesta tabela. | OPERACIONAL | — |
| PRECOMAXCONSUMTAB | NUMBER(18,6) | Preço máximo consumidor futuro. | OPERACIONAL | — |
| PERCDESCSIMPLESNAC | NUMBER(18,6) | Percentual Desc. Simples Nacional. | OPERACIONAL | — |
| VLSTTAB | NUMBER(18,6) | Valor da Situação Tributária Futuro. | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Valor da Situação Tributária Atual. | OPERACIONAL | — |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código tributação PIS/COFINS | OPERACIONAL | — |
| PRECOREVISTA | NUMBER(18,6) | PREÇO DE REVISTA DO PRODUTO | OPERACIONAL | — |
| DTVALPREVISTA | DATE | DATA DE VALIDADE DO PREÇO DE REVISTA | OPERACIONAL | — |
| OBS | VARCHAR2(80) | Observação do motivo da precificação abaixo do mínimo | OPERACIONAL | — |
| ROTINA | VARCHAR2(40) | Rotina que fez a alteração | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Usuario que fez a alteração | OPERACIONAL | — |
| PERDESCMAXIDEALTAB | NUMBER(10,2) | % DESCONTO MAXIMO IDEAL FUTURO | OPERACIONAL | — |
| PERDESCMAXPOSSIVELTAB | NUMBER(10,2) | % DESCONTO MAXIMO POSSIVEL FUTURO | OPERACIONAL | — |
| PERCCOMGARANTIDATAB | NUMBER(10,2) | % COMISSÃO GARANTIDA FUTURA | OPERACIONAL | — |
| PERDESCMAXAVISTATAB | NUMBER(10,2) | % DESCONTO MAXIMO À VISTA FUTURO | OPERACIONAL | — |
| PERDESCMAXIDEAL | NUMBER(10,2) | % DESCONTO MAXIMO IDEAL VENDA | OPERACIONAL | — |
| PERCCOMGARANTIDA | NUMBER(10,2) | % COMISSAO GARANTIDA | OPERACIONAL | — |
| PERDESCMAXAVISTA | NUMBER(10,2) | % DESCONTO MÁXIMO VENDA AVISTA | OPERACIONAL | — |
| PERDESCMAXPOSSIVEL | NUMBER(10,2) | % DESCONTO MÁXIMO POSSÍVEL | OPERACIONAL | — |
| VLIPITAB | NUMBER(18,6) | Valor de IPI futuro. | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Valor de IPI atual. | OPERACIONAL | — |
| PERCCOM | NUMBER(10,2) | % COMISSAO. | OPERACIONAL | — |
| CUSTOPRECIFIC | NUMBER(18,6) | Custo utilizado na precificação. | OPERACIONAL | — |
| CUSTOPRECIFICTAB | NUMBER(18,6) | Custo utilizado na precificação tab. | OPERACIONAL | — |
| VLULTENTMES | NUMBER(18,6) | Média do valor da última entrada | OPERACIONAL | — |
| PTABELASEMIMPOSTO1 | NUMBER(18,6) | Preço de Tabela 1 sem imposto | OPERACIONAL | — |
| PTABELASEMIMPOSTO2 | NUMBER(18,6) | Preço de Tabela 2 sem imposto | OPERACIONAL | — |
| PTABELASEMIMPOSTO3 | NUMBER(18,6) | Preço de Tabela 3 sem imposto | OPERACIONAL | — |
| PTABELASEMIMPOSTO4 | NUMBER(18,6) | Preço de Tabela 4 sem imposto | OPERACIONAL | — |
| PTABELASEMIMPOSTO5 | NUMBER(18,6) | Preço de Tabela 5 sem imposto | OPERACIONAL | — |
| PTABELASEMIMPOSTO6 | NUMBER(18,6) | Preço de Tabela 6 sem imposto | OPERACIONAL | — |
| PTABELASEMIMPOSTO7 | NUMBER(18,6) | Preço de Tabela 7 sem imposto | OPERACIONAL | — |
| PVENDASEMIMPOSTO1 | NUMBER(18,6) | Preço de Venda 1 sem imposto | OPERACIONAL | — |
| PVENDASEMIMPOSTO2 | NUMBER(18,6) | Preço de Venda 2 sem imposto | OPERACIONAL | — |
| PVENDASEMIMPOSTO3 | NUMBER(18,6) | Preço de Venda 3 sem imposto | OPERACIONAL | — |
| PVENDASEMIMPOSTO4 | NUMBER(18,6) | Preço de Venda 4 sem imposto | OPERACIONAL | — |
| PVENDASEMIMPOSTO5 | NUMBER(18,6) | Preço de Venda 5 sem imposto | OPERACIONAL | — |
| PVENDASEMIMPOSTO6 | NUMBER(18,6) | Preço de Venda 6 sem imposto | OPERACIONAL | — |
| PVENDASEMIMPOSTO7 | NUMBER(18,6) | Preço de Venda 7 sem imposto | OPERACIONAL | — |
| PTABELAATACSEMIMPOSTO1 | NUMBER(18,6) | Preço de Tabela atacado 1 sem imposto | OPERACIONAL | — |
| PTABELAATACSEMIMPOSTO2 | NUMBER(18,6) | Preço de Tabela atacado 2 sem imposto | OPERACIONAL | — |
| PTABELAATACSEMIMPOSTO3 | NUMBER(18,6) | Preço de Tabela atacado 3 sem imposto | OPERACIONAL | — |
| PTABELAATACSEMIMPOSTO4 | NUMBER(18,6) | Preço de Tabela atacado 4 sem imposto | OPERACIONAL | — |
| PTABELAATACSEMIMPOSTO5 | NUMBER(18,6) | Preço de Tabela atacado 5 sem imposto | OPERACIONAL | — |
| PTABELAATACSEMIMPOSTO6 | NUMBER(18,6) | Preço de Tabela atacado 6 sem imposto | OPERACIONAL | — |
| PTABELAATACSEMIMPOSTO7 | NUMBER(18,6) | Preço de Tabela atacado 7 sem imposto | OPERACIONAL | — |
| PVENDAATACSEMIMPOSTO1 | NUMBER(18,6) | Preço de Venda atacado 1 sem imposto | OPERACIONAL | — |
| PVENDAATACSEMIMPOSTO2 | NUMBER(18,6) | Preço de Venda atacado 2 sem imposto | OPERACIONAL | — |
| PVENDAATACSEMIMPOSTO3 | NUMBER(18,6) | Preço de Venda atacado 3 sem imposto | OPERACIONAL | — |
| PVENDAATACSEMIMPOSTO4 | NUMBER(18,6) | Preço de Venda atacado 4 sem imposto | OPERACIONAL | — |
| PVENDAATACSEMIMPOSTO5 | NUMBER(18,6) | Preço de Venda atacado 5 sem imposto | OPERACIONAL | — |
| PVENDAATACSEMIMPOSTO6 | NUMBER(18,6) | Preço de Venda atacado 6 sem imposto | OPERACIONAL | — |
| UTILIZARIOLOG | VARCHAR2(1) | Define de foi utilizado o metodo rio log para calculo do ST | OPERACIONAL | — |
| PVENDAATACSEMIMPOSTO7 | NUMBER(18,6) | Preço de Venda atacado 7 sem imposto | OPERACIONAL | — |
| PRECOMINIMOTABELA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PRECOMINIMOTABELA_AUX | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CALCULARIPI | VARCHAR2(1) | Define se o IPI será cálculado ou não naquela região | OPERACIONAL | — |
| PRECOMINIMOVENDA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PRECOMINIMOVENDA_AUX | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| FORMULA | CLOB | Formula de ST | OPERACIONAL | — |
| REGPRECIFICADA | VARCHAR2(1) | Indica que a região foi precificada para liberação de estoque. | OPERACIONAL | — |
| VLFCPSTTAB | NUMBER(18,6) | Valor do FCP ST Futuro | OPERACIONAL | — |
| VLFCPST | NUMBER(12,4) | Valor do FCP ST Futuro | OPERACIONAL | — |
| CALCULARFECPSTVENDA | VARCHAR2(1) | Calcular o FCP ST no preço de venda | OPERACIONAL | — |
| VLULTENTCONTSEMSTTAB | NUMBER(18,6) | Valor ou Custo da última entrada contábil sem ST Futuro | OPERACIONAL | — |
| VLULTENTCONTSEMST | NUMBER(18,6) | Valor ou Custo da última entrada contábil sem ST | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| REGRAALTERARDESCONTO | VARCHAR2(1) | Regra de Alteração do Desconto | OPERACIONAL | — |
| CODFILIALINTEGRACAO | NUMBER(3,0) | Código da Filial de Integração | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data alteração | OPERACIONAL | — |
| UTILIZAMULTIPLO | VARCHAR2(1) | Parametro se utiliza multipla para gatilho do preço de atacado | OPERACIONAL | — |
| VLCBSTAB | NUMBER(23,10) | Valor de tabela do imposto CBS | OPERACIONAL | — |
| VLIBSTAB | NUMBER(23,10) | Valor de tabela do imposto IBS | OPERACIONAL | — |
| VLISTAB | NUMBER(23,10) | Valor de tabela do imposto IS | OPERACIONAL | — |
| VLCBS | NUMBER(23,10) | Valor do imposto CBS | OPERACIONAL | — |
| VLIBS | NUMBER(23,10) | Valor do imposto IBS | OPERACIONAL | — |
| VLIS | NUMBER(23,10) | Valor do imposto IS | OPERACIONAL | — |
| CODIGO_CBS | NUMBER(10,0) | Codigo de cadastro da tributação do tipo CBS | OPERACIONAL | — |
| CODIGO_IBS | NUMBER(10,0) | Codigo de cadastro da tributação do tipo IBS | OPERACIONAL | — |
| CODIGO_IS | NUMBER(10,0) | Codigo de cadastro da tributação do tipo IS | OPERACIONAL | — |
| PRECOCOMIVATAB | VARCHAR2(1) | Valor alterado no cadastro e pendente de processamento para alimentar o campo PRECOCOMIVA | OPERACIONAL | — |
| PRECOCOMIVA | VARCHAR2(1) | Se o valor precificado contém os valores do IVA imbutidos | OPERACIONAL | — |
| RETORNO_SERVICO_CBS | CLOB | Memória de cálculo do CBS | OPERACIONAL | — |
| RETORNO_SERVICO_IBS | CLOB | Memória de cálculo do IBS | OPERACIONAL | — |
| RETORNO_SERVICO_IS | CLOB | Memória de cálculo do IS | OPERACIONAL | — |
| RETORNO_SERVICO_CBS_TAB | CLOB | Memória de cálculo do CBS TAB | OPERACIONAL | — |
| RETORNO_SERVICO_IBS_TAB | CLOB | Memória de cálculo do IBS TAB | OPERACIONAL | — |
| RETORNO_SERVICO_IS_TAB | CLOB | Memória de cálculo do IS TAB | OPERACIONAL | — |
| FORMULA_BASE_CBSIBS | CLOB | Formula da Base de Cálculo do CBS e IBS | OPERACIONAL | — |
| FORMULA_BASE_IS | CLOB | Formula da Base de Cálculo do IS | OPERACIONAL | — |
| FORMULA_BASE_CBSIBS_TAB | CLOB | Formula da Base de Cálculo do CBS e IBS | OPERACIONAL | — |
| FORMULA_BASE_IS_TAB | CLOB | Formula da Base de Cálculo do IS | OPERACIONAL | — |
| ALIQCBS | NUMBER(18,6) | Alíquota do CBS | OPERACIONAL | — |
| ALIQIBS | NUMBER(18,6) | Alíquota do IBS | OPERACIONAL | — |
| ALIQIS | NUMBER(18,6) | Alíquota do IS | OPERACIONAL | — |
| ALIQCBSTAB | NUMBER(18,6) | Alíquota do CBS | OPERACIONAL | — |
| ALIQIBSTAB | NUMBER(18,6) | Alíquota do IBS | OPERACIONAL | — |
| ALIQISTAB | NUMBER(18,6) | Alíquota do IS | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Chave composta:** filtre sempre por `CODPROD` e `NUMREGIAO` (ex.: `LEFT JOIN PCTABPR T ON T.CODPROD = P.CODPROD AND T.NUMREGIAO = 1`).
- **Região do cliente:** a região comercial padrão de cada cliente é obtida em `PCTABPRCLI` (`SELECT NVL(NUMREGIAO, 1) FROM PCTABPRCLI WHERE CODCLI = :CODCLI`).
- **Preço mínimo:** controlado por `PRECOMINIMOVENDA` por produto/região (`CODPROD`, `NUMREGIAO`).

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
