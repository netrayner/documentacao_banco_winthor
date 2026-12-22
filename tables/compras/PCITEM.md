# 📊 Tabela: PCITEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Codigo do produto. | CHAVE PRIMÁRIA (PK) | [PCPRODUT](../core/PCPRODUT.md) (lógica) |
| NUMPED | NUMBER(10,0) | Numero do pedido. | CHAVE PRIMÁRIA (PK) | [PCPEDC](../vendas/PCPEDC.md) (lógica) |
| PCOMPRA | NUMBER(18,6) | Preco de compra. | OPERACIONAL | — |
| QTPEDIDA | NUMBER(20,6) | Quantidade pedida. | OPERACIONAL | — |
| QTENTREGUE | NUMBER(20,6) | Quantidade entregue. | OPERACIONAL | — |
| DTULTENT | DATE | Data da ultima entrada. | OPERACIONAL | — |
| PERIPI | NUMBER(12,4) | Percentual do IPI. | OPERACIONAL | — |
| PLIQUIDO | NUMBER(18,6) | Preco liquido. | OPERACIONAL | — |
| PERICM | NUMBER(12,4) | Percentual do ICMS. | OPERACIONAL | — |
| PERCDESC | NUMBER(12,4) | Percentual de desconto comercial. | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Valor do IPI. | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | Percentual ST. | OPERACIONAL | — |
| PERCBON | NUMBER(12,4) | Percentual de bonificacao. | OPERACIONAL | — |
| PERCFRETE | NUMBER(18,6) | Percentual de frete CIF. | OPERACIONAL | — |
| PERCDESPFIN | NUMBER(12,4) | Percentual de despesa financeira(Vendor). | OPERACIONAL | — |
| PERCDESCFIN | NUMBER(12,4) | Percentual de desconto financeiro. | OPERACIONAL | — |
| QTESTDISP | NUMBER(16,3) | Quantidade do estoque disponivel. | OPERACIONAL | — |
| QTESTIDEAL | NUMBER(16,3) | Quantidade do estoque ideal. | OPERACIONAL | — |
| QTSUGESTAO | NUMBER(16,3) | Quantidade de sugestao de compra. | OPERACIONAL | — |
| CUSTOULTENT | NUMBER(18,6) | Custo da ultima entrada. | OPERACIONAL | — |
| DTULTCOMPRA | DATE | Data da ultima compra. | OPERACIONAL | — |
| MOEDA | VARCHAR2(1) | Moeda (rotina 3001). | OPERACIONAL | — |
| DTDOLAR | VARCHAR2(1) | Data de cotacao da moeda (rotina 3001). | OPERACIONAL | — |
| PERCDESC1 | NUMBER(12,4) | Percentual de desconto comercial 1. | OPERACIONAL | — |
| PERCDESC2 | NUMBER(12,4) | Percentual de desconto comercial 2. | OPERACIONAL | — |
| PERCDESC3 | NUMBER(12,4) | Percentual de desconto comercial 3. | OPERACIONAL | — |
| PERCDESC4 | NUMBER(12,4) | Percentual de desconto comercial 4. | OPERACIONAL | — |
| PERICMSANTECIPADO | NUMBER(12,4) | Percentual do ICMS antecipado. | OPERACIONAL | — |
| PERCOUTRASDESP | NUMBER(12,4) | Percentual de outras despesas dentro da NF. | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(18,6) | Valor de outras despesas dentro da NF. | OPERACIONAL | — |
| VLFRETE | NUMBER(18,6) | Valor do frete CIF. | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Valor do ST NF. | OPERACIONAL | — |
| PERCFRETEFOB | NUMBER(18,6) | Percentual do frete FOB. | OPERACIONAL | — |
| PERCDESPADICIONAL | NUMBER(12,4) | Percentual ST GUIA. | OPERACIONAL | — |
| VLBONIFIC | NUMBER(18,6) | Valor da bonificacao dinheiro. | OPERACIONAL | — |
| VLFRETECONHEC | NUMBER(18,6) | Valor frete FOB. | OPERACIONAL | — |
| VLDESPFIN | NUMBER(18,6) | Valor da despesa financeira(Vendor) | OPERACIONAL | — |
| VLDESPADICIONAL | NUMBER(18,6) | Valor do ST GUIA. | OPERACIONAL | — |
| VLICMSANTECIPADO | NUMBER(18,6) | Valor do ICMS antecipado. | OPERACIONAL | — |
| PERCVLBONIFIC | NUMBER(12,4) | Percentua bonificação em dinheiro. | OPERACIONAL | — |
| VLPERCBON | NUMBER(18,6) | Valor bonificação em mercadoria. | OPERACIONAL | — |
| PCOMPRAANT | NUMBER(18,6) | Preco de compra anterior. | OPERACIONAL | — |
| PERCINTEIRO | NUMBER(6,3) | Classificação arroz rotina 1330. | OPERACIONAL | — |
| PERCQUEBRADO | NUMBER(6,3) | Classificação arroz rotina 1330. | OPERACIONAL | — |
| PERCIMPUREZA | NUMBER(6,3) | Classificação arroz rotina 1330. | OPERACIONAL | — |
| PERCVERMELHO | NUMBER(6,3) | Classificação arroz rotina 1330. | OPERACIONAL | — |
| PERCUMIDADE | NUMBER(6,3) | Classificação arroz rotina 1330. | OPERACIONAL | — |
| PERCICMRED | NUMBER(12,4) | Percentual de reducao do ICMS ST. | OPERACIONAL | — |
| PERCIVA | NUMBER(12,4) | Percentual do IVA ST. | OPERACIONAL | — |
| PERCALIQINT | NUMBER(12,4) | Percentual da aliquota interna ST. | OPERACIONAL | — |
| PERCALIQEXT | NUMBER(12,4) | Percentual da aliquota externa ST. | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Percentual de credito do PIS. | OPERACIONAL | — |
| VLCREDPIS | NUMBER(18,6) | Valor do credito do PIS. | OPERACIONAL | — |
| VLCREDICMS | NUMBER(18,6) | Valor do credito do ICMS. | OPERACIONAL | — |
| PERICMFRETE | NUMBER(8,4) | Percentual ICMS frete CIF. | OPERACIONAL | — |
| VLCREDICMSFRETE | NUMBER(18,6) | Valor do ICMS frete CIF. | OPERACIONAL | — |
| PERCBONNF | NUMBER(12,4) | Não utilizado. | OPERACIONAL | — |
| VLPERCBONNF | NUMBER(18,6) | Não utilizado. | OPERACIONAL | — |
| PCOMPRAMED | NUMBER(18,6) | Não utilizado. | OPERACIONAL | — |
| QTPEDIDAMED | NUMBER(16,3) | Não utilizado. | OPERACIONAL | — |
| PLIQUIDOMED | NUMBER(18,6) | Não utilizado. | OPERACIONAL | — |
| TIPOCALCST | VARCHAR2(1) | Tipo de ST: NF, Guia, Ambos, BCR. | OPERACIONAL | — |
| VLSTBONIFIC | NUMBER(18,6) | Não utilizado. | OPERACIONAL | — |
| VLPAUTA | NUMBER(18,6) | Valor da pauta ST. | OPERACIONAL | — |
| PERCSUFRAMA | NUMBER(12,4) | Percentual do SUFRAMA. | OPERACIONAL | — |
| VLSUFRAMA | NUMBER(18,6) | Valor do SUFRAMA. | OPERACIONAL | — |
| PERCDESC5 | NUMBER(12,4) | Percentual de desconto comercial 5. | OPERACIONAL | — |
| PERCCREDICMPRESUMIDO | NUMBER(8,4) | Percentual crédito ICMS presumido. | OPERACIONAL | — |
| PERCDESC6 | NUMBER(12,4) | Percentual de desconto comercial 6. | OPERACIONAL | — |
| PERCDESC7 | NUMBER(12,4) | Percentual de desconto comercial 7. | OPERACIONAL | — |
| PERCDESC8 | NUMBER(12,4) | Percentual de desconto comercial 8. | OPERACIONAL | — |
| PERCDESC9 | NUMBER(12,4) | Percentual de desconto comercial 9. | OPERACIONAL | — |
| PERCDESC10 | NUMBER(12,4) | Percentual de desconto comercial 10. | OPERACIONAL | — |
| VLCREDPRESUMIDO | NUMBER(18,6) | Valor do credito presumido. | OPERACIONAL | — |
| PERCIVA2 | NUMBER(12,4) | Alíquota de ST Outorgado | OPERACIONAL | — |
| PERCALIQINT2 | NUMBER(12,4) | Não utilizado. | OPERACIONAL | — |
| VLPAUTA2 | NUMBER(12,4) | Não utilizado. | OPERACIONAL | — |
| PERCALIQEXT2 | NUMBER(12,4) | Não utilizado. | OPERACIONAL | — |
| VLFRETEPORKG | NUMBER(18,6) | Valor do frete por quilo. | OPERACIONAL | — |
| NUMSEQ | NUMBER(6,0) | Número de sequencia digitação do mesmo item. | CHAVE PRIMÁRIA (PK) | — |
| PERCMEXIVA | NUMBER(10,6) | Campo usado no Winthor Mexico. | OPERACIONAL | — |
| PERCMEXIEPS | NUMBER(10,6) | Campo usado no Winthor Mexico. | OPERACIONAL | — |
| PERCMEXFPGC | NUMBER(10,6) | Campo usado no Winthor Mexico. | OPERACIONAL | — |
| VLMEXIVA | NUMBER(10,6) | Campo usado no Winthor Mexico. | OPERACIONAL | — |
| VLMEXIEPS | NUMBER(10,6) | Campo usado no Winthor Mexico. | OPERACIONAL | — |
| VLMEXFPGC | NUMBER(10,6) | Campo usado no Winthor Mexico. | OPERACIONAL | — |
| PRODBONIFICADO | VARCHAR2(1) | Identificador produto bonificado. | OPERACIONAL | — |
| VLADICIONALBCST | NUMBER(18,6) | Valor adicional base de calculo ST. | OPERACIONAL | — |
| VLIPIPORKG | NUMBER(18,6) | Valor do IPI por quilo. | OPERACIONAL | — |
| DATAENTREGA | DATE | Previsão da Data de Entrega do item do Pedido de Compra. | OPERACIONAL | — |
| PRODUTOGRADE | VARCHAR2(1) | Produto de grade. | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Campo para indicar se o produto sera aproveitado credito de icms na entrada | OPERACIONAL | — |
| PERCBASEREDST | NUMBER(18,6) | Será utilizado para o cálculo de redução de base de ST (rotina 209). | OPERACIONAL | — |
| APLICPERCIVAPAUTA | VARCHAR2(1) | Determina se o valor de IVA será agregado no valor da paula (rotina 209). | OPERACIONAL | — |
| REDBASEIVA | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo de Substituição Tributária na Entrada. | OPERACIONAL | — |
| REDBASEALIQEXT | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo da Aliquota Externa ref a substituição Tributária na Entrada. | OPERACIONAL | — |
| PERCBONOUTRAS | NUMBER(18,6) | Percentual de outras bonificacoes. | OPERACIONAL | — |
| VLBONIFICOUTRAS | NUMBER(18,6) | Valor de outras bonificacoes. | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Indica o valor do percentual de cofins. | OPERACIONAL | — |
| APROVEITACREDICMS | VARCHAR2(1) | Aproveita credito ICMS na impotação rotina 30023. | OPERACIONAL | — |
| BASEICMS | NUMBER(18,6) | Base de icms item a item do ped. compra. | OPERACIONAL | — |
| BASEICST | NUMBER(18,6) | Base de subst. tributaria item a item do ped. compra. | OPERACIONAL | — |
| VLICMS | NUMBER(18,6) | Valor de icms item a item do ped. compra. | OPERACIONAL | — |
| PERCIMPORTACAO | NUMBER(12,4) | Percentual de Importação | OPERACIONAL | — |
| APROVEITACREDPISCOFINS | VARCHAR2(1) | Aproveita credito de PIS/COFINS na importação rotina 3002. | OPERACIONAL | — |
| VLPAUTAICMSANTEC | NUMBER(18,6) | Valor pauta ICMS antecipado. | OPERACIONAL | — |
| PERCDIREITOSADUANEIROS | NUMBER(8,4) | Direitos aduaneiros. | OPERACIONAL | — |
| PERCIMPOSTOCONSUMO | NUMBER(8,4) | Imposto de consumo. | OPERACIONAL | — |
| PERCIMPOSTOSELO | NUMBER(8,4) | Imposto selo. | OPERACIONAL | — |
| VLCREDCOFINS | NUMBER(18,6) | Indica valor crédito COFINS. | OPERACIONAL | — |
| PERCREDICMS | NUMBER(12,4) | Indica o percentual de crédito ICMS. | OPERACIONAL | — |
| CALCCREDIPI | VARCHAR2(1) | Calcular Custo com Crédito de IPI (Compra). | OPERACIONAL | — |
| PERCIMPPRODUTORURAL | NUMBER(12,4) | Indica o percentual do imposto do produtor rural. | OPERACIONAL | — |
| ROTINALANC | NUMBER(6,0) | Indica o número da rotina que alterou o registro. | OPERACIONAL | — |
| PERCICMSFRETEFOBST | NUMBER(12,4) | Percentual de crédito de ICMS sobre o valor Frete FOB, utilizado no calculo do ST | OPERACIONAL | — |
| QTENTREGUEMED | NUMBER(16,3) | Não utilizado. | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(8,4) | Indica o percentual de diferença de alíquota. | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Indica o valor da diferença de alíquota. | OPERACIONAL | — |
| BASEDIFALIQUOTAS | NUMBER(18,6) | Indica o valor base da diferença de alíquota. | OPERACIONAL | — |
| VLPAUTAICMS | NUMBER(18,6) | Indica o valor de pauta ICMS. | OPERACIONAL | — |
| VLSTBCR | NUMBER(18,6) | Indica o valor ST BCR. | OPERACIONAL | — |
| VLBASESTBCR | NUMBER(18,6) | Indica o valor Base ST BCR. | OPERACIONAL | — |
| PERCSTBCR | NUMBER(12,4) | Indica o percentual ST BCR. | OPERACIONAL | — |
| VLBASESTGUIA | NUMBER(18,6) | Indica o valor base ST guia. | OPERACIONAL | — |
| PERCDESPFORANF | NUMBER(12,4) | Indica o percentual de despesa fora da nota. | OPERACIONAL | — |
| VLDESPFORANF | NUMBER(18,6) | Indica o valor da despesa fora da nota. | OPERACIONAL | — |
| PERCICMSDIFERIDO | NUMBER(8,4) | Indica o percentual do ICMS diferido. | OPERACIONAL | — |
| PERCSEGURO | NUMBER(18,6) | Indica o percentual de seguro. | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Indica o valor do seguro. | OPERACIONAL | — |
| PERCDESPDENTRONF | NUMBER(18,6) | Indica o percentual outras despesa na NF. | OPERACIONAL | — |
| VLDESPDENTRONF | NUMBER(18,6) | Indica o Valor outras despesas na NF. | OPERACIONAL | — |
| PERCDESCICMSDIF | NUMBER(8,4) | Percentual do desconto de ICMS Difererido. | OPERACIONAL | — |
| PERCALIQEXTGUIA | NUMBER(12,4) | Percentual da alíquota externa para calculo do ST Guia. | OPERACIONAL | — |
| QTBONIFMERC | NUMBER(16,3) | Indica a quantidade de bonificação em mercadoria. | OPERACIONAL | — |
| NUMADICAO | NUMBER(3,0) | Número de adição | OPERACIONAL | — |
| NUMSEQADICAO | NUMBER(3,0) | Número sequencial de controle de adição | OPERACIONAL | — |
| PERCIISUSPENSO | NUMBER(8,4) | Percenctual de imposto de importação suspenso para cáculo do PIS, COFINS, ICMS e IPI. | OPERACIONAL | — |
| PERPISCALCDI | NUMBER(8,4) | Percentual de PIS calculo da D.I. | OPERACIONAL | — |
| PERCOFINSCALCDI | NUMBER(8,4) | Percentual de COFINS calculo da D.I. | OPERACIONAL | — |
| UTILIZACREDREDPISCOFINS | VARCHAR2(1) | Alíquota crédito reduzido PIS/COFINS | OPERACIONAL | — |
| VLPAUTAIPI | NUMBER(18,6) | Informar valor da pauta do IPI na tabela PCMOVCOMPLE. | OPERACIONAL | — |
| QTBONIFICMERCOUTRAS | NUMBER(20,6) | Quantidade de mercadoria bonificação outras | OPERACIONAL | — |
| PERCALTERCUSTOENT | NUMBER(6,2) | Percentual de acréscimo no custo do produto por não reembolso da avaria. | OPERACIONAL | — |
| DTLEMISSAOLICENCAIMPORT | DATE | Data de emissão da licença de importação | OPERACIONAL | — |
| NUMLICENCAIMPORT | VARCHAR2(20) | Número da licença de importação | OPERACIONAL | — |
| DTVENCLICENCAIMPORT | DATE | Data de vencimento da licença de importação | OPERACIONAL | — |
| VLPAUTAPISCOFINS | NUMBER(18,6) | Valor pauta PIS/COFINS | OPERACIONAL | — |
| USAPISCOFINSLIT | VARCHAR2(1) | Usa PIS/COFINS por litragem | OPERACIONAL | — |
| BASEPISCOFINSLIT | NUMBER(18,6) | Base PIS/COFINS por litragem | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Indica o Código da Situação Tributária Referente ao PIS/COFINS | OPERACIONAL | — |
| PERCMVAORIG | NUMBER(12,4) | Percentual de MVA Original para cálculo do MVA ajustado | OPERACIONAL | — |
| APLICREDBASEIVAPLIQ | VARCHAR2(1) | Aplicar redução base IVA preço liquido | OPERACIONAL | — |
| APLICREDBASEIVAPLIQBCR | VARCHAR2(1) | Aplicar redução base IVA preço liquido BCR | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Considerar a informação de PIS/COFINS retido na figura tributária. | OPERACIONAL | — |
| NUMLICENCAIMP | NUMBER(20,0) | Número da licença de importação. | OPERACIONAL | — |
| DTEMISSAOLICENCAIMP | DATE | Data de emissão da licença de importação | OPERACIONAL | — |
| DTVALIDADELICENCAIMP | DATE | Data de validade da licença de importação | OPERACIONAL | — |
| CODFUNCAUTORIZA | NUMBER(8,0) | Funcionário que autorizou incluir item no pedido | OPERACIONAL | — |
| DTAUTORIZACAO | DATE | Data da autorização para incluir item no pedido | OPERACIONAL | — |
| IPIPORVALOR | VARCHAR2(1) | IPI fixo por valor. | OPERACIONAL | — |
| CUSTOULTPEDCOMPRA | NUMBER(18,6) | Custo da última entrada pedido de compra. | OPERACIONAL | — |
| PERCCARGATRIBMEDIA | NUMBER(18,6) | Percentual de carga tributária média, utilizado no SEFAZ MT para calculo da substituição tributária | OPERACIONAL | — |
| BASEICMSANTECIPADO | NUMBER(18,6) | Base do ICMS Antecipado | OPERACIONAL | — |
| BASECREDPRESUMIDO | NUMBER(18,6) | Base do Crédito Presumido | OPERACIONAL | — |
| STATUS | VARCHAR2(2) | Status da movimentação do item: Gerencial ou Fiscal | OPERACIONAL | — |
| PERCSISCOMEXCUSTO | NUMBER(18,6) | Percentual Siscomex Custo | OPERACIONAL | — |
| VLSISCOMEXCUSTO | NUMBER(18,6) | Valor Siscomex Custo | OPERACIONAL | — |
| PERCADUANEIRACUSTO | NUMBER(18,6) | Percentual Despesa Aduaneira Custo | OPERACIONAL | — |
| VLADUANEIRACUSTO | NUMBER(18,6) | Valor Despesa Aduaneira Custo | OPERACIONAL | — |
| PERCOUTRASDESPIMPCUSTO | NUMBER(18,6) | Percentual Outras Despesas Importação Custo | OPERACIONAL | — |
| VLOUTRASDESPIMPCUSTO | NUMBER(18,6) | Valor Outras Despesas Importação Custo | OPERACIONAL | — |
| PERCOUTROSCUSTOSCUSTO | NUMBER(18,6) | Percentual Outros Custos Importação Custo | OPERACIONAL | — |
| VLOUTROSCUSTOSCUSTO | NUMBER(18,6) | Valor Outros Custos Importação Custo | OPERACIONAL | — |
| NUMDRAWBACK | VARCHAR2(20) | Número do ato concessório do regime DRAWBACK. | OPERACIONAL | — |
| CODFUNCALTER | NUMBER(8,0) | Código do funcionário que fez a alteração no pedido de compra, cadastro pela rotina 528 | OPERACIONAL | — |
| PERCFRETENFCUSTO | NUMBER(18,6) | Percentual de frete NF custo | OPERACIONAL | — |
| VLFRETENFCUSTO | NUMBER(18,6) | Valor do frete NF custo | OPERACIONAL | — |
| PERCSEGUROCUSTO | NUMBER(18,6) | Percentual de seguro NF custo | OPERACIONAL | — |
| VLSEGUROCUSTO | NUMBER(18,6) | Valor do seguro NF custo | OPERACIONAL | — |
| PERCCAPATAZIACUSTO | NUMBER(18,6) | Percentual de capatazia NF custo | OPERACIONAL | — |
| VLCAPATAZIACUSTO | NUMBER(18,6) | Valor da capatazia NF custo | OPERACIONAL | — |
| PERCDESPDENTRONFCUSTO | NUMBER(18,6) | INC\tPercentual de acréscimo NF custo | OPERACIONAL | — |
| VLDESPDENTRONFCUSTO | NUMBER(18,6) | INC\tValor do acréscimo NF custo | OPERACIONAL | — |
| VLIMPORTACAO | NUMBER(18,6) | Percentual imposto importação | OPERACIONAL | — |
| PERCSISCOMEX | NUMBER(18,6) | Percentual despesa SISCOMEX | OPERACIONAL | — |
| PERCADUANEIRA | NUMBER(18,6) | Percentual despesa aduaneira | OPERACIONAL | — |
| PERCOUTRASDESPIMP | NUMBER(18,6) | Percentual outras depesas importação | OPERACIONAL | — |
| USAPMCBASEST | VARCHAR2(1) | Usa PMC base ST | OPERACIONAL | — |
| PERCREDPMC | NUMBER(12,4) | Perc.redução PMC | OPERACIONAL | — |
| PERCOUTROSCUSTOS | NUMBER(18,6) | Percentual de outros custos do item de importação. | OPERACIONAL | — |
| VLOUTROSCUSTOS | NUMBER(18,6) | Valor de outros custos do item de importação. | OPERACIONAL | — |
| PERCCAPATAZIA | NUMBER(18,6) | Percentual da capatazia rateado entre os itens de importação. | OPERACIONAL | — |
| VLCAPATAZIA | NUMBER(18,6) | Valor da capatazia rateado entre os itens de importação. | OPERACIONAL | — |
| VLADUANEIRA | NUMBER(18,6) | Valor referente a despesas aduaneiras | OPERACIONAL | — |
| VLSISCOMEX | NUMBER(18,6) | Valor referente a despesas com SISCOMEX | OPERACIONAL | — |
| VLOUTRASDESPIMP | NUMBER(18,6) | Valor referente a outras despesas de importação | OPERACIONAL | — |
| VLBASEIPISUSPENSO | NUMBER(18,6) | Base do IPI suspenso | OPERACIONAL | — |
| VLIPISUSPENSO | NUMBER(18,6) | Valor do IPI suspenso | OPERACIONAL | — |
| PERCIPISUSPENSO | NUMBER(12,4) | Percentual do IPI suspenso | OPERACIONAL | — |
| QTMINSUGCOMPRA | NUMBER(22,8) | Quantidade mínima de compra calculo da sugestão de compra | OPERACIONAL | — |
| MULTIPLOCOMPRAS | NUMBER(18,6) | Quantidade multipla de compra calculo da sugestão de compra | OPERACIONAL | — |
| OBSITEM | VARCHAR2(500) | Quantidade multipla de compra calculo da sugestão de compra | OPERACIONAL | — |
| CODSITTRIBST | VARCHAR2(2) | Gravar o código da situação tributária st | OPERACIONAL | — |
| PERCICMSBASEICMSANTECIPADO | NUMBER(12,4) | Aliq. Para base do ICMS antecipado | OPERACIONAL | — |
| GERABASEPISCOFINSSEMALIQ | VARCHAR2(1) | Defina se deve gerar base de PIS/CONFINS mesmo quando não for informado aliquotas de PIS/CONFINS | OPERACIONAL | — |
| CALCCREDIPICONT | VARCHAR2(1) | Calcula crédito IPI custo contabil na importação | OPERACIONAL | — |
| APROVEITACREDICMSCONT | VARCHAR2(1) | Aproveita crédito ICMS custo contabil na importação | OPERACIONAL | — |
| APROVEITACREDPISCOFINSCONT | VARCHAR2(1) | Aproveita crédito PIS/COFINS custo contabil na importação | OPERACIONAL | — |
| CONSIISUSPENSOBASEICMS | VARCHAR2(1) | Considera II Suspenso base ICMS. | OPERACIONAL | — |
| CONSIPISUSPENSOBASEICMS | VARCHAR2(1) | Considera IPI Suspenso base ICMS. | OPERACIONAL | — |
| VLIISUSPENSO | NUMBER(18,6) | Valor do II Suspenso. | OPERACIONAL | — |
| VLALTERCUSTOENT | NUMBER(18,6) | Acréscmo no Custo da Última Entrada. | OPERACIONAL | — |
| CONSIDERASTNFCUSTO | VARCHAR2(1) | Considera ST NF  no Custo. | OPERACIONAL | — |
| CONSIDERASTGUIACUSTO | VARCHAR2(1) | Considera ST Guia no Custo. | OPERACIONAL | — |
| CONSIDERASTNFCUSTOCONT | VARCHAR2(1) | Considera ST NF no Custo Contábil. | OPERACIONAL | — |
| CONSIDERASTGUIACUSTOCONT | VARCHAR2(1) | Considera ST Guia no Custo Contábil. | OPERACIONAL | — |
| UTILIZABASEPISCOFINSSUSP | VARCHAR2(1) | Utiliza Base PIS/COFINS Suspenso. | OPERACIONAL | — |
| NUMFCI | VARCHAR2(36) | Ficha de Conteúdo de Importação. | OPERACIONAL | — |
| VLPARCELAIMPFCI | NUMBER(18,6) | Valor da Parcela Importada. | OPERACIONAL | — |
| PERCCONTEUDOIMPFCI | NUMBER(5,2) | Conteúdo de Importação. | OPERACIONAL | — |
| VLIMPORTACAOFCI | NUMBER(18,6) | Valor de Importação. | OPERACIONAL | — |
| CONTROLARFCI | VARCHAR2(1) | Controla Ficha de Conteúdo de Importação. | OPERACIONAL | — |
| QTDIGITADA | NUMBER(18,6) | Quantidade digitada pelo usúario. | OPERACIONAL | — |
| LOTELICIT | VARCHAR2(10) | Lote da licitação | OPERACIONAL | — |
| NUMEROITEMLICIT | NUMBER(9,0) | Número item licitação | OPERACIONAL | — |
| CUSTOULTPEDCOMPRASEMST | NUMBER(18,6) | Custo Ult.Pedido de Compra sem ST. | OPERACIONAL | — |
| PERCAFRMM | NUMBER(18,6) | Percentual de Adicional de Frete para a Renovação da Marinha Mercante | OPERACIONAL | — |
| VLAFRMM | NUMBER(18,6) | Valor do Adicional de Frete para a Renovação da Marinha Mercante | OPERACIONAL | — |
| PERCAFRMMCUSTO | NUMBER(18,6) | Percentual de Adicional de Frete para a Renovação da Marinha Mercante | OPERACIONAL | — |
| VLAFRMMCUSTO | NUMBER(18,6) | Valor do Adicional de Frete para a Renovação da Marinha Mercante | OPERACIONAL | — |
| PERCIVAICMANTECIP | NUMBER(12,4) | Percentual IVA ICMS Antecipado | OPERACIONAL | — |
| PERCALIQINTICMANTECIP | NUMBER(12,4) | Percentual Aliquota Interna ICMS Antecipado | OPERACIONAL | — |
| PERCALIQEXTICMANTECIP | NUMBER(12,4) | Percentual Aliquota Externa  ICMS Antecipado | OPERACIONAL | — |
| VLPISCALCDI | NUMBER(18,6) | Valor do PIS suspenso | OPERACIONAL | — |
| VLCOFINSCALCDI | NUMBER(18,6) | Valor do COFINS suspenso | OPERACIONAL | — |
| MOTIVO | VARCHAR2(60) | Motivo cancelamento | OPERACIONAL | — |
| CODPRODORIGEM | NUMBER(6,0) | Código produto origem na Importação. | OPERACIONAL | — |
| PERCBONIFIC | NUMBER(18,6) | % Bonificação Dinheiro | OPERACIONAL | — |
| VERBADINPORPERC | VARCHAR2(1) | Calcular verba dinheiro por percentual | OPERACIONAL | — |
| QTFATORCONVERSAO | NUMBER(6,2) | Permite alterar fator de conversão da importação xml. | OPERACIONAL | — |
| VLADICIONALBCICMSANTECIP | NUMBER(18,6) | Valor adicional base Icms Antecipado | OPERACIONAL | — |
| APLICPERCIVAPAUTAICMSANTECIP | VARCHAR2(1) | Aplica IVA sobre valor de pauta ICMS antecipado | OPERACIONAL | — |
| PERCICMSFRETEFOBICMSANTECIP | NUMBER(12,4) | % ICMS Frete FOB p/ calc.Icms Antecipado | OPERACIONAL | — |
| PERCMVAORIGICMSANTECIP | NUMBER(12,4) | % IVA Original ICMS Antecipado | OPERACIONAL | — |
| PERCCARGATRIBMEDIAICMSANTECIP | NUMBER(18,6) | % Carga Média tributária Icms Antecipado | OPERACIONAL | — |
| REDBASEIVAICMSANTECIP | NUMBER(18,6) | % Redução IVA Icms Antecipado | OPERACIONAL | — |
| REDBASEALIQEXTICMSANTECIP | NUMBER(18,6) | % Redução Aliquota externa ICMS Antecipado. | OPERACIONAL | — |
| PERCANTIDUMPING | NUMBER(18,6) | Percentual Antidumping DI | OPERACIONAL | — |
| VLANTIDUMPING | NUMBER(18,6) | Valor Antidumping DI | OPERACIONAL | — |
| PERCANTIDUMPINGCUSTO | NUMBER(18,6) | Percentual Antidumping Custo | OPERACIONAL | — |
| VLANTIDUMPINGCUSTO | NUMBER(18,6) | Valor Antidumping Custo | OPERACIONAL | — |
| OBS | VARCHAR2(500) | Observação do Item | OPERACIONAL | — |
| TIPOEMBALAGEMPEDIDO | VARCHAR2(1) | Representa a unidade em que o item foi digitado (Venda ou Master) | OPERACIONAL | — |
| MULTIMPLOUNIDADEMASTER | VARCHAR2(1) | Representa se a quantidade digitada é ou não multiplo da unidade master | OPERACIONAL | — |
| PESOLIQDI | NUMBER(12,6) | Peso Líquido calculo rateiro Importação | OPERACIONAL | — |
| CODFAB | VARCHAR2(30) | Código Fábrico Produto CIAP | OPERACIONAL | — |
| VLDESCICMSDIF | NUMBER(18,6) | Valor de ICMS diferido | OPERACIONAL | — |
| OBSBLOQUEIO | VARCHAR2(500) | Observação com o motivo do bloqueio | OPERACIONAL | — |
| NUMSEQCONTROLE | NUMBER(6,0) | Número sequencial utilizado no vinculo do controle de embarque e pedido master | OPERACIONAL | — |
| NUMPEDPRINC | NUMBER(10,0) | Número do pedido de compra principal. | OPERACIONAL | — |
| NUMPEDMASTERORIGEM | NUMBER(10,0) | Número do pedido master origem. | OPERACIONAL | — |
| NUMSEQORIGEM | NUMBER(6,0) | Número sequêncial do item de origem. | OPERACIONAL | — |
| VLSTOUTORGADO | NUMBER(18,6) | Valor de ST Outorgado | OPERACIONAL | — |
| PERCICMSDESONERACAO | NUMBER(12,4) | Percentual de ICMS Desoneração | OPERACIONAL | — |
| VLICMSDESONERACAO | NUMBER(18,6) | Valor de ICMS Desoneração | OPERACIONAL | — |
| PERACRESCIMOFUNCEP | NUMBER(12,4) | Percentual do Fundo de Combate a Pobreza ICMS | OPERACIONAL | — |
| VLACRESCIMOFUNCEP | NUMBER(18,6) | Valor do Fundo de Combate a Pobreza ICMS | OPERACIONAL | — |
| VLBASEFCPST | NUMBER(18,6) | Valor de base de calculo do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLBASEFCPICMS | NUMBER(18,6) | Valor da base de calculo do Fundo de Combate a Pobreza | OPERACIONAL | — |
| ALIQICMSFECP | NUMBER(12,4) | Percentual do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| USAMAIORVALORPARACALCULOICMS | VARCHAR2(1) | Usa maior valor para calculo do ICMS (Pauta de ICMS e preço de compra) | OPERACIONAL | — |
| USABASESTNOFCP | VARCHAR2(1) | Base FCP ST - Considera base do ST | OPERACIONAL | — |
| CODMOTIVOICMSDESONERADO | VARCHAR2(1) | Motivo desoneração suframa | OPERACIONAL | — |
| QTRESIDUO | NUMBER(20,6) | Quantidade de residuo do item | OPERACIONAL | — |
| USAICMSDESONERACAO | VARCHAR2(1) | Indica se o ICMS desonerado será aproveitado na nota | OPERACIONAL | — |
| ALIQICMSFECPSTGUIA | NUMBER(12,4) | Alíquota de FCP ST Guia | OPERACIONAL | — |
| VLFECPSTGUIA | NUMBER(18,6) | Valor de FCP ST Guia | OPERACIONAL | — |
| VLBASEFCPSTGUIA | NUMBER(18,6) | Base de FCP ST Guia | OPERACIONAL | — |
| BASEICMSBCR | NUMBER(18,6) | Base do ICMS substituto | OPERACIONAL | — |
| VLICMSBCR | NUMBER(18,6) | Valor do ICMS substituto | OPERACIONAL | — |
| VLBCFCPSTRET | NUMBER(18,6) | Base do FCP ST retido | OPERACIONAL | — |
| VLFCPSTRET | NUMBER(18,6) | Valor do FCP ST retido | OPERACIONAL | — |
| PERFCPSTRET | NUMBER(12,4) | Percentual do FCP ST retido | OPERACIONAL | — |
| USABASEREDICMSPRESUMIDO | VARCHAR2(1) | Utilizar Base Reduzida para Crédito Presumido | OPERACIONAL | — |
| QTTRANSITOTV10 | NUMBER(22,8) | Quantidade em transito com o tipo de venda igual a 10 - Transferência | OPERACIONAL | — |
| QTBLOQUEADA | NUMBER(20,6) | Quantidade bloqueada do item | OPERACIONAL | — |
| QTINDENIZ | NUMBER(20,6) | Quantidade indenizavel do item | OPERACIONAL | — |
| CODPRAZOENT | VARCHAR2(4) | Código do prazo de entrega | OPERACIONAL | — |
| USAPMPFBASEST | VARCHAR2(1) | Usa Preço Máximo Pessoa Física como Base de ST | OPERACIONAL | — |
| USAPFABBASEST | VARCHAR2(1) | Usa Preço de Fábrica como Base de ST | OPERACIONAL | — |
| PERCREDPMPF | NUMBER(12,4) | Alíquota de redução do Preço Máximo Pessoa Física | OPERACIONAL | — |
| PERCREDPFAB | NUMBER(12,4) | Alíquota de redução do Preço de Fábrica | OPERACIONAL | — |
| CALCULAPISCOFINSCOMIPI | VARCHAR2(1) | Considera IPI para cálculo PIS/COFINS | OPERACIONAL | — |
| USAMAIORVALORPARACALCULOIPI | VARCHAR2(1) | Considera maior entre Preço Líquido e Pauta IPI/Valor IPI | OPERACIONAL | — |
| PMERC | NUMBER(18,6) | PREÇO DE MERCADORIA | OPERACIONAL | — |
| REGIMEESPECIALBA | VARCHAR2(1) | Regime Especial BA | OPERACIONAL | — |
| REGIMEESPECIALPBMED | VARCHAR2(1) | REGIME ESPECIAL PB MED. | OPERACIONAL | — |
| USAPMPFBASESTMG | VARCHAR2(1) | Usa PMPF Base ST MG | OPERACIONAL | — |
| PLIQULTENT | NUMBER(18,6) | Preço de compra da última entrada. | OPERACIONAL | — |
| CODFIGURA | NUMBER(8,0) | Código figura tributária rotina 212. | OPERACIONAL | — |
| ALIQEFETIVAFEEF | NUMBER(12,4) | ALIQEFETIVAFEEF | OPERACIONAL | — |
| IVAFEEF | NUMBER(12,4) | PERC IVA FEEF | OPERACIONAL | — |
| ALIQINTERNAFEEF | NUMBER(12,4) | ALIQINTERNAFEEF | OPERACIONAL | — |
| ALIQEXTERNAFEEF | NUMBER(12,4) | ALIQEXTERNAFEEF | OPERACIONAL | — |
| PERCCREDALIQEXTERNAFEEF | NUMBER(12,4) | PERCCREDALIQEXTERNAFEEF | OPERACIONAL | — |
| PERCSTSAIDAFEEF | NUMBER(12,4) | PERCSTSAIDAFEEF | OPERACIONAL | — |
| PERCFEEF | NUMBER(12,4) | PERCENTUAL FEEF | OPERACIONAL | — |
| BASECALCSTFEEF | NUMBER(22,6) | BASECALCSTFEEF | OPERACIONAL | — |
| VLCALCFEEF | NUMBER(22,6) | VLCALCFEEF | OPERACIONAL | — |
| CODROTA | NUMBER(10,0) | Código da rota(PCROTACOMPRAC) vinculado ao produto | OPERACIONAL | [PCROTAEXP](../core/PCROTAEXP.md) (lógica) |
| CODFILIALPEDIDOCOMPRA | VARCHAR2(2) | Código da filial do primeiro pedido de compra (ORDEM 1) relacionado a (PCROTACOMPRAI) | OPERACIONAL | — |
| CODFILIALDESTINO | VARCHAR2(2) | Código da filial de destino da compra | OPERACIONAL | — |
| ORDEM | NUMBER(10,0) | Ordem sequencial relacionada ao CODROTA | OPERACIONAL | — |
| UTILIZAPMPFSTMG | VARCHAR2(1) | Usa PMPF ST MG | OPERACIONAL | — |
| PREDALIQCBS | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| SOMATOTALNF_CBSIBS | VARCHAR2(1) | Define se o valor do CBSIBS irá somar no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| SOMATOTALNF_IS | VARCHAR2(1) | Define se irá somar o valor do IS no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| VLIS | NUMBER(23,10) | Valor do Imposto Seletivo | OPERACIONAL | — |
| ALIQCBS | NUMBER(10,4) | Alíquota CBS | OPERACIONAL | — |
| ALIQEFETREGIBSMUN | NUMBER(7,4) | Valor da alíquota do IBS do Município | OPERACIONAL | — |
| ALIQIS | NUMBER(10,4) | Alíquota do Imposto Seletivo | OPERACIONAL | — |
| CCLASSTRIBIBSCBS | VARCHAR2(6) | CClassTrib IBS e CBS | OPERACIONAL | — |
| CCLASSTRIBIS | VARCHAR2(6) | Código de Classificação Tributária do Imposto Seletivo | OPERACIONAL | — |
| CCLASSTRIBREG | VARCHAR2(6) | Código de Classificação Tributária do IBS e CBS | OPERACIONAL | — |
| CSTIBSCBS | VARCHAR2(3) | CST de IBS e CBS | OPERACIONAL | — |
| CSTIS | VARCHAR2(3) | Código de Situação Tributária do Imposto Seletivo | OPERACIONAL | — |
| CSTTRIBREG | VARCHAR2(3) | Código de Situação Tributária do IBS e CBS | OPERACIONAL | — |
| IBSUF | NUMBER(7,4) | Alíquota do IBS de competência das UF | OPERACIONAL | — |
| PALIQEFETCBS | NUMBER(7,4) | Alíquota Efetiva da CBS que será aplicada a Base de Cálculo | OPERACIONAL | — |
| PALIQEFETIBSMUN | NUMBER(7,4) | Alíquota Efetiva do IBS de competência do Município que será aplicada a Base de Cálculo | OPERACIONAL | — |
| PALIQEFETIBSUF | NUMBER(7,4) | Alíquota Efetiva do IBS de competência das UF que será aplicada a Base de Cálculo | OPERACIONAL | — |
| PALIQEFETREGCBS | NUMBER(7,4) | Valor da alíquota da CBS | OPERACIONAL | — |
| PALIQEFETREGIBSUF | NUMBER(7,4) | Valor da alíquota do IBS da UF | OPERACIONAL | — |
| PCBGCOMPRAGOV | NUMBER(7,4) | Alíquota da CBS para compra governamental | OPERACIONAL | — |
| PIBSMUN | NUMBER(7,4) | Alíquota do IBS de competência dos municípios | OPERACIONAL | — |
| PIBSMUNCOMPRAGOV | NUMBER(7,4) | Alíquota do IBS de competência do Município para compra governamental | OPERACIONAL | — |
| PIBSUFCOMPRAGOV | NUMBER(7,4) | Alíquota do IBS de competência do Estado para compra governamental | OPERACIONAL | — |
| PREDALIQIBSMUN | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| PREDALIQIBSUF | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| VCBSCOMPRAGOV | NUMBER(23,10) | Valor do Tributo da CBS calculado para compra governamental | OPERACIONAL | — |
| VIBSMUN | NUMBER(23,10) | Valor do IBS de competência do Município | OPERACIONAL | — |
| VIBSMUNCOMPRAGOV | NUMBER(23,10) | Valor do Tributo do IBS do Município calculado para compra governamental | OPERACIONAL | — |
| VIBSUF | NUMBER(23,10) | Valor do IBS de competência da UF | OPERACIONAL | — |
| VIBSUFCOMPRAGOV | NUMBER(23,10) | Valor do Tributo do IBS da UF calculado para compra governamental | OPERACIONAL | — |
| VLBASEIBSCBS | NUMBER(23,10) | Base de cálculo para IBS CBS | OPERACIONAL | — |
| VLBASEIS | NUMBER(23,10) | Valor da Base de Cálculo do Imposto Seletivo | OPERACIONAL | — |
| VLCBS | NUMBER(23,10) | Valor da CBS | OPERACIONAL | — |
| VTRIBREGCBS | NUMBER(23,10) | Valor do Tributo da CBS | OPERACIONAL | — |
| VTRIBREGIBSMUN | NUMBER(23,10) | Valor do Tributo do IBS do Município | OPERACIONAL | — |
| VTRIBREGIBSUF | NUMBER(23,10) | Valor do Tributo do IBS da UF | OPERACIONAL | — |
| VLIBS | NUMBER(23,10) | SOMA DO VALOR IBSUF E IBSMUN | OPERACIONAL | — |
| VDIFCBS | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PDIFCBS | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| VDIFIBSMUN | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PDIFIBSMUN | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| ALIQESPECIFICAIS | NUMBER(10,4) | Alíquota específica por unidade de medida apropriada | OPERACIONAL | — |
| VDIFIBSUF | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PDIFIBSUF | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
