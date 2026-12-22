# 📊 Tabela: PCBENEFICMPC

> **Descrição (Oracle):** Tabela de Cabecalho da Requisição de Insumo

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido de materia prima | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| CODFORNEC | NUMBER(10,0) | Código do fornecedor | CHAVE ESTRANGEIRA (FK) | [PCFORNEC](../core/PCFORNEC.md) |
| CODPARCELA | NUMBER(6,0) | Código do parcelamento | CHAVE ESTRANGEIRA (FK) | [PCPARCELASC](PCPARCELASC.md) |
| CODCONTA | NUMBER(10,0) | Código da conta contábil | CHAVE ESTRANGEIRA (FK) | [PCCONTA](../financeiro/PCCONTA.md) |
| TIPOVENC | VARCHAR2(1) | Indica o tipo de vencimento | OPERACIONAL | — |
| DIABASE | NUMBER(2,0) | Dia base para o parcelamento | OPERACIONAL | — |
| DTFATUR | DATE | Data de faturamento | OPERACIONAL | — |
| DTEMISSAO | DATE | Data de emissão | OPERACIONAL | — |
| VLDESCONTO | NUMBER(18,6) | Valor total do desconto | OPERACIONAL | — |
| VLSUFRAMA | NUMBER(18,6) | Valor total da suframa | OPERACIONAL | — |
| VLFRETE | NUMBER(18,6) | Valor total do frete | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Valor total do ipi | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Valor total do seguro | OPERACIONAL | — |
| VLDESPDENTRONF | NUMBER(18,6) | Valor total das despesas dentro da nf | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Valor total do ST | OPERACIONAL | — |
| VLTOTAL | NUMBER(18,6) | Valor total do pedido | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(200) | Sem descrição | OPERACIONAL | — |
| CODUSUARIO | NUMBER(10,0) | Matricula do usuário que fez o pedido | OPERACIONAL | — |
| PEDIDOFATURADO | VARCHAR2(1) | Indica se o pedido já foi faturado | OPERACIONAL | — |
| CODUSUARIOFATURADO | NUMBER(10,0) | Matricula do usuário que faturou o pedido | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Transação de saída do pedido faturado | OPERACIONAL | — |
| UTILIZAOUTDESPCALCSUFRAMA | VARCHAR2(1) | Indica se utiliza outras despesas para calcular o suframa | OPERACIONAL | — |
| CALCSUFRAMASOBREPLIQUIDO | VARCHAR2(1) | Indica se calcula o suframa sobre o preço liquido | OPERACIONAL | — |
| CALCIPICOMDESC | VARCHAR2(1) | Indica se calcula o ipi com desconto comercial | OPERACIONAL | — |
| CALCIPICOMFRETENF | VARCHAR2(1) | Indica se calcula o ipi com frete | OPERACIONAL | — |
| UTILIZAOUTRASDESPCALCIPI | VARCHAR2(1) | Indica se cacula o ipi com outras despesas | OPERACIONAL | — |
| CALCULARIPIPESOLIQ | VARCHAR2(1) | Indica se calcula o ipi sobre o preço liquido | OPERACIONAL | — |
| UTILIZAIPICALCICMS | VARCHAR2(1) | Indica se calcula icms com ipi | OPERACIONAL | — |
| UTILIZADESCCALCICMS | VARCHAR2(1) | Indica se calcula icms com desconto comercial | OPERACIONAL | — |
| UTILIZAFRETECALCICMS | VARCHAR2(1) | Indica se calcula icms com frete | OPERACIONAL | — |
| UTILIZAOUTRASDESPCALCICMS | VARCHAR2(1) | Indica se calcula icms com outros despesas | OPERACIONAL | — |
| DEDUZIRSUFRAMACALCCREDICM | VARCHAR2(1) | Indica se calcula icms com suframa | OPERACIONAL | — |
| CONSIPICALCBASECREPRES | VARCHAR2(1) | Indica se calcula credito presumido com ipi | OPERACIONAL | — |
| DEDFRETECIFCREDPRESICMS | VARCHAR2(1) | Indica se calcula credito presumido com frete | OPERACIONAL | — |
| USAPERCICMSNAALIQEXTST | VARCHAR2(1) | Indica se calcula st2 com alíquota de icms | OPERACIONAL | — |
| UTILIZADESCCALCST | VARCHAR2(1) | Indica se calcula st nf com desconto comercial | OPERACIONAL | — |
| DEDUZIRSUFRAMABCSTALIQ1 | VARCHAR2(1) | Indica se calcula st1 com suframa | OPERACIONAL | — |
| DEDUZIRSUFRAMAALIQEXT | VARCHAR2(1) | Indica se calcula st2 com suframa | OPERACIONAL | — |
| CONSIPICALCBASEST | VARCHAR2(1) | Indica se calcula st com ipi | OPERACIONAL | — |
| CALCSTGUIAALIQEXT | VARCHAR2(1) | Indica se calcula st guia com alíquota externa | OPERACIONAL | — |
| UTILIZAOUTDESPNFBASEST | VARCHAR2(1) | Indica se calcula st com outras despesas | OPERACIONAL | — |
| ISENTOST | VARCHAR2(1) | Indica se o fornecedor é isento de st | OPERACIONAL | — |
| DEDUZIRSUFRAMACALCCREDPIS | VARCHAR2(1) | Indica se calcula pis/cofins com suframa | OPERACIONAL | — |
| CONSSTNFPISCOFINS | VARCHAR2(1) | Indica se calcula pis/cofins com st nf | OPERACIONAL | — |
| CALCULAPISCOFINSCOMIPI | VARCHAR2(1) | Indica se calcula pis/cofins com ipi | OPERACIONAL | — |
| USAOUTRASDESPSEGUROPISCOFINS | VARCHAR2(1) | Indica se calcula pis/cofins com seguro e outras despesas | OPERACIONAL | — |
| CALCCREDICMSBASEREDUZIDA | VARCHAR2(1) | Utiliza crédito de ICMS sobre base reduzida | OPERACIONAL | — |
| DEDUZIRICMSBASEPISCOFINS | VARCHAR2(1) | Deduzir valor do ICMS da base de cálculo do PIS/COFINS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
