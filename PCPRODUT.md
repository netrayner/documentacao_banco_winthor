# 📊 Tabela: PCPRODUT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(12) | Sem descrição | OPERACIONAL | — |
| UNIDADE | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| PESOLIQ | NUMBER(12,6) | Sem descrição | OPERACIONAL | — |
| PESOBRUTO | NUMBER(12,6) | Sem descrição | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| PCOMINT1 | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| TEMREPOS | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| QTUNIT | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| PCOMREP1 | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| PCOMEXT1 | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DTCADASTRO | DATE | Sem descrição | OPERACIONAL | — |
| VOLUME | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Sem descrição | OPERACIONAL | — |
| CLASSE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| LASTROPAL | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| ALTURAPAL | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| QTTOTPAL | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| PRAZOVAL | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| QTUNITCX | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| REVENDA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| FOLHAROSTO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Sem descrição | OPERACIONAL | — |
| MODULO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| RUA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| APTO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DTULTALTCOM | DATE | Data da ultima alteração de comissão. | OPERACIONAL | — |
| CAMPANHA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODPRODPRINC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| OBS2 | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| PERCIPI | NUMBER(14,4) | Sem descrição | OPERACIONAL | — |
| UNIDADEMASTER | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CORREDOR | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| LARGURAM3 | NUMBER(10,6) | Largura do produto na norma pallete. | OPERACIONAL | — |
| ALTURAM3 | NUMBER(10,6) | Altura do produto na norma pallete. | OPERACIONAL | — |
| COMPRIMENTOM3 | NUMBER(10,6) | Comprimento do produto na norma pallete. | OPERACIONAL | — |
| TIPORESTRICAO | VARCHAR2(1) | Tipo de restição para venda e separação de mercadoria. | OPERACIONAL | — |
| QTTOTPALFRAC | NUMBER(6,2) | Quantidade total pallete orçado. | OPERACIONAL | — |
| DV | NUMBER(1,0) | Sem descrição | OPERACIONAL | — |
| CLASSEVENDA | VARCHAR2(1) | Clase venda do produto. | OPERACIONAL | — |
| CLASSEMC | VARCHAR2(1) | Classe margem do produto | OPERACIONAL | — |
| CLASSEESTOQUE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CLASSECOMPRA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERICM | NUMBER(12,4) | Descricao coluna PERICM | OPERACIONAL | — |
| PERCDESC | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCBON | NUMBER(14,4) | Sem descrição | OPERACIONAL | — |
| PERCFRETE | NUMBER(14,4) | Sem descrição | OPERACIONAL | — |
| MOEDA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTDOLAR | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DESCRICAO1 | VARCHAR2(45) | Sem descrição | OPERACIONAL | — |
| DESCRICAO2 | VARCHAR2(45) | Sem descrição | OPERACIONAL | — |
| DESCRICAO3 | VARCHAR2(45) | Sem descrição | OPERACIONAL | — |
| DESCRICAO4 | VARCHAR2(45) | Sem descrição | OPERACIONAL | — |
| CLASSIFICFISCAL | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Custo de reposição da fabrica. | OPERACIONAL | — |
| DTULTALTCUSTOREP | DATE | Data da ultima atualização do custo reposição da fabrica. | OPERACIONAL | — |
| NBM | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| CODFAB | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| TRIBFEDERAL | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| PERCIPIVENDA | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| PERCDESC1 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC2 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC3 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC4 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERICMSANTECIPADO | NUMBER(14,4) | Sem descrição | OPERACIONAL | — |
| CODPRODSIMILAR | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODCATEGORIA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODSUBCATEGORIA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| TIPODESCARGA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCOUTRASDESP | NUMBER(14,4) | Sem descrição | OPERACIONAL | — |
| PERCFRETEFOB | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCDESPADICIONAL | NUMBER(14,4) | Sem descrição | OPERACIONAL | — |
| PERCDESPFIN | NUMBER(14,4) | Sem descrição | OPERACIONAL | — |
| VLBONIFIC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PRECOFIXO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCCOMMOT | NUMBER(8,2) | Percentual comissão motorista. | OPERACIONAL | — |
| IVARESSARC | NUMBER(10,2) | Percentual IVA ressarcimento. | OPERACIONAL | — |
| ICMSRESSARC | NUMBER(10,2) | Percentual ICMS ressarcimento. | OPERACIONAL | — |
| TIPOVOLUMEDESCARGA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| COMISSAOFIXA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| USACLASSIFICACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCIVAICMANTECIP | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| PERCALIQINTICMANTECIP | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCALIQEXTICMANTECIP | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCICMRED | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCIVA | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCALIQINT | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCALIQEXT | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| CODAUXILIAR2 | NUMBER(14,0) | Código barra embalagem master. | OPERACIONAL | — |
| VENDADIRETA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PASSELIVRE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| MODULO2 | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| RUA2 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMERO2 | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| APTO2 | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| CODPASSEFISCAL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| TIPOALTURAPALETE | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| DTVENC | DATE | Sem descrição | OPERACIONAL | — |
| PERINDENIZ | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| MULTIPLO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLVENDATEMP | NUMBER(16,2) | Sem descrição | OPERACIONAL | — |
| TIPOMERC | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NORMAFORNECEDOR | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| TIPOCALCST | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERICMFRETE | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| LOTEMINCOMPRA | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| TIPOSUGCOMPRA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| LOTEINCCOMPRA | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| LOTEPRODUCAO | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| AUTORIZATIPO4 | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ACEITAVENDAFRACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFISCAL | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| MARGEMMIN | NUMBER(4,2) | Sem descrição | OPERACIONAL | — |
| FLAGS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| FLAG0 | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| FLAG1 | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| FLAG2 | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| LARGURAARM | NUMBER(10,6) | Sem descrição | OPERACIONAL | — |
| COMPRIMENTOARM | NUMBER(10,6) | Sem descrição | OPERACIONAL | — |
| ALTURAARM | NUMBER(10,6) | Sem descrição | OPERACIONAL | — |
| VOLUMEARM | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| CAMAPAPAL | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| TIPOPROD | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| TIPOPAL | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| TIPOARM | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| CAPACIDADEPICKING | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| CODCARACPROD | NUMBER(6,0) | Descricao coluna CODCARACPROD | OPERACIONAL | — |
| CODTIPOESTRUTURA | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| RESTRICAOBLOCADO | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| PONTOREPOSICAO | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| TIPOPALPUL | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| CODTIPOESTRUTURAPUL | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| CODPRODMASTER | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QTUNITCT | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| RUACT | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMEROCT | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| APTOCT | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MODULOCT | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| RUACX | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| APTOCX | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| MODULOCX | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| UNIDADECT | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| VLPAUTA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLPAUTAIPI | NUMBER(18,6) | Informar valor da pauta do IPI na tabela PCPRODUT. | OPERACIONAL | — |
| EMBALAGEMMASTER | VARCHAR2(12) | Sem descrição | OPERACIONAL | — |
| EMBALAGEMCT | VARCHAR2(12) | Sem descrição | OPERACIONAL | — |
| NUMDIASMAXVENDA | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| USAALIQCREDICMSDIFER | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCALIQCREDICMSDIFEREST | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| PERCALIQCREDICMSDIFERINTER | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| PSICOTROPICO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODLINHAPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CUSTOREPTAB | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PRECOMAXCONSUM | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PRECOMAXCONSUMTAB | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCDESC5 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| NUMLISTAINVENTROT | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NUMSEQINVENTROT | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| MEDICAMENTOHOSPITALAR | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCBONIFICVENDA | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| PRINCIPIOATIVO | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| TIPOTRIBUTMEDIC | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| DEPOSITO | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| PREDIO | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| NIVEL | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| CODEQUIPE | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PERCSUFRAMA | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| EXPORTABALANCA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODINFNUTRI | NUMBER(14,0) | Sem descrição | OPERACIONAL | — |
| SOMENTETV3 | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PCOMTLMKT | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| SEQTABPRECO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| QTPONTOPEDIDO | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| QTMINPRODUZIR | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| PRAZOMEDIOPRODUCAO | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| NOMECOMERCIAL | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| FRACAOSEPARACAO | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| FATORTRANSF | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TAMANHOLOTEFAB | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VELOCIDADEESP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VELOCIDADEOPERACIONAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| EFICIENCIAOPERACIONAL | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| CODFILIALPRODUTORA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| FATORUNFARM | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| VOLUMEREC | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| PRAZO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZOENTR | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| CODPRINCIPATIVO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODPRODSINTEGRA | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| TIPORESTRICAOMED | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| INFORMACOESTECNICAS | VARCHAR2(500) | Sem descrição | OPERACIONAL | — |
| FRETEESPECIAL | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DIRFOTOPROD | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| CUSTOREPMC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TIPOMP | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| PESOBRUTOMASTER | NUMBER(10,3) | Sem descrição | OPERACIONAL | — |
| PESOLIQMASTER | NUMBER(10,3) | Sem descrição | OPERACIONAL | — |
| PCKROTATIVO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PRAZOEXPURGO | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| NUMULTEXPURGO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DTULTEXPURGO | DATE | Sem descrição | OPERACIONAL | — |
| DTPROXEXPURGO | DATE | Sem descrição | OPERACIONAL | — |
| PERCDESC6 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC7 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC8 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC9 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC10 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| NUMORIGINAL | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| DEPOSITOCX | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| PREDIOCX | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| NIVELCX | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| PONTOREPOSICAOCX | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| CAPACIDADEPICKINGCX | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| DENOMINACAOCOMUNBRASILEIRA | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| PERCTOLERANCIAVAL | NUMBER(6,3) | Sem descrição | OPERACIONAL | — |
| DESCRICAO5 | VARCHAR2(45) | Sem descrição | OPERACIONAL | — |
| DESCRICAO6 | VARCHAR2(45) | Sem descrição | OPERACIONAL | — |
| DESCRICAO7 | VARCHAR2(45) | Sem descrição | OPERACIONAL | — |
| CUSTOPROXIMACOMPRA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODDISTRIB | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| ABASTEPALETE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ABASTEPALETECX | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| FRACIONADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| MEDCODFUNCLIBVENDA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| MEDDTLIBVENDA | DATE | Sem descrição | OPERACIONAL | — |
| CODNESTLETERCEIROS | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| FATORCONVERSAONESTLE | NUMBER(10,6) | Sem descrição | OPERACIONAL | — |
| PERCVENDA | NUMBER(5,2) | Indica o percentual negociado na venda. | OPERACIONAL | — |
| CONFAZ | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| MULTIPLO2 | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| ANVISANUMREGMED | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| ANVISAQTEMBALAGEM | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| ANVISAFORMAFARM | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| ANVISAVIAADM | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| ANVISACLASTERAPEUTICA | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| ANVISAUSOCONTINUO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ANVISACAPINSTAL | NUMBER(11,0) | Sem descrição | OPERACIONAL | — |
| ANVISACONCEN | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| ANVISAUNDOSAG | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| ANVISANUMPRINCAT | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| ANVISADESCPRINCAT1 | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| ANVISADESCPRINCAT2 | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| ANVISADESCPRINCAT3 | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| ANVISADESCPRINCAT4 | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| ANVISACOEFTEC | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| ANVISAUNCOEFTEC | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| PAISORIGEM | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TIPOEMBALAGEMNESTLE | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| CODENDERECOAP | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODENDERECOCX | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CUSTOREPZFM | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREPZFMTAB | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PRECOMAXCONSUMZFM | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PRECOMAXCONSUMZFMTAB | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| MEXIVA | NUMBER(10,6) | Sem descrição | OPERACIONAL | — |
| MEXIEPS | NUMBER(10,6) | Sem descrição | OPERACIONAL | — |
| MEXFPGC | NUMBER(10,6) | Sem descrição | OPERACIONAL | — |
| USACROSS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| USAWMS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODGENEROFISCAL | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QTMAXGONDULA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QTMINGONDULA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| UTILIZARVASILHAME | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODVASILHAME | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NUMSEQATU | NUMBER | Sem descrição | OPERACIONAL | — |
| TIPOEMBALAGE | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| TIPOCARGA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| ALIQAVULSADARE | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| PERCBASEREDENT | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| VLIPIPORKG | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TIPOPISCOFINSRETIDO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| ESPECIFICOATIVIDADEPR | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODROTINAULTALTER | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| COMISSAOPORLUCRATIVIDADE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLIPIPESO | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| TIPOCOMISSAO | VARCHAR2(1) | Define se o produto utiliza Comissão Padrão ou Comissão por Lucratividade. | OPERACIONAL | — |
| TIPOESTOQUE | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| PESOPECA | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| RESTRICAOTRANSP | VARCHAR2(1) | Define se o produto tem restrição "N" (Normal) ou "C" (Congelado). | OPERACIONAL | — |
| CODPRAZOENT | VARCHAR2(4) | Campo de ligação com o Prazo de Entrega (PCPRAZO), que será usado para cálculo da data de entrega do item do pedido de compra. | OPERACIONAL | — |
| QTMETROS | NUMBER(18,6) | Na rotina 203, pasta Armazenagem, receberá a metragem do produto. | OPERACIONAL | — |
| PESOPALETE | NUMBER(10,6) | Sem descrição | OPERACIONAL | — |
| CODENDERECOAL | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| VALIDARLOTE | VARCHAR2(1) | Indica se haverá validação de lote. | OPERACIONAL | — |
| CODGRADE | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODCOR | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| COLUNAGRADE | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| ISENTOREGMS | VARCHAR2(2) | Indica se o produto é isento ou não do registro no Ministério da Saúde. | OPERACIONAL | — |
| REGMS | VARCHAR2(20) | Registro do produto no Ministério da Saúde. | OPERACIONAL | — |
| CODFISCALBONIFIC | NUMBER(10,0) | Código Fiscal utilizado nas Entradas Bonificadas. | OPERACIONAL | — |
| CODFISCALSR | NUMBER(10,0) | Código Fiscal utilizado nas Entradas de Simples Remessas. | OPERACIONAL | — |
| CUSTOREPANT | NUMBER(18,6) | Preco de Compra anterior a atualização. | OPERACIONAL | — |
| ESTOQUEPORLOTE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PROXNUMLOTE | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CONTROLAVALIDADEDOLOTE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PREFIXOLOTE | VARCHAR2(5) | Sem descrição | OPERACIONAL | — |
| PRAZOMEDIOVENDA | NUMBER(5,0) | Prazo Médio de Venda. O Produto não poderá ser vendido quando o Prazo Médio é maior que o informado. | OPERACIONAL | — |
| PERCCREDICMPRESUMIDO | NUMBER(12,4) | Indica o percentual de crédito ICMS presumido para o produto. | OPERACIONAL | — |
| PONTOREPOSICAOAL | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| CAPACIDADEPICKINGAL | NUMBER(8,2) | Indica capacidade de picking | OPERACIONAL | — |
| TIPONORMA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| RECMINARM | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NORMAPALETE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| REDBASEIVA | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo de Substituição Tributária na Entrada. | OPERACIONAL | — |
| REDBASEALIQEXT | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo da Aliquota Externa ref a substituição Tributária na Entrada. | OPERACIONAL | — |
| QTMINIMAATACADO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| QTMINIMAATACADOF | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CONCILIAIMPORTACAO | VARCHAR2(1) | Indica se para o produto deverá ter ou não conciliação de importação. | OPERACIONAL | — |
| PERCBONOUTRAS | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCIMPORTACAO | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCOFINSIMP | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| PERPISIMP | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| VLMAODEOBRA | NUMBER(12,6) | Valor da Mão de Obra ao montar o Produto. | OPERACIONAL | — |
| PCOMPROF1 | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| CODRISCO | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| CODACONDICIONAMENTO | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| CONFERENOCHECKOUT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLCALORICO | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| PROTEINA | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| LIPIDEO | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| UMIDADE | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| COL95 | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| SALMONELA | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| BOLORESLEVEDURAS | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| ESTFAUREAUS | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| MOFADO | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| TOTDEFEITO | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| CODAGRUPMAPASEP | VARCHAR2(2) | Código de Agrupamento de Mapa de Separação, utilizado na rotina 203. | OPERACIONAL | — |
| PERCPERDAKG | NUMBER(12,4) | Percentual de perda para rendimento de um Kg | OPERACIONAL | — |
| APROVEITACREDICMS | VARCHAR2(1) | Indica se o produto será aproveitado crédito ICMS na entrada. | OPERACIONAL | — |
| APROVEITACREDPISCOFINS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CUSTOFORNEC | NUMBER(12,6) | Custo de precificação por fornecedor, calculado a partir do preço de tabela do fornecedor informado pelo usuário. | OPERACIONAL | — |
| PERCDESCICMS | NUMBER(12,6) | Percentual de desconto a ser aplicado sobre o cálculo do ICMS. | OPERACIONAL | — |
| PERCACRES | NUMBER(12,6) | Percentual de acréscimo a ser aplicado sobre o custo de precificação por fornecedor. | OPERACIONAL | — |
| PTABELAFORNEC | NUMBER(12,6) | Preço de tabela do fornecedor, este preço é disponibilizado através de tabela de preços do fornecedor.. | OPERACIONAL | — |
| CHECARMULTIPLOVENDABNF | VARCHAR2(1) | Checar múltiplo em vendas bonificadas. Verifica obrigatoriedade de venda em quantidades múltiplas no caso de pedido de venda bonificado/troca (tps. 5, 6, 11 e 12). | OPERACIONAL | — |
| VLICMSANTECIPADO | NUMBER(18,6) | . \|Campo do tipo numérico, de tamanho 18, com 6 casas decimais, com valor default 0 , obrigatório. | OPERACIONAL | — |
| CLASSECOMISSAO | VARCHAR2(2) | Indica a classe para comissionamento do produto. | OPERACIONAL | — |
| FRACAOCIPA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| ANALISEDESC | VARCHAR2(100) | Descontos de Análise. | OPERACIONAL | — |
| VOLPESMED | VARCHAR2(100) | Volume / Peso e Medida. | OPERACIONAL | — |
| PH | VARCHAR2(100) | Pesquisa de PH. | OPERACIONAL | — |
| DENSIDADE | VARCHAR2(100) | Pesquisa de Densidade. | OPERACIONAL | — |
| DOSEAMENTO | VARCHAR2(100) | Pesquisa de Doseamento. | OPERACIONAL | — |
| CONTMICROBIANA | VARCHAR2(100) | Contaminação Microbiana. | OPERACIONAL | — |
| IDENTIFICACAO | VARCHAR2(100) | Identificação da Análise. | OPERACIONAL | — |
| IMPUREZA | VARCHAR2(100) | Pesquisa de Impurezas. | OPERACIONAL | — |
| FRIABILIDADE | VARCHAR2(100) | Pesquisa de Friabilidade. | OPERACIONAL | — |
| DESINTEGRACAO | VARCHAR2(100) | Pesquisa de Desintegração. | OPERACIONAL | — |
| DISSOLUCAO | VARCHAR2(100) | Pesquisa de Dissolução. | OPERACIONAL | — |
| UNIFORMIDADE | VARCHAR2(100) | Pesquisa de Uniformidade. | OPERACIONAL | — |
| DIRASSINATURA | VARCHAR2(140) | Diretório da Assinatura. | OPERACIONAL | — |
| VERSANALISE | NUMBER(8,0) | Versão da Análise. | OPERACIONAL | — |
| CONTLOGANALISE | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PESQPATOGENOS | VARCHAR2(100) | Pesquisa de Patógenos. | OPERACIONAL | — |
| USAPULMAOREGULADOR | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| QTPULMAOREGULADOR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODENDERECOPA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CAPACIDADEPA | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| PONTOREPOSICAOPA | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| CODPRODEMBALAGEM | NUMBER(6,0) | Indica o código da embalagem. | OPERACIONAL | — |
| CONSIDERARICMSANTECIPCUSTO | VARCHAR2(1) | Considerar ICMS Atencipado no Custo. | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Indica o percentual de COFINS. | OPERACIONAL | — |
| PERCREDICMS | NUMBER(12,4) | Indica o percentual de crédito ICMS. | OPERACIONAL | — |
| DTIMPORTINTEGRACAO | DATE | Data da última importação do registro na filial de destino da informação. | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração do registro no banco de dados. | OPERACIONAL | — |
| UMIDADEANALISE | VARCHAR2(100) | CAMPO DE ANALISE DE UMIDADE DA AMOSTRA. | OPERACIONAL | — |
| PERCDIFERENCAKGFRIO | NUMBER(12,4) | Indica o percentual de diferença no kg de produtos frios. | OPERACIONAL | — |
| REDBASEALIQEXTBCR | NUMBER(18,6) | Indica a redução base BCR. | OPERACIONAL | — |
| PERCALIQEXTBCR | NUMBER(12,4) | Indica à aliquota externa BCR. | OPERACIONAL | — |
| PERCALIQINTBCR | NUMBER(12,4) | Indica á aliquota interna BCR. | OPERACIONAL | — |
| VLADICIONALBCSTBCR | NUMBER(18,6) | Indica o valor adicional base BCR. | OPERACIONAL | — |
| VLPAUTABCR | NUMBER(18,6) | Indica valor pauta BCR. | OPERACIONAL | — |
| REDBASEIVABCR | NUMBER(18,6) | Indica redução base IVA BCR. | OPERACIONAL | — |
| PERCIVABCR | NUMBER(10,2) | Indica o % IVA BCR. | OPERACIONAL | — |
| CALCCREDIPI | VARCHAR2(1) | Calcular Custo com Crédito de IPI (Compra). | OPERACIONAL | — |
| ENVIARFORCAVENDAS | VARCHAR2(1) | Informa se envia para o força de vendas. | OPERACIONAL | — |
| DADOSTECNICOS | CLOB | Informa os dados técnicos do produto. | OPERACIONAL | — |
| CODFISCALENTTRANSF | NUMBER(4,0) | Indica o código fiscal de entrada por transferência. | OPERACIONAL | — |
| PRAZOMINVALIDADE | NUMBER(5,2) | Indica o % prazo minimo vencimento produto. | OPERACIONAL | — |
| PRAZOMAXVALIDADE | NUMBER(5,2) | Indica o % prazo máximo vencimento produto. | OPERACIONAL | — |
| UTILIZAPRECOMAXCONSUMIDOR | VARCHAR2(1) | Indica se utiliza preço máximo consumidor. | OPERACIONAL | — |
| PERCIMPPRODUTORURAL | NUMBER(12,4) | Indica o percentual do imposto do produtor rural. | OPERACIONAL | — |
| DESTAQUEFICHATECNICA | VARCHAR2(1) | Indica destaque na ficha técnica. | OPERACIONAL | — |
| NUMPAG | NUMBER(4,0) | Indica o numero da página. | OPERACIONAL | — |
| LETRAPAGINA | VARCHAR2(1) | Indica a letra da página. | OPERACIONAL | — |
| SEQPAGINA | NUMBER(4,0) | Indica o numero da linha. | OPERACIONAL | — |
| CODONU | VARCHAR2(4) | Indica o número da ONU do produto quimico. | OPERACIONAL | — |
| NATUREZAPRODUTO | VARCHAR2(2) | Indica a natureza do produto. | OPERACIONAL | — |
| DATAVOCOLLECT | DATE | . | OPERACIONAL | — |
| PERCICMSFRETEFOBST | NUMBER(12,4) | Percentual de crédito de ICMS sobre o valor Frete FOB, utilizado no calculo do ST | OPERACIONAL | — |
| PERCICMSFRETEFOBSTBCR | NUMBER(12,4) | Percentual de crédito de ICMS sobre o valor Frete FOB, utilizado no calculo do STBCR | OPERACIONAL | — |
| PERCIPIVENDATAB | NUMBER(10,2) | Indica o % do IPI venda futuro. | OPERACIONAL | — |
| VLPAUTAIPIVENDA | NUMBER(18,6) | Indica a pauta IPI venda. | OPERACIONAL | — |
| VLPAUTAIPIVENDATAB | NUMBER(18,6) | Indica a pauta IPI venda futuro. | OPERACIONAL | — |
| VLIPIPORKGVENDA | NUMBER(18,6) | Indica o IPI/KG venda. | OPERACIONAL | — |
| VLIPIPORKGVENDATAB | NUMBER(18,6) | Indica o IPI/KG venda futuro. | OPERACIONAL | — |
| IMUNETRIB | VARCHAR2(1) | Imune de Tributação. | OPERACIONAL | — |
| CODFORMATOPAPEL | NUMBER(6,0) | Código do formato do papel. | OPERACIONAL | — |
| GRAMATURA | NUMBER(7,3) | Gramatura do papel. | OPERACIONAL | — |
| CODUNIDMEDIDANF | NUMBER(2,0) | Código da unidade de medida utilizada na Nota Fiscal. | OPERACIONAL | — |
| FATORCONVERSAOKG | NUMBER(14,3) | Fator de conversão do peso. | OPERACIONAL | — |
| DESCPAPEL | VARCHAR2(60) | Descrição do produto para sistema DIF-PAPEL IMUNE. | OPERACIONAL | — |
| CODFISCALCONSIGFAT | NUMBER(10,0) | Indica o código fiscal compra produto consignação. | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(8,4) | Indica o percentual de diferença de alíquota. | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Indica o valor da diferença de alíquota. | OPERACIONAL | — |
| PESOVARIAVEL | VARCHAR2(1) | Indica se o peso e variável. | OPERACIONAL | — |
| VLPAUTAICMS | NUMBER(18,6) | Indica o valor de pauta ICMS. | OPERACIONAL | — |
| VLADICIONALBCST | NUMBER(18,6) | Indica o valor adicional da base ST. | OPERACIONAL | — |
| COMPRACONSIGNADO | VARCHAR2(1) | Indica o produto em consignação. | OPERACIONAL | — |
| CODFISCALCONSIG | NUMBER(10,0) | Indica o código fiscal para produto consignado. | OPERACIONAL | — |
| PRAZOGARANTIA | NUMBER(5,0) | Indica o prazo de garantia do produto. | OPERACIONAL | — |
| CONTROLANUMSERIE | VARCHAR2(1) | Indica que o produtco controla número de série. | OPERACIONAL | — |
| QTDEMAXSEPARPEDIDO | NUMBER(4,0) | Indica a quantidade máxima para separação por pedido. | OPERACIONAL | — |
| PERCDESPFORANF | NUMBER(12,4) | Indica o percentual de despesa fora da nota. | OPERACIONAL | — |
| PRAZOMAXINDENIZACAO | NUMBER(3,0) | Indica o prazo máximo para indenização ou troca. | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Indica o código da filial retira padrão. | OPERACIONAL | — |
| CODMARCA | NUMBER(8,0) | Indica o peso da embalagem. | OPERACIONAL | — |
| PESOEMBALAGEM | NUMBER(14,7) | Indica o peso da embalagem. | OPERACIONAL | — |
| EX_DOSEAMENTO | VARCHAR2(1) | Exibir o doseamento do produto. | OPERACIONAL | — |
| EX_IMPUREZA | VARCHAR2(1) | Exibir impureza do produto. | OPERACIONAL | — |
| MARCA | VARCHAR2(20) | Indica do produto. | OPERACIONAL | — |
| CONTROLANUMSERIA | VARCHAR2(1) | Indica se controla o número de série. | OPERACIONAL | — |
| PVENDA | NUMBER(24,6) | Indica o preço de tabela do serviço. | OPERACIONAL | — |
| DTULTALTERSRVPRC | DATE | Indica a data da ultima alteração nesta tabela. | OPERACIONAL | — |
| EX_UMIDADE | VARCHAR2(1) | Indica se exibe umidade do produto. | OPERACIONAL | — |
| EX_COL95 | VARCHAR2(1) | Indica se exibe col 95º. | OPERACIONAL | — |
| EX_SALMONELA | VARCHAR2(1) | Indica se exibe salmonela. | OPERACIONAL | — |
| EX_BOLORESLEVEDURAS | VARCHAR2(1) | Indica se exibe bolores e leveduras. | OPERACIONAL | — |
| EX_ESTFAUREAUS | VARCHAR2(1) | Indica se exibe estafilococos aureas. | OPERACIONAL | — |
| EX_MOFADO | VARCHAR2(1) | Indica se exibe mofado. | OPERACIONAL | — |
| EX_TOTDEFEITO | VARCHAR2(1) | Indica se exibe total de defeitos. | OPERACIONAL | — |
| EX_VLCALORICO | VARCHAR2(1) | Indica se exibe valor calorico. | OPERACIONAL | — |
| EX_PROTEINA | VARCHAR2(1) | Indica se exibe proteina. | OPERACIONAL | — |
| EX_LIPIDEO | VARCHAR2(1) | Indica se exibe lipídeos. | OPERACIONAL | — |
| EX_VOLPESMED | VARCHAR2(1) | Indica se exibe volume e peso médio. | OPERACIONAL | — |
| EX_ANALISEDESC | VARCHAR2(1) | Indica se exibe descrição da análise. | OPERACIONAL | — |
| EX_UNIFORMIDADE | VARCHAR2(1) | Indica se exibe uniformidades. | OPERACIONAL | — |
| EX_DISSOLUCAO | VARCHAR2(1) | Indica se exibe dissolução. | OPERACIONAL | — |
| EX_DESINTEGRACAO | VARCHAR2(1) | Indica se exibe desintegração. | OPERACIONAL | — |
| EX_FRIABILIDADE | VARCHAR2(1) | Indica se exibe friabilidade. | OPERACIONAL | — |
| EX_IDENTIFICACAO | VARCHAR2(1) | Indica se exibe identificação. | OPERACIONAL | — |
| EX_PESQPATOGENOS | VARCHAR2(1) | Indica se exibe pesquisa de patogenos. | OPERACIONAL | — |
| EX_CONTMICROBIANA | VARCHAR2(1) | Indica se exibe contaminação microbiana. | OPERACIONAL | — |
| EX_DENSIDADE | VARCHAR2(1) | Indica se exibe densidade. | OPERACIONAL | — |
| EX_PH | VARCHAR2(1) | Indica se exibe PH. | OPERACIONAL | — |
| UNDPOREMBALAGEM | NUMBER(8,2) | Indica a unidades por embalagem. | OPERACIONAL | — |
| PERCICMSDIFERIDO | NUMBER(8,4) | Indica o percentual do ICMS diferido. | OPERACIONAL | — |
| NUMDIASVALIDADEMIN | NUMBER(8,0) | Numero de dias mínimo de validade. | OPERACIONAL | — |
| PRECIFICESTRANGEIRA | VARCHAR2(1) | Verifica se a precificação é feita em moeda estrangeira ou não. | OPERACIONAL | — |
| PERCSEGURO | NUMBER(14,4) | Indica o percentual de seguro. | OPERACIONAL | — |
| PERCDESPDENTRONF | NUMBER(14,4) | Indica o percentual outras despesa na NF. | OPERACIONAL | — |
| QTDMAXSEPARARPEDIDO | NUMBER(4,0) | Indica a quantidade máxima para separação por pedido. | OPERACIONAL | — |
| FUNDAPIANO | VARCHAR2(1) | Produto pertencente ao FUNDAP, legislação do Espirito Santos, para impressão de livros fiscais. | OPERACIONAL | — |
| PERCDESCICMSDIF | NUMBER(8,4) | Percentual do desconto de ICMS Difererido. | OPERACIONAL | — |
| CODPRODDNF | NUMBER(3,0) | Código do produto para geração DNF. | OPERACIONAL | — |
| CAPVOLDNF | NUMBER(5,0) | Capacidade volumétrica para geração DNF. | OPERACIONAL | — |
| FATORCONVDNF | NUMBER(18,6) | Fator de conversão a aplicar sobre a unidade de venda para geração DNF. | OPERACIONAL | — |
| PERCALIQEXTGUIA | NUMBER(12,4) | Percentual da alíquota externa para calculo do ST Guia. | OPERACIONAL | — |
| CODPRODRELEV | NUMBER(10,0) | Código do produto relevante. | OPERACIONAL | — |
| DTALTCUSTOFORNEC | DATE | Data alteração custo fornecedor. | OPERACIONAL | — |
| CONTROLAPATRIMONIO | VARCHAR2(1) | Verifica-se se o produto terá controle ou não de numeração de patrimônio. | OPERACIONAL | — |
| BASEPISCOFINSLITRAGEM | NUMBER(18,6) | Base PIS/COFINS litragem. | OPERACIONAL | — |
| VALORPISLITRAGEM | NUMBER(18,6) | Valor PIS/COFINS litragem. | OPERACIONAL | — |
| VALORCOFINSLITRAGEM | NUMBER(18,6) | Valor PIS/COFINS litragem. | OPERACIONAL | — |
| PISRETIDO | NUMBER(5,2) | Percentual de PIS retido venda. | OPERACIONAL | — |
| COFINSRETIDO | NUMBER(5,2) | Percentual de COFINS retido venda. | OPERACIONAL | — |
| IRRETIDO | NUMBER(5,2) | Percentual de IR retido venda. | OPERACIONAL | — |
| CSLLRETIDO | NUMBER(5,2) | Percentual de CSLL retido venda. | OPERACIONAL | — |
| EXTIPI | VARCHAR2(3) | Exc eção da TIPI para gravação do arquivo XML NFe. | OPERACIONAL | — |
| ANVISA | VARCHAR2(20) | Código do produto na Anvisa. | OPERACIONAL | — |
| SIMPRO | VARCHAR2(20) | Código do produto no Simpro. | OPERACIONAL | — |
| VLRAPLICINT | NUMBER(18,6) | Valor interno para Integração APLIC. | OPERACIONAL | — |
| SUBSTANCIA | VARCHAR2(10) | Gravar a substancia do produto para obter um controle especial | OPERACIONAL | — |
| CODEXCECAOPISCOFINS | NUMBER(6,0) | Código da exceção PIS/COFINS | CHAVE ESTRANGEIRA (FK) | [PCEXPISCOFINS](PCEXPISCOFINS.md) |
| NOMEECOMMERCE | VARCHAR2(200) | Nome do produto para e-commerce | OPERACIONAL | — |
| TITULOECOMMERCE | VARCHAR2(200) | Título do produto para e-commerce | OPERACIONAL | — |
| SUBTITULOECOMMERCE | VARCHAR2(200) | Subtitulo do produto para e-commerce | OPERACIONAL | — |
| DIRETORIOFOTOS | VARCHAR2(200) | Diretório de imagens para e-commerce | OPERACIONAL | — |
| DTEXPORTACAOWMS | DATE | Data  e hora de exportação | OPERACIONAL | — |
| DTIMPORTACAOWMS | DATE | Data  e hora de importação | OPERACIONAL | — |
| CODNCMEX | VARCHAR2(20) | Código de exceção de NCM | OPERACIONAL | — |
| CODLINHANESTLE | NUMBER(4,0) | Código da Linha Nestlé | OPERACIONAL | — |
| GTINCODAUXILIAR | NUMBER(2,0) | Apresenta o padrão de código de barras GTIN | OPERACIONAL | — |
| GTINCODAUXILIAR2 | NUMBER(2,0) | Apresenta o padrão de código de barras GTIN | OPERACIONAL | — |
| CODSITTRIBPISCOFINSDEV | NUMBER(3,0) | Código Situação Tributaria PIS/COFINS devolução | OPERACIONAL | — |
| SITTRIBUTENT | VARCHAR2(3) | Código situação tributaria entrada | OPERACIONAL | — |
| SITTRIBUTDEV | VARCHAR2(3) | Código situação tributaria devolucao | OPERACIONAL | — |
| GERAICMSLIVROFISCALDEVFORNEC | VARCHAR2(1) | Gerar icms livro fiscal na devolução fornecedor | OPERACIONAL | — |
| CODFISCALENTTV9 | NUMBER(8,0) | Apresenta o Código fiscal de entrada TV9 | OPERACIONAL | — |
| LITRAGEM | NUMBER(18,6) | APRESENTA A LITRAGEM DO PRODUTO | OPERACIONAL | — |
| SUGVENDA | NUMBER(2,0) | Sugerir preço venda baseado | OPERACIONAL | — |
| VLPAUTAPISCOFINS | NUMBER(18,6) | Valor pauta PIS/COFINS | OPERACIONAL | — |
| USAPISCOFINSLIT | VARCHAR2(1) | Usa PIS/COFINS por litragem | OPERACIONAL | — |
| BASEPISCOFINSLIT | NUMBER(18,6) | Base PIS/COFINS por litragem | OPERACIONAL | — |
| VLPISLIT | NUMBER(18,6) | Valor PIS por litragem | OPERACIONAL | — |
| VLCOFINSLIT | NUMBER(18,6) | Valor COFINS por litragem | OPERACIONAL | — |
| VLPAUTAPISCOFINSIMP | NUMBER(18,6) | Valor pauta PIS/COFINS | OPERACIONAL | — |
| USAPISCOFINSLITIMP | VARCHAR2(1) | Usa PIS/COFINS por litragem | OPERACIONAL | — |
| BASEPISCOFINSLITIMP | NUMBER(18,6) | Base PIS/COFINS por litragem | OPERACIONAL | — |
| VLPISLITIMP | NUMBER(18,6) | Valor PIS por litragem | OPERACIONAL | — |
| VLCOFINSLITIMP | NUMBER(18,6) | Valor COFINS por litragem | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Indica o Código da Situação Tributária Referente ao PIS/COFINS | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | ROTINA QUE GRAVOU A INFORMACAO | OPERACIONAL | — |
| VLFRETEPORKG | NUMBER(18,6) | Valor de frete FOB por kg | OPERACIONAL | — |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código da figura tributária para cálculo do PIS/COFINS | OPERACIONAL | — |
| PERCMVAORIG | NUMBER(12,4) | Percentual de MVA Original para cálculo do MVA ajustado | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(255) | Código MD-5 | OPERACIONAL | — |
| APLICREDBASEIVAPLIQ | VARCHAR2(1) | Aplicar redução base IVA preço liquido | OPERACIONAL | — |
| APLICREDBASEIVAPLIQBCR | VARCHAR2(1) | Aplicar redução base IVA preço liquido BCR | OPERACIONAL | — |
| DTINICONTLOTE | DATE | Data de início do controle de validade por lote. | OPERACIONAL | — |
| CLASSEFLOW | VARCHAR2(6) | Contempla Fluxo de Produtos | OPERACIONAL | — |
| CONCENTRACAO | NUMBER(6,0) | Concentração do Produto | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Valor do IPI | OPERACIONAL | — |
| SITTRIBUTDEVFORNEC | VARCHAR2(3) | SITUAÇÃO TRIBUTARIA DEVOLUÇÃO FORNECEDOR | OPERACIONAL | — |
| CODFISCALDEVFORNEC | NUMBER(8,0) | CFOP DEVOLUÇÃO FORNECEDOR | OPERACIONAL | — |
| PRAZOMAXVENDA | NUMBER(5,0) | PRAZO MÁXIMO VENDA | OPERACIONAL | — |
| CATERGORIA | VARCHAR2(2) | Categoria de Produtos. | OPERACIONAL | — |
| CODLINHA | NUMBER(8,0) | Código da linha de produção. | OPERACIONAL | — |
| PERCQUEBRAPRODUCAO | NUMBER(18,6) | Percentual de quebra permitido. | OPERACIONAL | — |
| PERMITEPRODUCAO | VARCHAR2(1) | Permite programar produção. | OPERACIONAL | — |
| LINHAPROD | NUMBER(6,0) | Código da Linha de Produto. | OPERACIONAL | — |
| QTPRODUZIR | NUMBER(18,6) | Quantidade a produzir. | OPERACIONAL | — |
| APLICPERCIVAPAUTA | VARCHAR2(1) | Aplica %IVA sobre a Pauta ST.. | OPERACIONAL | — |
| INVENTARIOPARCIAL | VARCHAR2(1) | Indica se faz parte de inventário parcial. | OPERACIONAL | — |
| CODTABLIT | VARCHAR2(2) | Código da Tabela de Litragem | OPERACIONAL | — |
| CODGRULIT | VARCHAR2(2) | Código do Grupo de Litragem | OPERACIONAL | — |
| IPIPORVALOR | VARCHAR2(1) | Define se o produto utiliza IPI com valor fixo | OPERACIONAL | — |
| PERCCARGATRIBMEDIA | NUMBER(18,6) | Percentual de carga tributária média, utilizado no SEFAZ MT para calculo da substituição tributária | OPERACIONAL | — |
| CODLINHAPRAZO | NUMBER(6,0) | Campo numérico para o usuario informar o Codigo da linha de prazo | OPERACIONAL | — |
| VLPAUTAICMSANTEC | NUMBER(18,6) | Valor de pauta de ICMS Antecipado | OPERACIONAL | — |
| ATUPESOMASTERENT | VARCHAR2(1) | Campo para verificar se na entrada do produto tem que validar o peso master | OPERACIONAL | — |
| NUMCASASDECREDUCAOICMS | NUMBER(2,0) | Permitir que o usuário defina a quantidade de casas decimais que devem ser consideradas durante o cálculo de redução de ICMS | OPERACIONAL | — |
| CODDEPTOWEB | NUMBER(10,0) | Codigo do Departamento na WEB | OPERACIONAL | — |
| CODSECAOWEB | NUMBER(10,0) | Codigo da Seção na WEB | OPERACIONAL | — |
| CODCATEGORIAWEB | NUMBER(10,0) | Codigo da Categoria na WEB | OPERACIONAL | — |
| CODSUBCATEGORIAWEB | NUMBER(10,0) | Codigo da SubCategoria na WEB | OPERACIONAL | — |
| CUSTOREPTABANT | NUMBER(18,6) | Gravar o valor do preço fabrica anterior. | OPERACIONAL | — |
| CUSTOREPZFMANT | NUMBER(18,6) | Gravar o valor do preço Fabrica ZF manaus anterior | OPERACIONAL | — |
| PRECOMAXCONSUMTABANT | NUMBER(18,6) | Gravar o valor do preço Maximo cosumidor anterior | OPERACIONAL | — |
| PRECOMAXCONSUMZFMANT | NUMBER(18,6) | Gravar o valor do preço maximo cosumidor ZF manaus anterior | OPERACIONAL | — |
| OSCOMODATO | VARCHAR2(1) | Campo para definir se o serviço é de comodato. | OPERACIONAL | — |
| OBRIGAPREENCCONTRATO | VARCHAR2(1) | Campo para definir se para esse serviço será obrigatório informar o numero do contrato de comodato na criação da OS. | OPERACIONAL | — |
| GERAOSAUTOMATIC | VARCHAR2(1) | Campo para definir que ao fechar a Ordem de serviço o sistema deve gerar outra ordem de serviço automaticamente. | OPERACIONAL | — |
| NUMSERVICO | NUMBER(6,0) | Campo para definir qual o serviço que deve contar na OS gerada automaticamente. | OPERACIONAL | — |
| RESTRINGECOTACAO | VARCHAR2(1) | APRESENTA SE O PRODUTO DEVE SER RESTRITO PARA COTAÇÃO | OPERACIONAL | — |
| TIPOMEDICAMENTO | VARCHAR2(1) | Descrição do tipo de medicamento. | OPERACIONAL | — |
| GRUPOFATURAMENTO | VARCHAR2(1) | GRUPO DE FATURAMENTO DO PRODUTO. UTILIZADO PARA EMPRESAS DO RAMO DE MEDICAMENTO. | OPERACIONAL | — |
| USAPMCBASEST | VARCHAR2(1) | Usa PMC base ST | OPERACIONAL | — |
| PERCREDPMC | NUMBER(12,4) | Perc.redução PMC | OPERACIONAL | — |
| VLIPISUSPENSO | NUMBER(18,6) | Valor do IPI suspenso | OPERACIONAL | — |
| PERCIPISUSPENSO | NUMBER(12,4) | Percentual do IPI suspenso | OPERACIONAL | — |
| MYFROTA | VARCHAR2(1) | Enviar para o myFrota | OPERACIONAL | — |
| CODSITTRIBST | VARCHAR2(2) | GRAVAR O CÓDIGO DA SITUAÇÃO TRIBUTÁRIA ST | OPERACIONAL | — |
| PERCICMSBASEICMSANTECIPADO | NUMBER(12,4) | Aliq. Para base do ICMS antecipado | OPERACIONAL | — |
| PERCDESC1TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC2TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC3TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC4TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC5TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC6TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC7TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC8TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC9TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| PERCDESC10TAB | NUMBER(12,4) | Percentual de desconto comercial 1 futuro | OPERACIONAL | — |
| DTVIGENCIAPOLITICA | DATE | Data de virgência da política comercial | OPERACIONAL | — |
| GERABASEPISCOFINSSEMALIQ | VARCHAR2(1) | Defina se deve gerar base de PIS/CONFINS mesmo quando não for informado aliquotas de PIS/CONFINS | OPERACIONAL | — |
| USALICENCAIMPORTACAO | VARCHAR2(1) | Utiliza licença de importação | OPERACIONAL | — |
| MULTIPLOCOMPRAS | NUMBER(18,6) | Quantidade múltipla de compras do produto | OPERACIONAL | — |
| CALCCREDIPICONT | VARCHAR2(1) | Calcula crédito IPI custo contabil na importação | OPERACIONAL | — |
| APROVEITACREDICMSCONT | VARCHAR2(1) | Aproveita crédito ICMS custo contabil na importação | OPERACIONAL | — |
| APROVEITACREDPISCOFINSCONT | VARCHAR2(1) | Aproveita crédito PIS/COFINS custo contabil na importação | OPERACIONAL | — |
| ENVIASNGPC | VARCHAR2(1) | Envia SNGPC [S-Sim;N-Não] | OPERACIONAL | — |
| REGISTROMSMED | VARCHAR2(13) | Registro do Medicamento no Ministério da Saúde | OPERACIONAL | — |
| QTMINSUGCOMPRA | NUMBER(22,8) | Qtde Mínima para compra | OPERACIONAL | — |
| ENVIAINFTECNICANFE | VARCHAR2(1) | Informações Técnicas | OPERACIONAL | — |
| CONTROLADOIBAMA | VARCHAR2(1) | Controlado pelo IBAMA | OPERACIONAL | — |
| CESTABASICALEGIS | VARCHAR2(1) | Cesta Básica - Legislação | OPERACIONAL | — |
| CODINTERNO | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| APLICACOES | VARCHAR2(500) | Sem descrição | OPERACIONAL | — |
| CODUSUULTALTCOM | NUMBER(8,0) | Ultimo usuario altera politica comercial | OPERACIONAL | — |
| UTILIZASELO | VARCHAR2(1) | Identifica se o produto utiliza controle de selo IPI | OPERACIONAL | — |
| SITTRIBUT_SERVICO | VARCHAR2(3) | Referente ao CST de saída de Serviço cadastrado | OPERACIONAL | — |
| PERCOFINS_SERVICO | NUMBER(12,4) | Referente ao %COFINS de Serviço cadastrado | OPERACIONAL | — |
| PERPIS_SERVICO | NUMBER(12,4) | Referente ao %PIS de Serviço cadastrado | OPERACIONAL | — |
| FATORCONVTRIB | NUMBER(12,6) | Fator Conversão NF-e | OPERACIONAL | — |
| UNIDADETRIB | VARCHAR2(6) | Unidade Tributável | OPERACIONAL | — |
| STATUSSUCATA | NUMBER(1,0) | Define se o produto deve: devolver, não devolver ou calcular a sucata. | OPERACIONAL | — |
| RETINOICO | VARCHAR2(1) | Campo que define se o produto será do tipo retinoico sim ou não. | OPERACIONAL | — |
| IDINTEGRACAOMYFROTA | RAW | Identifica a integração com My Frota. | OPERACIONAL | — |
| DTULTATUPCOMPRA | DATE | Data da última atualização do preço de compra | OPERACIONAL | — |
| ANP | NUMBER(9,0) | Código ANP utilizado em combustiveis. | OPERACIONAL | — |
| CONSIISUSPENSOBASEICMS | VARCHAR2(1) | Considera II Suspenso base ICMS. | OPERACIONAL | — |
| CONSIPISUSPENSOBASEICMS | VARCHAR2(1) | Considera IPI Suspenso base ICMS. | OPERACIONAL | — |
| CODUSUULTALTCOMTAB | NUMBER(8,0) | Código do último usuário que fez ateração comercial no produto. | OPERACIONAL | — |
| CODROTINAULTALTCOM | NUMBER(8,0) | Código da última rotina que fez ateração comercial no produto. | OPERACIONAL | — |
| CODROTINAULTALTCOMTAB | NUMBER(8,0) | código da última rotina que fez ateração comercial no produto tab. | OPERACIONAL | — |
| COMISSAOSERVICOPRESTADO | NUMBER(12,2) | Comissão serviço prestado. | OPERACIONAL | — |
| CODFISCALCOCOMPRA | NUMBER(8,0) | CFOP Compra e Ordem - Compra | OPERACIONAL | — |
| CODFISCALCOREMESSA | NUMBER(8,0) | CFOP Compra e Ordem - Remessa | OPERACIONAL | — |
| CODPRODFORNEC | NUMBER(6,0) | Código do Produto do Fornecedor | OPERACIONAL | — |
| PRECIFICACAOAUTOMATICA | VARCHAR2(2) | Informar se o produto poder ser precificado automáticamente | OPERACIONAL | — |
| CODTIPOUSOMED | NUMBER(1,0) | CÓDIGO DO TIPO USO MÉDICO. | OPERACIONAL | — |
| CODTIPORECEIT | NUMBER(1,0) | CÓDIGO DO TIPO USO RECEITUÁRIO. | OPERACIONAL | — |
| CUSTOFORNECSEMST | NUMBER(18,6) | Valor do Custo Fornecedor sem ST. | OPERACIONAL | — |
| CUSTOPROXIMACOMPRASEMST | NUMBER(18,6) | Valor do Custo da próxima compra sem ST. | OPERACIONAL | — |
| TIPOCUSTOTRANSF | VARCHAR2(1) | Tipo de Custo de Transferência de Venda | OPERACIONAL | — |
| CODCLASSETERAPEUTSNGPC | NUMBER(2,0) | Código da classe terapêutica na ANVISA | OPERACIONAL | — |
| USOPROLONGADOSNGPC | VARCHAR2(1) | Uso Prolongado na ANVISA\t | OPERACIONAL | — |
| VALORTARAPORPECA | NUMBER(18,6) | Valor TARA Por Peça | OPERACIONAL | — |
| TARAPORPECA | NUMBER(18,6) | TARA do Produto Por Peça | OPERACIONAL | — |
| FARMACIAPOPULAR | VARCHAR2(1) | Produto da Farmácia Popular | OPERACIONAL | — |
| PERCPRODEIC | NUMBER(18,2) | Percentual benefício PRODEIC utilizado no relatório do PRODEIC da rotina 1031 | OPERACIONAL | — |
| CODPRODANTUTICAD | VARCHAR2(20) | Código produto antes utilizar cadastro produto Winthor | OPERACIONAL | — |
| DTINICODPRODANTUTICAD | DATE | Data início código produto antes utilizar cadastro produto Winthor | OPERACIONAL | — |
| DTPRIMOVNOVCODPROD | DATE | Data primeira Movimentação novo código produto Winthor | OPERACIONAL | — |
| CODSUBMARCA | NUMBER(6,0) | Submarca do Produto | OPERACIONAL | — |
| ALTURA | NUMBER(10,4) | Altura do Produto. | OPERACIONAL | — |
| ALTURATOTAL | NUMBER(10,4) | Altura Total do Produto. | OPERACIONAL | — |
| IECTEREF | NUMBER(10,4) | Inscrição estadual do cte referenciado | OPERACIONAL | — |
| DIAMETROINTERNO | NUMBER(10,4) | Diâmetro interno do produto. | OPERACIONAL | — |
| DIAMETROEXTERNO | NUMBER(10,4) | Diâmetro externo do produto. | OPERACIONAL | — |
| DIASCONSECENT | NUMBER(2,0) | Dias úteis consecutivos para entrega | OPERACIONAL | — |
| NUMEROSSERIECONTROLADOS | NUMBER(10,0) | Quantidade de Número de serie vinculados | OPERACIONAL | — |
| NUMREGAGRMAP | VARCHAR2(10) | Número Registro Agrotóxico MAPA | OPERACIONAL | — |
| IDEMBALAGEM | NUMBER(10,0) | Código Identificação Embalagem | OPERACIONAL | — |
| TAMANHOPECA | NUMBER(10,4) | Tamanho da peça na bitola pra pesquisa na 316 | OPERACIONAL | — |
| PESOMINIMO | NUMBER(12,6) | Peso mínimo | OPERACIONAL | — |
| PESOMAXIMO | NUMBER(12,6) | Peso máximo | OPERACIONAL | — |
| DTFINUTICODPRODANTUTICAD | DATE | Data final utilização código produto antes utilizar cadastro produto Winthor | OPERACIONAL | — |
| DSCPRODANTUTICAD | VARCHAR2(60) | Descrição produto antes utilizar cadastro produto Winthor | OPERACIONAL | — |
| INDUZLOTE | VARCHAR2(1) | Induzir Lotes | OPERACIONAL | — |
| CODFISCALDEVOPLOG | NUMBER(8,0) | Código Fiscal Devolução Transf. Operador Logístico | OPERACIONAL | — |
| CODFISCALENTOPLOG | NUMBER(8,0) | Código Fiscal Entrada Transf. Operador Logístico | OPERACIONAL | — |
| IDDESTAQUE | VARCHAR2(8) | Código do cadastro de Destaques importação rotina 3006. | OPERACIONAL | — |
| TIPOEMBARQUEIMP | VARCHAR2(50) | Tipo de embarque para importação | OPERACIONAL | — |
| PERCBONIFIC | NUMBER(18,6) | % Bonificação Dinheiro | OPERACIONAL | — |
| VERBADINPORPERC | VARCHAR2(1) | Calcular verba dinheiro por percentual | OPERACIONAL | — |
| PERCBONTAB | NUMBER(14,4) | % Bonificação Mercadoria Futuro | OPERACIONAL | — |
| VLBONIFICTAB | NUMBER(18,6) | Valor Bonificação em Dinheiro Futuro | OPERACIONAL | — |
| PERCBONIFICTAB | NUMBER(18,6) | % Bonificação Dinheiro Futuro | OPERACIONAL | — |
| PERCBONOUTRASTAB | NUMBER(18,6) | % Bonificação Outras Verbas Futuro | OPERACIONAL | — |
| VLADICIONALBCICMSANTECIP | NUMBER(18,6) | Valor adicional base Icms Antecipado | OPERACIONAL | — |
| APLICPERCIVAPAUTAICMSANTECIP | VARCHAR2(1) | Aplica IVA sobre valor de pauta ICMS antecipado | OPERACIONAL | — |
| PERCICMSFRETEFOBICMSANTECIP | NUMBER(12,4) | % ICMS Frete FOB p/ calc.Icms Antecipado | OPERACIONAL | — |
| PERCMVAORIGICMSANTECIP | NUMBER(12,4) | % IVA Original ICMS Antecipado | OPERACIONAL | — |
| PERCCARGATRIBMEDIAICMSANTECIP | NUMBER(18,6) | % Carga Média tributária Icms Antecipado | OPERACIONAL | — |
| REDBASEIVAICMSANTECIP | NUMBER(18,6) | % Redução IVA Icms Antecipado | OPERACIONAL | — |
| REDBASEALIQEXTICMSANTECIP | NUMBER(18,6) | % Redução Aliquota externa ICMS Antecipado. | OPERACIONAL | — |
| CONSIDERARICMSANTECIPCUSTOCONT | VARCHAR2(1) | Considerar ICMS Antecipado no Custo Contabil | OPERACIONAL | — |
| CODSALMED | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| FORMAESTERILIZACAO | VARCHAR2(500) | Forma de Esterilização | OPERACIONAL | — |
| APLICAPERCREDALIQIPI | VARCHAR2(1) | Define se haverá redução da Alíquota de IPI | OPERACIONAL | — |
| GTINCODAUXILIARTRIB | NUMBER(2,0) | GTIN Unid. Venda Tributável | OPERACIONAL | — |
| CODAUXILIARTRIB | NUMBER(20,0) | Unidade Venda Tributável [EAN8, UPC12, EAN13, e DUN14] | OPERACIONAL | — |
| VERIFCRAMOATIVCALCST | VARCHAR2(1) | Verificar ramo de atividade para cálculo do ST | OPERACIONAL | — |
| COMODATO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| LINKFABRICANTE | VARCHAR2(100) | Link do site do fabricante para visualizar informações do produto | OPERACIONAL | — |
| PRODUSAENGRADADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODPRODENGRADADO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| FATCONVPRODENGRAD | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Sem descrição | OPERACIONAL | — |
| CODCESTDEV | VARCHAR2(7) | Sem descrição | OPERACIONAL | — |
| PERCENTUALCPRB | NUMBER(26,6) | Percentual de CPRB para o serviço | OPERACIONAL | — |
| CODIGOCNAE | NUMBER(20,0) | Código CNAE referente ao serviço | OPERACIONAL | — |
| TEMPOSERVICO | NUMBER(20,0) | Tempo de serviço para execução do serviço | OPERACIONAL | — |
| PERCENTUALINCIDENCIA | NUMBER(26,6) | Percentual de incidência para execução do serviço | OPERACIONAL | — |
| TIPOSERVICOVINCULADORECEITA | VARCHAR2(9) | Tipo de serviço vinculado a receita | OPERACIONAL | — |
| INCIDENCIACPRB | VARCHAR2(8) | Qual deve ser a incidencia do CPRB sobre o servico | OPERACIONAL | — |
| CFOPORIG | NUMBER(8,0) | Cód. Fiscal original da nota | OPERACIONAL | — |
| MODBCST | NUMBER(1,0) | Modalidade da base st nota fiscal | OPERACIONAL | — |
| MODBCSTGUIA | NUMBER(1,0) | Modalidade da base st guia | OPERACIONAL | — |
| PERCIISUSPENSO | NUMBER(8,4) | Percentual II Suspenso | OPERACIONAL | — |
| PERPISCALCDI | NUMBER(8,4) | Percentual PIS Suspenso | OPERACIONAL | — |
| PERCOFINSCALCDI | NUMBER(8,4) | Percentual CODFINS Suspenso | OPERACIONAL | — |
| ESTOQUEPORDTVALIDADE | VARCHAR2(1) | Controle de estoque por data de validade | OPERACIONAL | — |
| PESOLIQDI | NUMBER(12,6) | Peso líquido DI(Kg) | OPERACIONAL | — |
| IDINTEGRACAOCIASHOP | VARCHAR2(250) | Referência do produto no E-commerce CiaShop | OPERACIONAL | — |
| COMISSAOSERVICOFUNCIONARIO | NUMBER(12,2) | Valor comissão do funcionário | OPERACIONAL | — |
| REGISTROPECA | VARCHAR2(15) | Refere-se ao registro da peça, realizado no cadastro de peças | OPERACIONAL | — |
| GERAICMSLIVROFISCALENT | VARCHAR2(1) | Gera ICMS no Livro fiscal | OPERACIONAL | — |
| UTILIZACREDREDPISCOFINS | VARCHAR2(1) | Utiliza aliq. PIS/COFINS Suspenso | OPERACIONAL | — |
| ENVIAECOMMERCE | VARCHAR2(1) | Identifica se o produto será enviado ao e-commerce | OPERACIONAL | — |
| PERMITIRBROKERTV5 | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLFRETE | NUMBER(18,6) | Valor Frete | OPERACIONAL | — |
| ANTIDUMPING | VARCHAR2(1) | Este campo é usado pela rotina 3010 para tratar o rateio do antidumping | OPERACIONAL | — |
| PERCFUNCEP | NUMBER(18,6) | Percentual de FUNCEP | OPERACIONAL | — |
| PERCFECP | NUMBER(18,6) | Percentual de FECP | OPERACIONAL | — |
| VERIFCDESCCAIXAFECHADA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCDESCCAIXAFECHADA | NUMBER(16,8) | Sem descrição | OPERACIONAL | — |
| ENDERECAMENTOCUBAGEM | VARCHAR2(1) | Endereçamento por cubagem | OPERACIONAL | — |
| DTULTALTCAD | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCULTALTCAD | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PESOBRUTOFRETE | NUMBER(18,6) | Peso bruto do frete FOB. | OPERACIONAL | — |
| PERCCSLL | NUMBER(18,6) | Percentual do CSLL | OPERACIONAL | — |
| VLIPIPAUTATV10 | NUMBER(18,6) | Valor do IPI pauta para transferencias | OPERACIONAL | — |
| VLIPIPAUTATV10TAB | NUMBER(18,6) | Valor do IPI pauta para transferencias | OPERACIONAL | — |
| CODFISCALREMENTFUT | NUMBER(10,0) | Cod.Fiscal Remessa Entrega Futura | OPERACIONAL | — |
| CODFISCALENTENTFUT | NUMBER(10,0) | Cod.Fiscal Entrada Entrega futura | OPERACIONAL | — |
| SITTRIBUTENTFUT | VARCHAR2(3) | Sit.Tribut. Entrega Futura | OPERACIONAL | — |
| LICITUSARCAP | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| LICITPERCDESONERACAP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| USAECOMMERCEUNILEVER | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| LICITUSARDESONERAICM | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| LICITPERCDESONERAICM | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCIVA2 | NUMBER(12,4) | Alíquota de ST Outorgado | OPERACIONAL | — |
| LICITCONVENIOISENCAOICMS | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| PERCENTUALISS | NUMBER(26,6) | Indica o percentual de ISS para serviços | OPERACIONAL | — |
| EMBVENDAECOMMERCEUNILEVER | VARCHAR2(1) | Tipo da embalagem de venda no e-commerce da Unilever | OPERACIONAL | — |
| CODFISCALBENEFICSAIDA | NUMBER(10,0) | CFOP saída para beneficiamento | OPERACIONAL | — |
| CODFISCALBENEFICRETORNO | NUMBER(10,0) | CFOP remessa de retorno da materia prima | OPERACIONAL | — |
| CODFISCALBENEFICENTRADA | NUMBER(10,0) | CFOP entrada de produto acabado | OPERACIONAL | — |
| SITTRIBUTBENEFICSAIDA | VARCHAR2(3) | SITTRIBUT saída para beneficiamento | OPERACIONAL | — |
| SITTRIBUTBENEFICRETORNO | VARCHAR2(3) | SITTRIBUT remessa de retorno da materia prima | OPERACIONAL | — |
| SITTRIBUTBENEFICENTRADA | VARCHAR2(3) | SITTRIBUT entrada de produto acabado | OPERACIONAL | — |
| PERCICMSDESONERACAO | NUMBER(12,4) | Percentual de ICMS Desoneração | OPERACIONAL | — |
| ACEITATROCAINSERVIVEL | VARCHAR2(1) | Identifica se produto aceita ou não troca de inservível | OPERACIONAL | — |
| CODINSERVIVEL | NUMBER(6,0) | Código de identificação de inservível | OPERACIONAL | — |
| CARCACABATERIA | VARCHAR2(1) | Identifica se o produto é ou não carcaça de bateria | OPERACIONAL | — |
| UTILIZAPRECOFABRICA | VARCHAR2(1) | Utiliza Preço Fabrica | OPERACIONAL | — |
| ISENTOTCIF | VARCHAR2(1) | Isento do pagamento da TCIF? | OPERACIONAL | — |
| UNIDADETRIBEX | VARCHAR2(6) | Unidade tributavel do exterior a ser utilizda na NF-e | OPERACIONAL | — |
| FATORCONVTRIBEX | NUMBER(12,6) | Fator de conversão do exterior a ser utilizado na NF-e | OPERACIONAL | — |
| DESCANP | VARCHAR2(95) | Descrição do produto conforme ANP | OPERACIONAL | — |
| PERACRESCIMOIPI | NUMBER(18,6) | PERCENTUAL DE ACRÉSCIMO NO VALOR DO IPI | OPERACIONAL | — |
| CODAGREGACAO | VARCHAR2(20) | Código de agregação | OPERACIONAL | — |
| USACODAGREGACAO | VARCHAR2(1) | Utiliza o código de agregação | OPERACIONAL | — |
| ISENTOSTCOZINHAINDUSTRIAL | VARCHAR2(1) | Define se o produto é isento de ST para clientes cozinha industrial | OPERACIONAL | — |
| CODPRINCIPATIVO2 | NUMBER(10,0) | Indica o princípio ativo secundário do produto. | OPERACIONAL | — |
| BLOQUEIOACORDOPARCERIA | VARCHAR2(1) | Bloquear no Acordo de Parceria | OPERACIONAL | — |
| UTILIZAMULTIPLICADOR | VARCHAR2(1) | Utiliza multiplicador na conferência | OPERACIONAL | — |
| PGLP | NUMBER(7,4) | Sem descrição | OPERACIONAL | — |
| PGNN | NUMBER(7,4) | Sem descrição | OPERACIONAL | — |
| PGNI | NUMBER(7,4) | Sem descrição | OPERACIONAL | — |
| VPART | NUMBER(23,10) | Deve ser informado neste campo o valor por quilograma sem ICMS. | OPERACIONAL | — |
| FATORCONVERSAOBIONEXO | NUMBER(6,2) | Fator Conversão Bionexo | OPERACIONAL | — |
| PGLI | NUMBER(7,4) | Sem descrição | OPERACIONAL | — |
| PGLN | NUMBER(7,4) | Sem descrição | OPERACIONAL | — |
| USAMAIORVALORPARACALCULOICMS | VARCHAR2(1) | Usa maior valor para calculo do ICMS (Pauta de ICMS e preço de compra) | OPERACIONAL | — |
| USABASESTNOFCP | VARCHAR2(1) | Base FCP ST - Considera base do ST | OPERACIONAL | — |
| UNIDADEPADRAO | VARCHAR2(2) | Unidade Padrão de venda | OPERACIONAL | — |
| DESCRICAODINAMICA | VARCHAR2(1000) | DESCRIÇÃO DINÂMICA PARA PESQUISA DO PRODUTO | OPERACIONAL | — |
| TIPOINTEGRACAOB2B | NUMBER(4,0) | Tipo de integração com a indústria que o  produto está vinculado. | OPERACIONAL | — |
| GRAMATURALICIT | NUMBER(30,16) | Gramatura do item do Edital | OPERACIONAL | — |
| IDSOFITVIEW | VARCHAR2(10) | Indica o código do cliente na SofitView | OPERACIONAL | — |
| DTULTALTERSOFITVIEW | DATE | Indica a data que o cliente foi integrado com a SofitView | OPERACIONAL | — |
| DTEXCLUSAOSOFITVIEW | DATE | Indica a data que o cliente foi inativado na SofitView | OPERACIONAL | — |
| CODMOTISENCAOANVISA | VARCHAR2(255) | Informação de código de isenção para registro da Anvisa | OPERACIONAL | — |
| USAICMSDESONERACAO | VARCHAR2(1) | Indica se o ICMS desonerado será aproveitado na nota | OPERACIONAL | — |
| CODSAZONALIDADEMED | NUMBER(4,0) | Codigo da sazonalidade do produto | OPERACIONAL | — |
| CODADWORDS | VARCHAR2(200) | Código do AdWords | OPERACIONAL | — |
| EXIBESEMESTOQUEECOMMERCE | VARCHAR2(1) | Campo para informar se será exibido produtos sem estoque no ecommerce, uso exclusido para operações WEB. | OPERACIONAL | — |
| LINKID | VARCHAR2(255) | Campo para informar URLdo produto no ecommerce, uso exclusido para operações WEB. | OPERACIONAL | — |
| CODCAMPLOMADEE | VARCHAR2(200) | Campo para vinculo do código campanha Lomadee do ecommerce com o Winthor, uso exclusido para operações WEB. | OPERACIONAL | — |
| UTILIZAINTEGRACAOKIBON | VARCHAR2(1) | Utiliza integração Kibon DMS. | OPERACIONAL | — |
| PREDOMINANCIA | VARCHAR2(2) | Predominância do Produto | OPERACIONAL | — |
| USABASEREDICMSPRESUMIDO | VARCHAR2(1) | Utilizar Base Reduzida para Crédito Presumido | OPERACIONAL | — |
| NUMERO | NUMBER(9,2) | Sem descrição | OPERACIONAL | — |
| NUMEROCX | NUMBER(9,2) | Indica o numero do endereço do produto. | OPERACIONAL | — |
| ALIQUOTATCIF | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CLASSEVENDAQT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PMPFMEDICAMENTO | NUMBER(18,6) | PMPF do Medicamento | OPERACIONAL | — |
| PRECOFABRICA | NUMBER(18,6) | Preço Fábrica do Medicamento | OPERACIONAL | — |
| USAPMPFBASEST | VARCHAR2(1) | Usa Preço Máximo Pessoa Física como Base de ST | OPERACIONAL | — |
| USAPFABBASEST | VARCHAR2(1) | Usa Preço de Fábrica como Base de ST | OPERACIONAL | — |
| PERCREDPMPF | NUMBER(12,4) | Alíquota de redução do Preço Máximo Pessoa Física | OPERACIONAL | — |
| PERCREDPFAB | NUMBER(12,4) | Alíquota de redução do Preço de Fábrica | OPERACIONAL | — |
| OBSCONTXCAMPO | VARCHAR2(20) | Preenchimento do grupo "obsItem", de uso livre do Contribuinte para identificação do campo | OPERACIONAL | — |
| OBSCONTXTEXTO | VARCHAR2(60) | Preenchimento do grupo "obsItem" no XML, de uso livre do Contribuinte para conteúdo | OPERACIONAL | — |
| OBSFISCOXCAMPO | VARCHAR2(20) | Preenchimento do grupo "obsItem" no XML, de uso livre do Fisco para identificação do campo | OPERACIONAL | — |
| OBSFISCOXTEXTO | VARCHAR2(60) | Preenchimento do grupo "obsItem" no XML, de uso livre do Fisco para conteúdo | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| CODCA | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| CONVENIOISENCAOICMSMED | VARCHAR2(1) | Participa do Convênio Isenção ICMS | OPERACIONAL | — |
| USAMAIORVALORPARACALCULOIPI | VARCHAR2(1) | Considera maior entre Preço Líquido e Pauta IPI/Valor IPI | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |
| PERMITEMULTIPLICACAOPDV | VARCHAR2(1) | Permite multiplicar o produto na venda | OPERACIONAL | — |
| CUSTOREPANT2 | NUMBER(18,6) | Preço tabela anterior 2 | OPERACIONAL | — |
| CUSTOREPANT3 | NUMBER(18,6) | Preço tabela anterior 3 | OPERACIONAL | — |
| CALCIPILITRAGEM | VARCHAR2(1) | Calcular IPI por litragem | OPERACIONAL | — |
| VLIPILITRAGEM | NUMBER(22,10) | Valor de IPI por litragem | OPERACIONAL | — |
| CONSIDERAPRECOFIXOSEMIMPOSTO | VARCHAR2(1) | Considera o preço fixo sem imposto. | OPERACIONAL | — |
| CODPRODAUX | VARCHAR2(20) | CODIGO DE PRODUTO AUXILIAR INTERNO, USADO EM FLUXO DE IMPORTAÇÃO FULFILLMENT | OPERACIONAL | — |

---

## 🏷️ Classificação de Mercadoria (`TIPOMERC`) - Rotina 203 do WinThor

Na rotina **203 - Cadastrar Produto** do WinThor, a coluna `TIPOMERC` (`VARCHAR2(2)`) define o tipo de mercadoria do produto. No ecossistema **Insights Navigator**, apenas os produtos do tipo **Liberado (L)** são classificados como **Produtos para Revenda** (`revenda = true`). Todos os demais tipos são classificados como **Uso Interno / Consumo / Insumos** (`revenda = false`).

### Tabela de Referência (Rotina 203)

| Código | Descrição no WinThor | Classificação no Insights Navigator | `revenda` (Supabase) |
|---|---|---|---|
| **L** | **Liberado** | **Produto para Revenda** | `true` |
| **BC** | Boi Casado | Uso Interno / Operacional | `false` |
| **BD** | Brinde | Uso Interno / Consumo | `false` |
| **CB** | Cesta Básica | Uso Interno / Consumo | `false` |
| **EM** | Embalagem | Uso Interno / Insumo | `false` |
| **KT** | KIT | Uso Interno / Composição | `false` |
| **MC** | Material de Consumo | Uso Interno / Consumo | `false` |
| **ME** | Material de Escritório | Uso Interno / Consumo | `false` |
| **PB** | Material de Publicidade | Uso Interno / Marketing | `false` |
| **MP** | Matéria Prima | Uso Interno / Fabricação | `false` |
| **M** | Monitorado | Uso Interno / Especial | `false` |
| **MA** | Monitorado Alto Custo | Uso Interno / Especial | `false` |
| **PL** | Papel | Uso Interno / Consumo | `false` |
| **PA** | Produto Acabado | Uso Interno / Industrial | `false` |
| **RE** | Reagentes | Uso Interno / Laboratório | `false` |
| **SA** | Semi Acabado | Uso Interno / Industrial | `false` |
| **SS** | Serviços | Uso Interno / Serviço | `false` |
| **SP** | Sub-Produto | Uso Interno / Resíduo | `false` |
| **SF** | Suprimento de Fabricação | Uso Interno / Insumo | `false` |
| **VA** | Vasilhame | Uso Interno / Embalagem | `false` |

### Regra de Extração SQL no Integrador:
```sql
UPPER(TRIM(NVL(P.TIPOMERC, ''))) AS "tipomerc",
CASE 
  WHEN UPPER(TRIM(NVL(P.TIPOMERC, ''))) = 'L' AND NVL(P.REVENDA, 'S') <> 'N' THEN 'S'
  ELSE 'N'
END AS "revenda"
```

O integrador sincroniza tanto o campo booleano `revenda` quanto o código original `tipo_merc` (`VARCHAR`/`TEXT` no Supabase) para permitir análises detalhadas por tipo de mercadoria.

---
*Documentação atualizada conforme parametrização da Rotina 203.*
