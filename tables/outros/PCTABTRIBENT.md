# 📊 Tabela: PCTABTRIBENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| UFORIGEM | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| UFDESTINO | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PERCCREDICMPRESUMIDO | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERICMSANTECIPADO | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLICMSANTECIPADO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERIPI | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCIVA | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCALIQINT | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCALIQEXT | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLCREDPIS | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCREDICMS | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCICMRED | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCSUFRAMA | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLSUFRAMA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCREDPRESUMIDO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLADICIONALBCST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCOUTRASDESP | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCICM | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCBASEREDENT | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| VLPAUTA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCFRETE | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCFRETEFOB | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLFRETEPORKG | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCDESPFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCDESPADICIONAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLIPIPORKG | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODFISCALENT | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFISCALENTBONIFIC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFISCALENTSR | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PERCBASEREDST | NUMBER(18,6) | Será utilizado para o cálculo de redução de base de ST (rotina 209). | OPERACIONAL | — |
| APLICPERCIVAPAUTA | VARCHAR2(1) | Determina se o valor de IVA será agregado no valor da paula (rotina 209). | OPERACIONAL | — |
| REDBASEIVA | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo de Substituição Tributária na Entrada. | OPERACIONAL | — |
| REDBASEALIQEXT | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo da Aliquota Externa ref a substituição Tributária na Entrada. | OPERACIONAL | — |
| TIPOCALCST | VARCHAR2(1) | Indica o tipo de cálculo do ST: NF, Guia ou Ambas. | OPERACIONAL | — |
| VLFRETE | NUMBER(12,6) | Sem descrição | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| VLPAUTAICMSANTEC | NUMBER(18,6) | Valor da pauta utilizado no calculo do ICMS antecipado. | OPERACIONAL | — |
| REDBASEALIQEXTBCR | NUMBER(18,6) | Indica a redução base BCR. | OPERACIONAL | — |
| PERCALIQEXTBCR | NUMBER(12,4) | Indica a aliquota Externa BCR. | OPERACIONAL | — |
| PERCALIQINTBCR | NUMBER(12,4) | Indica a aliquota Interna BCR. | OPERACIONAL | — |
| VLADICIONALBCSTBCR | NUMBER(18,6) | Indica o valor Adicional Base BCR. | OPERACIONAL | — |
| VLPAUTABCR | NUMBER(18,6) | Indica o valor pauta BCR. | OPERACIONAL | — |
| REDBASEIVABCR | NUMBER(18,6) | Indica a redução base IVA BCR. | OPERACIONAL | — |
| PERCIVABCR | NUMBER(12,4) | Indica o % IVA BCR. | OPERACIONAL | — |
| CALCCREDIPI | VARCHAR2(1) | Calcular Custo com Crédito de IPI (Compra). | OPERACIONAL | — |
| PERCREDICMS | NUMBER(12,4) | Indica o percentual de crédito ICMS. | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Indica percentual de COFINS. | OPERACIONAL | — |
| VLCREDCOFINS | NUMBER(18,6) | Indica o valor crédito COFINS | OPERACIONAL | — |
| CODFISCALENTTRANSF | NUMBER(4,0) | Indica o código fiscal de entrada por transferência. | OPERACIONAL | — |
| PERCICMSFRETEFOBST | NUMBER(12,4) | Percentual de crédito de ICMS sobre o valor Frete FOB, utilizado no calculo do ST | OPERACIONAL | — |
| PERCICMSFRETEFOBSTBCR | NUMBER(12,4) | Percentual de crédito de ICMS sobre o valor Frete FOB, utilizado no calculo do STBCR | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Verifica se o PIS/COFINS e retido. | OPERACIONAL | — |
| PERCDESPFORANF | NUMBER(12,4) | Indica o percentual de despesa fora da nota. | OPERACIONAL | — |
| CODFISCALCONSIG | NUMBER(10,0) | Indica o código fiscal por UF entrada por consiganação. | OPERACIONAL | — |
| VLPAUTAICMS | NUMBER(18,6) | Indica o valor de pauta ICMS. | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(8,4) | Indica o percentual de diferença de alíquota. | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Indica o valor da diferença de alíquota. | OPERACIONAL | — |
| CODFISCALCONSIGFAT | NUMBER(10,0) | Indica o código fiscal compra produto consignação. | OPERACIONAL | — |
| PERCSEGURO | NUMBER(12,4) | Indica o percentual de seguro. | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Indica o valor do seguro. | OPERACIONAL | — |
| PERCDESPDENTRONF | NUMBER(12,4) | Indica o percentual outras despesa na NF. | OPERACIONAL | — |
| VLDESPDENTRONF | NUMBER(18,6) | Indica o Valor outras despesas na NF. | OPERACIONAL | — |
| PERCALIQEXTGUIA | NUMBER(12,4) | Percentual da alíquota externa para calculo do ST Guia. | OPERACIONAL | — |
| VLPAUTAIPI | NUMBER(18,6) | Informar valor da pauta do IPI na tabela PCTABTRIBENT. | OPERACIONAL | — |
| SITTRIBUTDEVFORNEC | VARCHAR2(3) | SITUAÇÃO TRIBUTARIA DEVOLUÇÃO FORNECEDOR | OPERACIONAL | — |
| CODFISCALDEVFORNEC | NUMBER(8,0) | CFOP DEVOLUÇÃO FORNECEDOR | OPERACIONAL | — |
| APLICREDBASEIVAPLIQ | VARCHAR2(1) | Aplicar redução base IVA preço liquido | OPERACIONAL | — |
| APLICREDBASEIVAPLIQBCR | VARCHAR2(1) | Aplicar redução base IVA preço liquido BCR | OPERACIONAL | — |
| PERCMVAORIG | NUMBER(12,4) | Percentual de MVA Original para cálculo do MVA ajustado | OPERACIONAL | — |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código da figura tributária para cálculo do PIS/COFINS | OPERACIONAL | — |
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
| CODEXCECAOPISCOFINS | NUMBER(6,0) | Código da exceção PIS/COFINS | CHAVE ESTRANGEIRA (FK) | [PCEXPISCOFINS](../fiscal/PCEXPISCOFINS.md) |
| PERCCARGATRIBMEDIA | NUMBER(18,6) | Percentual de carga tributária média, utilizado no SEFAZ MT para calculo da substituição tributária | OPERACIONAL | — |
| IPIPORVALOR | VARCHAR2(1) | Define se o produto utiliza IPI com valor fixo | OPERACIONAL | — |
| GERABASEPISCOFINSSEMALIQ | VARCHAR2(1) | Defina se deve gerar base de PIS/CONFINS mesmo quando não for informado aliquotas de PIS/CONFINS | OPERACIONAL | — |
| CODSITTRIBST | VARCHAR2(2) | GRAVAR O CÓDIGO DA SITUAÇÃO TRIBUTÁRIA ST | OPERACIONAL | — |
| CODFUNCCAD | NUMBER(8,0) | Código do Empregado que Cadastrou | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do Cadastro | OPERACIONAL | — |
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
| CODCEST | VARCHAR2(7) | Sem descrição | OPERACIONAL | — |
| CODCESTDEV | VARCHAR2(7) | Sem descrição | OPERACIONAL | — |
| PERCFUNCEP | NUMBER(18,6) | Percentual de FUNCEP | OPERACIONAL | — |
| PERCFECP | NUMBER(18,6) | Percentual de FECP | OPERACIONAL | — |
| PERCIVA2 | NUMBER(12,4) | Alíquota de ST Outorgado | OPERACIONAL | — |
| CODFISCALBENEFICSAIDA | NUMBER(10,0) | CFOP saída para beneficiamento | OPERACIONAL | — |
| CODFISCALBENEFICRETORNO | NUMBER(10,0) | CFOP remessa de retorno da materia prima | OPERACIONAL | — |
| CODFISCALBENEFICENTRADA | NUMBER(10,0) | CFOP entrada de produto acabado | OPERACIONAL | — |
| SITTRIBUTBENEFICSAIDA | VARCHAR2(3) | SITTRIBUT saída para beneficiamento | OPERACIONAL | — |
| SITTRIBUTBENEFICRETORNO | VARCHAR2(3) | SITTRIBUT remessa de retorno da materia prima | OPERACIONAL | — |
| SITTRIBUTBENEFICENTRADA | VARCHAR2(3) | SITTRIBUT entrada de produto acabado | OPERACIONAL | — |
| PERCICMSDESONERACAO | NUMBER(12,4) | Percentual de ICMS Desoneração | OPERACIONAL | — |
| CODFISCALREMENTFUT | NUMBER(10,0) | Cod.Fiscal Remessa Entrega Futura | OPERACIONAL | — |
| CODFISCALENTENTFUT | NUMBER(10,0) | Cod.Fiscal Entrada Entrega futura | OPERACIONAL | — |
| SITTRIBUTENTFUT | VARCHAR2(3) | Sit.Tribut. Entrega Futura | OPERACIONAL | — |
| USAMAIORVALORPARACALCULOICMS | VARCHAR2(1) | Usa maior valor para calculo do ICMS (Pauta de ICMS e preço de compra) | OPERACIONAL | — |
| USABASESTNOFCP | VARCHAR2(1) | Base FCP ST - Considera base do ST | OPERACIONAL | — |
| USAICMSDESONERACAO | VARCHAR2(1) | Indica se o ICMS desonerado será aproveitado na nota | OPERACIONAL | — |
| USABASEREDICMSPRESUMIDO | VARCHAR2(1) | Utilizar Base Reduzida para Crédito Presumido | OPERACIONAL | — |
| USAMAIORVALORPARACALCULOIPI | VARCHAR2(1) | Considera maior entre Preço Líquido e Pauta IPI/Valor IPI | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
