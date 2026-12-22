# 📊 Tabela: PCTRIBFIGURA

> **Descrição (Oracle):** Tabela de figura tributária

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFIGURA | NUMBER(8,0) | Código figura tributária. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição da figura. | OPERACIONAL | — |
| PERCCREDICMPRESUMIDO | NUMBER(8,4) | %Créd.ICMS Presumido. | OPERACIONAL | — |
| VLCREDPRESUMIDO | NUMBER(18,6) | Vlr.Créd. ICMS Presumido. | OPERACIONAL | — |
| VLICMSANTECIPADO | NUMBER(18,6) | Vlr.ICMS Antecipado. | OPERACIONAL | — |
| PERICMSANTECIPADO | NUMBER(12,4) | %ICMS Antecipado. | OPERACIONAL | — |
| VLPAUTAICMSANTEC | NUMBER(18,6) | Vlr. Pauta ICMS Antecipado. | OPERACIONAL | — |
| CALCCREDIPI | VARCHAR2(1) | Calcula crédito de IPI. | OPERACIONAL | — |
| PERIPI | NUMBER(12,4) | %IPI. | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Vlr.IPI. | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | %ST NF. | OPERACIONAL | — |
| VLIPIPORKG | NUMBER(18,6) | Vlr.IPI por KG. | OPERACIONAL | — |
| TIPOCALCST | VARCHAR2(1) | Tipo de calculo do ST. | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Vlr. ST NF. | OPERACIONAL | — |
| PERCIVA | NUMBER(12,4) | %IVA. | OPERACIONAL | — |
| REDBASEIVA | NUMBER(18,6) | %Redução base IVA. | OPERACIONAL | — |
| PERCBASEREDST | NUMBER(18,6) | %Redução Base ST. | OPERACIONAL | — |
| VLPAUTA | NUMBER(18,6) | Vlr Pauta ST. | OPERACIONAL | — |
| VLADICIONALBCST | NUMBER(18,6) | Vlr Adicional B.Calc. ST. | OPERACIONAL | — |
| PERCALIQINT | NUMBER(12,4) | %Alíquota Interna. | OPERACIONAL | — |
| PERCALIQEXT | NUMBER(12,4) | %Alíquota Externa. | OPERACIONAL | — |
| REDBASEALIQEXT | NUMBER(18,6) | %Redução base Alíq. Externa. | OPERACIONAL | — |
| PERCALIQEXTGUIA | NUMBER(12,4) | %Alíquota Externa ST Guia. | OPERACIONAL | — |
| APLICPERCIVAPAUTA | VARCHAR2(1) | Aplica %IVA sobre a Pauta ST. | OPERACIONAL | — |
| PERCICMSFRETEFOBST | NUMBER(12,4) | %ICMS Frete Fob sobre o ST. | OPERACIONAL | — |
| PERCDESPADICIONAL | NUMBER(18,6) | %Desp. Adicional. | OPERACIONAL | — |
| PERCIVABCR | NUMBER(12,4) | %IVA - BCR. | OPERACIONAL | — |
| REDBASEIVABCR | NUMBER(18,6) | %Redução base IVA - BCR. | OPERACIONAL | — |
| VLPAUTABCR | NUMBER(18,6) | Vlr Pauta ST - BCR. | OPERACIONAL | — |
| REDBASEALIQEXTBCR | NUMBER(18,6) | %Redução base Alíq. Externa - BCR. | OPERACIONAL | — |
| VLADICIONALBCSTBCR | NUMBER(18,6) | Vlr Adicional B.Calc. ST. - BCR. | OPERACIONAL | — |
| PERCALIQINTBCR | NUMBER(12,4) | %Alíquota Interna - BCR. | OPERACIONAL | — |
| PERCALIQEXTBCR | NUMBER(12,4) | %Alíquota Externa - BCR. | OPERACIONAL | — |
| PERCICMSFRETEFOBSTBCR | NUMBER(12,4) | %ICMS Frete Fob sobre o ST - BCR. | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | PIS/COFINS Retido. | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | %PIS. | OPERACIONAL | — |
| VLCREDPIS | NUMBER(18,6) | Vlr.Crédito PIS. | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | %COFINS. | OPERACIONAL | — |
| VLCREDICMS | NUMBER(18,6) | Vlr.Crédito COFINS. | OPERACIONAL | — |
| VLPAUTAICMS | NUMBER(18,6) | Vlr.Pauta ICMS. | OPERACIONAL | — |
| PERCICM | NUMBER(12,4) | %ICMS. | OPERACIONAL | — |
| PERCREDICMS | NUMBER(12,4) | %Crédito ICMS. | OPERACIONAL | — |
| PERCICMRED | NUMBER(12,4) | %Redução ICMS. | OPERACIONAL | — |
| PERCBASEREDENT | NUMBER(10,4) | . | OPERACIONAL | — |
| PERCSUFRAMA | NUMBER(12,4) | %SUFRAMA. | OPERACIONAL | — |
| VLSUFRAMA | NUMBER(18,6) | Vlr.SUFRAMA. | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(8,4) | %Diferença de alíquotas. | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Vlr.Diferença de alíquotas. | OPERACIONAL | — |
| PERCFRETE | NUMBER(18,6) | %Frete CIF. | OPERACIONAL | — |
| VLFRETE | NUMBER(12,6) | Vlr.Frete CIF. | OPERACIONAL | — |
| PERCFRETEFOB | NUMBER(18,6) | %Frete FOB. | OPERACIONAL | — |
| VLFRETEPORKG | NUMBER(18,6) | Vlr.Frete FOB. | OPERACIONAL | — |
| PERCDESPDENTRONF | NUMBER(12,4) | %Desp.Dentro da NF. | OPERACIONAL | — |
| VLDESPDENTRONF | NUMBER(18,6) | Vlr.Desp.Dento da NF. | OPERACIONAL | — |
| PERCSEGURO | NUMBER(12,4) | %Seguro. | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Vlr.Seguro. | OPERACIONAL | — |
| PERCDESPFORANF | NUMBER(12,4) | %Desp.Fora da NF. | OPERACIONAL | — |
| PERCDESPFIN | NUMBER(18,6) | Vlr.Desp.Fora da NF. | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situação Tributária. | OPERACIONAL | — |
| CODFISCALENT | NUMBER(8,0) | Cód.Fiscal - Entrada. | CHAVE ESTRANGEIRA (FK) | [PCCFO](../outros/PCCFO.md) |
| CODFISCALENTBONIFIC | NUMBER(8,0) | Cód.Fiscal - Entrada bonificação. | CHAVE ESTRANGEIRA (FK) | [PCCFO](../outros/PCCFO.md) |
| CODFISCALENTSR | NUMBER(8,0) | Cód.Fiscal - Entrada simples remessa. | CHAVE ESTRANGEIRA (FK) | [PCCFO](../outros/PCCFO.md) |
| CODFISCALENTTRANSF | NUMBER(8,0) | Cód.Fiscal - Entrada transferência. | CHAVE ESTRANGEIRA (FK) | [PCCFO](../outros/PCCFO.md) |
| CODFISCALCONSIG | NUMBER(8,0) | Cód.Fiscal - Entrada consignação. | CHAVE ESTRANGEIRA (FK) | [PCCFO](../outros/PCCFO.md) |
| CODFISCALCONSIGFAT | NUMBER(8,0) | Cód.Fiscal - Entrada consig.fatura. | CHAVE ESTRANGEIRA (FK) | [PCCFO](../outros/PCCFO.md) |
| DTCADASTRO | DATE | Data de cadastro. | OPERACIONAL | — |
| PERPISIMP | NUMBER(8,2) | Valor percentual do PIS que incide sobre a mercadoria de importação. | OPERACIONAL | — |
| PERCOFINSIMP | NUMBER(8,2) | Valor percentual do COFINS que incide sobre a mercadoria de importação. | OPERACIONAL | — |
| PERCIMPORTACAO | NUMBER(8,2) | Valor percentual do Imposto de Importação (II) que incide sobre a mercadoria de importação. | OPERACIONAL | — |
| PERCICMSDIFERIDO | NUMBER(8,4) | Valor percentual do ICMS Diferido que incide sobre a mercadoria de importação. | OPERACIONAL | — |
| PERCDESCICMSDIF | NUMBER(8,4) | Valor percentual do desconto do ICMS Diferido que incide sobre a mercadoria de importação. | OPERACIONAL | — |
| VLPAUTAIPI | NUMBER(18,6) | Valor da pauta do IPI na tabela PCTRIBFIGURA. | OPERACIONAL | — |
| SITTRIBUTDEVFORNEC | VARCHAR2(3) | SITUAÇÃO TRIBUTARIA DEVOLUÇÃO FORNECEDOR | OPERACIONAL | — |
| CODFISCALDEVFORNEC | NUMBER(8,0) | CFOP DEVOLUÇÃO FORNECEDOR | OPERACIONAL | — |
| VLIPIIMP | NUMBER(12,6) | Valor do IPI fixo por unidade de compra nas entradas de Importação | OPERACIONAL | — |
| APLICREDBASEIVAPLIQ | VARCHAR2(1) | Aplicar redução base IVA preço liquido | OPERACIONAL | — |
| APLICREDBASEIVAPLIQBCR | VARCHAR2(1) | Aplicar redução base IVA preço liquido BCR | OPERACIONAL | — |
| PERCMVAORIG | NUMBER(12,4) | Percentual de MVA Original para cálculo do MVA ajustado | OPERACIONAL | — |
| VLPAUTAPISCOFINS | NUMBER(18,6) | Valor pauta PIS/COFINS | OPERACIONAL | — |
| USAPISCOFINSLIT | VARCHAR2(1) | Usa PIS/COFINS por litragem | OPERACIONAL | — |
| BASEPISCOFINSLIT | NUMBER(18,6) | Base PIS/COFINS por litragem | OPERACIONAL | — |
| VLPISLIT | NUMBER(18,6) | Valor PIS por litragem | OPERACIONAL | — |
| VLCOFINSLIT | NUMBER(18,6) | Valor COFINS por litragem | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Indica o Código da Situação Tributária Referente ao PIS/COFINS | OPERACIONAL | — |
| CODFISCALENTTV9 | NUMBER(8,0) | Apresenta o Código fiscal de entrada TV9 | OPERACIONAL | — |
| GERAICMSLIVROFISCALDEVFORNEC | VARCHAR2(1) | Gerar icms livro fiscal na devolução fornecedor | OPERACIONAL | — |
| CODSITTRIBPISCOFINSDEV | NUMBER(3,0) | Código Situação Tributaria PIS/COFINS devolução | OPERACIONAL | — |
| SITTRIBUTENT | VARCHAR2(3) | Código situação tributaria entrada | OPERACIONAL | — |
| SITTRIBUTDEV | VARCHAR2(3) | Código situação tributaria devolucao | OPERACIONAL | — |
| PERCCARGATRIBMEDIA | NUMBER(18,6) | Percentual de carga tributária média, utilizado no SEFAZ MT para calculo da substituição tributária | OPERACIONAL | — |
| IPIPORVALOR | VARCHAR2(1) | Define se o produto utiliza IPI com valor fixo | OPERACIONAL | — |
| CALCCREDIPICONT | VARCHAR2(1) | Calcula crédito IPI custo contabil na importação | OPERACIONAL | — |
| GERABASEPISCOFINSSEMALIQ | VARCHAR2(1) | Defina se deve gerar base de PIS/CONFINS mesmo quando não for informado aliquotas de PIS/CONFINS | OPERACIONAL | — |
| PERCICMSBASEICMSANTECIPADO | NUMBER(12,4) | Aliq. Para base do ICMS antecipado | OPERACIONAL | — |
| CODSITTRIBST | VARCHAR2(2) | GRAVAR O CÓDIGO DA SITUAÇÃO TRIBUTÁRIA ST | OPERACIONAL | — |
| PERCIPISUSPENSO | NUMBER(12,4) | Percentual do IPI suspenso | OPERACIONAL | — |
| VLIPISUSPENSO | NUMBER(18,6) | Valor do IPI suspenso | OPERACIONAL | — |
| CONSIISUSPENSOBASEICMS | VARCHAR2(1) | Considera II Suspenso base ICMS. | OPERACIONAL | — |
| CONSIPISUSPENSOBASEICMS | VARCHAR2(1) | Considera IPI Suspenso base ICMS. | OPERACIONAL | — |
| CODFISCALCOCOMPRA | NUMBER(8,0) | CFOP Compra e Ordem - Compra | OPERACIONAL | — |
| CODFISCALCOREMESSA | NUMBER(8,0) | CFOP Compra e Ordem - Remessa | OPERACIONAL | — |
| PERCIVAICMANTECIP | NUMBER(12,4) | Percentual IVA ICMS Antecipado | OPERACIONAL | — |
| PERCALIQINTICMANTECIP | NUMBER(12,4) | Percentual Aliquota Interna ICMS Antecipado | OPERACIONAL | — |
| PERCALIQEXTICMANTECIP | NUMBER(12,4) | Percentual Aliquota Externa  ICMS Antecipado | OPERACIONAL | — |
| CODFISCALENTOPLOG | NUMBER(8,0) | Código Fiscal Entrada Transf. Operador Logístico | OPERACIONAL | — |
| CODFISCALDEVOPLOG | NUMBER(8,0) | Código Fiscal Devolução Transf. Operador Logístico | OPERACIONAL | — |
| VLADICIONALBCICMSANTECIP | NUMBER(18,6) | Valor adicional base Icms Antecipado | OPERACIONAL | — |
| APLICPERCIVAPAUTAICMSANTECIP | VARCHAR2(1) | Aplica IVA sobre valor de pauta ICMS antecipado | OPERACIONAL | — |
| PERCICMSFRETEFOBICMSANTECIP | NUMBER(12,4) | % ICMS Frete FOB p/ calc.Icms Antecipado | OPERACIONAL | — |
| PERCMVAORIGICMSANTECIP | NUMBER(12,4) | % IVA Original ICMS Antecipado | OPERACIONAL | — |
| PERCCARGATRIBMEDIAICMSANTECIP | NUMBER(18,6) | % Carga Média tributária Icms Antecipado | OPERACIONAL | — |
| REDBASEIVAICMSANTECIP | NUMBER(18,6) | % Redução IVA Icms Antecipado | OPERACIONAL | — |
| REDBASEALIQEXTICMSANTECIP | NUMBER(18,6) | % Redução Aliquota externa ICMS Antecipado. | OPERACIONAL | — |
| GERAICMSLIVROFISCALENT | VARCHAR2(1) | Gera ICMS no Livro fiscal | OPERACIONAL | — |
| PERCIISUSPENSO | NUMBER(8,4) | Percentual II Suspenso | OPERACIONAL | — |
| PERCOFINSCALCDI | NUMBER(8,4) | Percentual CODFINS Suspenso | OPERACIONAL | — |
| PERPISCALCDI | NUMBER(8,4) | Percentual PIS Suspenso | OPERACIONAL | — |
| UTILIZACREDREDPISCOFINS | VARCHAR2(1) | Utiliza aliq. PIS/COFINS Suspenso | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Sem descrição | OPERACIONAL | — |
| CODCESTDEV | VARCHAR2(7) | Sem descrição | OPERACIONAL | — |
| PERCFUNCEP | NUMBER(18,6) | Percentual de FUNCEP | OPERACIONAL | — |
| PERCFECP | NUMBER(18,6) | Percentual de FECP | OPERACIONAL | — |
| CODFISCALREMENTFUT | NUMBER(10,0) | Cod.Fiscal Remessa Entrega Futura | OPERACIONAL | — |
| CODFISCALENTENTFUT | NUMBER(10,0) | Cod.Fiscal Entrada Entrega futura | OPERACIONAL | — |
| SITTRIBUTENTFUT | VARCHAR2(3) | Sit.Tribut. Entrega Futura | OPERACIONAL | — |
| PERCIVA2 | NUMBER(12,4) | Alíquota de ST Outorgado | OPERACIONAL | — |
| CODFISCALBENEFICSAIDA | NUMBER(10,0) | CFOP saída para beneficiamento | OPERACIONAL | — |
| CODFISCALBENEFICRETORNO | NUMBER(10,0) | CFOP remessa de retorno da materia prima | OPERACIONAL | — |
| CODFISCALBENEFICENTRADA | NUMBER(10,0) | CFOP entrada de produto acabado | OPERACIONAL | — |
| SITTRIBUTBENEFICSAIDA | VARCHAR2(3) | SITTRIBUT saída para beneficiamento | OPERACIONAL | — |
| SITTRIBUTBENEFICRETORNO | VARCHAR2(3) | SITTRIBUT remessa de retorno da materia prima | OPERACIONAL | — |
| SITTRIBUTBENEFICENTRADA | VARCHAR2(3) | SITTRIBUT entrada de produto acabado | OPERACIONAL | — |
| PERCICMSDESONERACAO | NUMBER(12,4) | Percentual de ICMS Desoneração | OPERACIONAL | — |
| USAMAIORVALORPARACALCULOICMS | VARCHAR2(1) | Usa maior valor para calculo do ICMS (Pauta de ICMS e preço de compra) | OPERACIONAL | — |
| USABASESTNOFCP | VARCHAR2(1) | Base FCP ST - Considera base do ST | OPERACIONAL | — |
| USAICMSDESONERACAO | VARCHAR2(1) | Indica se o ICMS desonerado será aproveitado na nota | OPERACIONAL | — |
| USABASEREDICMSPRESUMIDO | VARCHAR2(1) | Utilizar Base Reduzida para Crédito Presumido | OPERACIONAL | — |
| USAMAIORVALORPARACALCULOIPI | VARCHAR2(1) | Considera maior entre Preço Líquido e Pauta IPI/Valor IPI | OPERACIONAL | — |
| ALIQEFETIVAFEEF | NUMBER(12,4) | Aliq. Efetiva Feef. | OPERACIONAL | — |
| IVAFEEF | NUMBER(12,4) | Iva Feef. | OPERACIONAL | — |
| ALIQINTERNAFEEF | NUMBER(12,4) | Aliq. Interna Feef. | OPERACIONAL | — |
| ALIQEXTERNAFEEF | NUMBER(12,4) | Aliq. Externa Feef. | OPERACIONAL | — |
| PERCCREDALIQEXTERNAFEEF | NUMBER(12,4) | Percentual de credito de aliq. externa Feef. | OPERACIONAL | — |
| PERCSTSAIDAFEEF | NUMBER(12,4) | Percentual ST saida Feef. | OPERACIONAL | — |
| PERCFEEF | NUMBER(12,4) | Percentual Feef. | OPERACIONAL | — |
| CALCIPILITRAGEM | VARCHAR2(1) | Calcular IPI por litragem | OPERACIONAL | — |
| VLIPILITRAGEM | NUMBER(22,10) | Valor de IPI por litragem | OPERACIONAL | — |
| USASYSTAX | VARCHAR2(1) | Usa SYSTAX | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
