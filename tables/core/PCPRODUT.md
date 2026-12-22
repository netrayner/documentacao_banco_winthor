# 📊 Tabela: PCPRODUT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código — Código identificador do produto | CHAVE PRIMÁRIA (PK) | [PCPRODFILIAL](../outros/PCPRODFILIAL.md) |
| DESCRICAO | VARCHAR2(40) | Descrição — Descrição do produto | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(12) | Embalagem — Unidade da embalagem de venda do produto | OPERACIONAL | — |
| UNIDADE | VARCHAR2(2) | Unidade de venda — Unidade de venda (controle do estoque) | OPERACIONAL | — |
| PESOLIQ | NUMBER(12,6) | Peso líquido (Kg) — Indica Peso Líquido do produto | OPERACIONAL | — |
| PESOBRUTO | NUMBER(12,6) | Peso bruto (Kg) — Indica Peso Bruto do produto | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Departamento — Código do departamento vinculado ao produto, cadastro rotina 513 | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Seção — Código da Seção vinculado ao produto cadastro, rotina 571 | OPERACIONAL | [PCSECAO](PCSECAO.md) (lógica) |
| PCOMINT1 | NUMBER(6,2) | % Vendedor interno | OPERACIONAL | — |
| TEMREPOS | NUMBER(4,0) | Tempo de reposição estoque(dias) — Quantidade de dias para reposição do produto no estoque, utilizado para calculo da sugestão de compra | OPERACIONAL | — |
| QTUNIT | NUMBER(6,2) | Qtde unit.embalagem(Venda) — Quantidade unitária na embalagem de venda | OPERACIONAL | — |
| OBS | VARCHAR2(2) | Observação: | OPERACIONAL | — |
| PCOMREP1 | NUMBER(6,2) | % Representante | OPERACIONAL | — |
| PCOMEXT1 | NUMBER(6,2) | % Vendedor externo | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Fornecedor — Código do fornecedor vinculado ao produto, cadastro rotina 202 | CHAVE ESTRANGEIRA (FK) | [PCFORNEC](PCFORNEC.md) |
| DTCADASTRO | DATE | Dt.Cadastro — Data do cadastro do produto | OPERACIONAL | — |
| VOLUME | NUMBER(20,8) | Volume(m3) — Indica o volume do produto M³ | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Unidade Venda [EAN8, UPC12, EAN13, e DUN14] — Indica qual é o código de barras do produto na unidade de venda. | OPERACIONAL | — |
| CLASSE | VARCHAR2(1) | Classe produto | OPERACIONAL | — |
| LASTROPAL | NUMBER(10,4) | Lastro — É o número de embalagens (unidades) masters que formam a base do palete. | OPERACIONAL | — |
| ALTURAPAL | NUMBER(10,4) | Altura — É o número de latros que formam a altura máxima permitida da carga no palete, ou seja, este número é limitado pela altura e peso máximos do palete. | OPERACIONAL | — |
| QTTOTPAL | NUMBER(8,2) | Qtde total palete — É a norma de paletização (lastro x camada), ou seja, o total de embalagens (unidades) masters que formam o palete. | OPERACIONAL | — |
| PRAZOVAL | NUMBER(4,0) | Prazo validade(dias) | OPERACIONAL | — |
| QTUNITCX | NUMBER(8,2) | Qtde embalagem master(Compra) — Quantas unidade de compra vem na unidade de venda? | OPERACIONAL | — |
| REVENDA | VARCHAR2(1) | Revenda — Define se o produto é para revenda. | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Produto importado — Define se o produto é importado utilizado no módulo de importação. | OPERACIONAL | — |
| FOLHAROSTO | VARCHAR2(1) | FOLHAROSTO | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data Exclusão | OPERACIONAL | — |
| MODULO | NUMBER(2,0) | Módulo — Endereçamento do produto, módulo são considerados depósitos dentro do sistema | OPERACIONAL | — |
| RUA | NUMBER(4,0) | Rua — Endereçamento do produto, Indica a Rua do produtos. Rua são considerados os corredores de movimentação. | OPERACIONAL | — |
| APTO | NUMBER(4,0) | Apartamento — Endereçamento do produto, Indica o Apartamento do produto. Apartamentos são considerados os andares dos paletes. | OPERACIONAL | — |
| DTULTALTCOM | DATE | Data da ultima alteração de comissão. | OPERACIONAL | — |
| CAMPANHA | VARCHAR2(1) | Campanha(excluido) | OPERACIONAL | — |
| CODPRODPRINC | NUMBER(6,0) | Cód. prod. principal — Define se o produto é master(mesmo código de produto) ou filho(código diferente) | OPERACIONAL | — |
| OBS2 | VARCHAR2(2) | Fora de linha — Define se o produto está fora de linha para compra | OPERACIONAL | — |
| PERCIPI | NUMBER(14,4) | % IPI — Percentual IPI utilizado na entrada da mercadoria | OPERACIONAL | — |
| UNIDADEMASTER | VARCHAR2(2) | Unidade master de compra — Unidade de compra junto ao fornecedor | OPERACIONAL | — |
| CORREDOR | VARCHAR2(4) | CORREDOR | OPERACIONAL | — |
| LARGURAM3 | NUMBER(10,6) | Largura do produto na norma pallete. | OPERACIONAL | — |
| ALTURAM3 | NUMBER(10,6) | Altura do produto na norma pallete. | OPERACIONAL | — |
| COMPRIMENTOM3 | NUMBER(10,6) | Comprimento do produto na norma pallete. | OPERACIONAL | — |
| TIPORESTRICAO | VARCHAR2(1) | Tipo de restição para venda e separação de mercadoria. | OPERACIONAL | — |
| QTTOTPALFRAC | NUMBER(6,2) | Quantidade total pallete orçado. | OPERACIONAL | — |
| DV | NUMBER(1,0) | Dv | OPERACIONAL | — |
| CLASSEVENDA | VARCHAR2(1) | Clase venda do produto. | OPERACIONAL | — |
| CLASSEMC | VARCHAR2(1) | Classe margem do produto | OPERACIONAL | — |
| CLASSEESTOQUE | VARCHAR2(1) | Classe estoque | OPERACIONAL | — |
| CLASSECOMPRA | VARCHAR2(1) | Classe compra | OPERACIONAL | — |
| PERICM | NUMBER(12,4) | Descricao coluna PERICM | OPERACIONAL | — |
| PERCDESC | NUMBER(12,4) | Total desconto — Total de desconto dentro da NF concedidos | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | Vl.Pauta | OPERACIONAL | — |
| PERCBON | NUMBER(14,4) | % Bonific.Mercadoria — Percentual de bonificação em mercadoria utilizado nos pedidos de compra | OPERACIONAL | — |
| PERCFRETE | NUMBER(14,4) | % Frete CIF — Percentual de frete CIF concedido na NF entrada | OPERACIONAL | — |
| MOEDA | VARCHAR2(1) | Moeda | OPERACIONAL | — |
| DTDOLAR | VARCHAR2(1) | Data Conv.Dolar | OPERACIONAL | — |
| DESCRICAO1 | VARCHAR2(45) | Descrição 1 | OPERACIONAL | — |
| DESCRICAO2 | VARCHAR2(45) | Descrição 2 | OPERACIONAL | — |
| DESCRICAO3 | VARCHAR2(45) | Descrição 3 | OPERACIONAL | — |
| DESCRICAO4 | VARCHAR2(45) | Descrição 4 | OPERACIONAL | — |
| CLASSIFICFISCAL | VARCHAR2(20) | Classificação fiscal(Tare DF) | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Custo de reposição da fabrica. | OPERACIONAL | — |
| DTULTALTCUSTOREP | DATE | Data da ultima atualização do custo reposição da fabrica. | OPERACIONAL | — |
| NBM | VARCHAR2(15) | NCM — Nomenclatura Comum do Mercosul que posiciona a mercadoria para efeitos tributação. | OPERACIONAL | — |
| CODFAB | VARCHAR2(30) | Cód. Fábrica — Código do produto utilizado pelo fornecedor destacado na NF de entrada. | OPERACIONAL | — |
| TRIBFEDERAL | VARCHAR2(15) | TRIBFEDERAL | OPERACIONAL | — |
| PERCIPIVENDA | NUMBER(10,2) | PERCIPIVENDA | OPERACIONAL | — |
| PERCDESC1 | NUMBER(12,4) | % Desconto comercial 1 — Desconto comercial concedido pelo fornecedor dentro da NF | OPERACIONAL | — |
| PERCDESC2 | NUMBER(12,4) | % Desconto comercial 2 — Desconto comercial concedido pelo fornecedor dentro da NF | OPERACIONAL | — |
| PERCDESC3 | NUMBER(12,4) | % Desconto comercial 3 — Desconto comercial concedido pelo fornecedor dentro da NF | OPERACIONAL | — |
| PERCDESC4 | NUMBER(12,4) | % Desconto comercial 4 — Desconto comercial concedido pelo fornecedor dentro da NF | OPERACIONAL | — |
| PERICMSANTECIPADO | NUMBER(14,4) | % ICMS Antecipado — Percentual de ICMS antecipado utilizado na entrada da mercadoria | OPERACIONAL | — |
| CODPRODSIMILAR | NUMBER(6,0) | CODPRODSIMILAR | OPERACIONAL | — |
| CODCATEGORIA | NUMBER(6,0) | Categoria — Código da Categoria vinculado ao produto, cadastro rotina 549 | OPERACIONAL | [PCCATEGORIA](PCCATEGORIA.md) (lógica) |
| CODSUBCATEGORIA | NUMBER(6,0) | Sub-Categoria — Código da Sub-Categoria vinculado ao produto, cadastro rotina 569 | OPERACIONAL | [PCSUBCATEGORIA](../outros/PCSUBCATEGORIA.md) (lógica) |
| CODFILIAL | VARCHAR2(2) | Código filial — Vincula o produto somente a uma filial, caso seja nulo(ESC), esse produto será utilizado em todas as filiais. | OPERACIONAL | [PCFILIAL](PCFILIAL.md) (lógica) |
| TIPODESCARGA | VARCHAR2(1) | Tipo de calculo descarga — Indica se o calculo de receita de descarga será por peso ou volume | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status | OPERACIONAL | — |
| PERCOUTRASDESP | NUMBER(14,4) | % Outras despesas dentro NF — Percentual outras despesas dentro da NF entrada | OPERACIONAL | — |
| PERCFRETEFOB | NUMBER(18,6) | % Frete FOB — Percentual de frete FOB concedido na NF entrada | OPERACIONAL | — |
| PERCDESPADICIONAL | NUMBER(14,4) | % ST GUIA — Percentual de ST utilizado na entrada da mercadoria | OPERACIONAL | — |
| PERCDESPFIN | NUMBER(14,4) | PERCDESPFIN | OPERACIONAL | — |
| VLBONIFIC | NUMBER(18,6) | Vlr. Bonific. Dinheiro — Percentual de bonificação em mercadoria utilizado nos pedidos de compra | OPERACIONAL | — |
| PRECOFIXO | VARCHAR2(1) | Preço fixo | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Pis/Cofins Retido — Define se o PIS/COFINS Retido na fonte. | OPERACIONAL | — |
| PERCCOMMOT | NUMBER(8,2) | Percentual comissão motorista. | OPERACIONAL | — |
| IVARESSARC | NUMBER(10,2) | Percentual IVA ressarcimento. | OPERACIONAL | — |
| ICMSRESSARC | NUMBER(10,2) | Percentual ICMS ressarcimento. | OPERACIONAL | — |
| TIPOVOLUMEDESCARGA | VARCHAR2(2) | Tipo Vol.descarga — Indica se a descarga do produto será Caixa ou Fardo | OPERACIONAL | — |
| COMISSAOFIXA | VARCHAR2(1) | COMISSAOFIXA | OPERACIONAL | — |
| USACLASSIFICACAO | VARCHAR2(1) | Utiliza classificação arroz | OPERACIONAL | — |
| PERCIVAICMANTECIP | NUMBER(10,2) | PERCIVAICMANTECIP | OPERACIONAL | — |
| PERCALIQINTICMANTECIP | NUMBER(12,4) | PERCALIQINTICMANTECIP | OPERACIONAL | — |
| PERCALIQEXTICMANTECIP | NUMBER(12,4) | PERCALIQEXTICMANTECIP | OPERACIONAL | — |
| PERCICMRED | NUMBER(12,4) | % ICMS Red. — Percentual alíquota reduzida de ICMS utilizado na entrada da mercadoria | OPERACIONAL | — |
| PERCIVA | NUMBER(12,4) | % IVA — Percentual de IVA para calculo do ST utilizado na entrada da mercadoria | OPERACIONAL | — |
| PERCALIQINT | NUMBER(12,4) | % Aliq.Interna — Percentual alíquota interna(ICMS da NF entrada) para calculo do ST utilizado na entrada da mercadoria | OPERACIONAL | — |
| PERCALIQEXT | NUMBER(12,4) | % Aliq.Externa — Percentual alíquota externa(venda dentro do estado) para calculo do ST utilizado na entrada da mercadoria | OPERACIONAL | — |
| CODAUXILIAR2 | NUMBER(14,0) | Código barra embalagem master. | OPERACIONAL | — |
| VENDADIRETA | VARCHAR2(1) | VENDADIRETA | OPERACIONAL | — |
| PASSELIVRE | VARCHAR2(1) | Passa livre | OPERACIONAL | — |
| MODULO2 | NUMBER(2,0) | MODULO2 | OPERACIONAL | — |
| RUA2 | NUMBER(4,0) | RUA2 | OPERACIONAL | — |
| NUMERO2 | NUMBER(6,2) | NUMERO2 | OPERACIONAL | — |
| APTO2 | NUMBER(2,0) | APTO2 | OPERACIONAL | — |
| CODPASSEFISCAL | NUMBER(8,0) | Cód.Passe fiscal | OPERACIONAL | — |
| TIPOALTURAPALETE | NUMBER(2,0) | Tp.Altura palete — Campo específico para integração | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(20) | Nº Lote | OPERACIONAL | — |
| DTVENC | DATE | Dt.Vencimento | OPERACIONAL | — |
| PERINDENIZ | NUMBER(5,2) | Indenização | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | % PIS — Percentual de PIS utilizado na entrada da mercadoria | OPERACIONAL | — |
| MULTIPLO | NUMBER(18,6) | Múltiplo — Indica qual é o múltiplo do produto, não poderá realizar operações se a quantidade não for multipla ao informado nesse campo | OPERACIONAL | — |
| VLVENDATEMP | NUMBER(16,2) | VLVENDATEMP | OPERACIONAL | — |
| TIPOMERC | VARCHAR2(2) | Tipo de mercadoria | OPERACIONAL | — |
| NORMAFORNECEDOR | VARCHAR2(10) | Norma Fornec. | OPERACIONAL | — |
| TIPOCALCST | VARCHAR2(1) | TIPOCALCST | OPERACIONAL | — |
| PERICMFRETE | NUMBER(8,4) | PERICMFRETE | OPERACIONAL | — |
| LOTEMINCOMPRA | NUMBER(14,2) | LOTEMINCOMPRA | OPERACIONAL | — |
| TIPOSUGCOMPRA | VARCHAR2(2) | TIPOSUGCOMPRA | OPERACIONAL | — |
| LOTEINCCOMPRA | NUMBER(14,2) | LOTEINCCOMPRA | OPERACIONAL | — |
| LOTEPRODUCAO | NUMBER(14,2) | LOTEPRODUCAO | OPERACIONAL | — |
| AUTORIZATIPO4 | VARCHAR2(1) | AUTORIZATIPO4 | OPERACIONAL | — |
| ACEITAVENDAFRACAO | VARCHAR2(1) | Aceita venda fracionada | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Cód. Funcionário cadastro — Código do usuário que cadastrou o produto | OPERACIONAL | [PCEMPR](PCEMPR.md) (lógica) |
| CODFUNCULTALTER | NUMBER(8,0) | Cód. Funcionário últ.alteração — Código do usuário que fez a última alteração no cadastro | OPERACIONAL | [PCEMPR](PCEMPR.md) (lógica) |
| CODFISCAL | NUMBER(10,0) | CODFISCAL | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | SITTRIBUT | OPERACIONAL | — |
| MARGEMMIN | NUMBER(4,2) | % Margem mínima de venda | OPERACIONAL | — |
| FLAGS | VARCHAR2(1) | FLAGS | OPERACIONAL | — |
| FLAG0 | VARCHAR2(2) | FLAG0 | OPERACIONAL | — |
| FLAG1 | VARCHAR2(2) | FLAG1 | OPERACIONAL | — |
| FLAG2 | VARCHAR2(2) | FLAG2 | OPERACIONAL | — |
| LARGURAARM | NUMBER(10,6) | LARGURAARM | OPERACIONAL | — |
| COMPRIMENTOARM | NUMBER(10,6) | COMPRIMENTOARM | OPERACIONAL | — |
| ALTURAARM | NUMBER(10,6) | ALTURAARM | OPERACIONAL | — |
| VOLUMEARM | NUMBER(20,8) | VOLUMEARM | OPERACIONAL | — |
| CAMAPAPAL | NUMBER(10,4) | CAMAPAPAL | OPERACIONAL | — |
| TIPOPROD | NUMBER(2,0) | Produto miudeza | OPERACIONAL | — |
| TIPOPAL | NUMBER(2,0) | TIPOPAL | OPERACIONAL | — |
| TIPOARM | NUMBER(2,0) | TIPOARM | OPERACIONAL | — |
| CAPACIDADEPICKING | NUMBER(8,2) | CAPACIDADEPICKING | OPERACIONAL | — |
| CODCARACPROD | NUMBER(6,0) | Descricao coluna CODCARACPROD | OPERACIONAL | — |
| CODTIPOESTRUTURA | NUMBER(3,0) | CODTIPOESTRUTURA | OPERACIONAL | — |
| RESTRICAOBLOCADO | NUMBER(3,0) | RESTRICAOBLOCADO | OPERACIONAL | — |
| PONTOREPOSICAO | NUMBER(8,2) | Ponto de reposição | OPERACIONAL | — |
| TIPOPALPUL | NUMBER(2,0) | TIPOPALPUL | OPERACIONAL | — |
| CODTIPOESTRUTURAPUL | NUMBER(3,0) | CODTIPOESTRUTURAPUL | OPERACIONAL | — |
| CODPRODMASTER | NUMBER(6,0) | Cód.prod. Master — Define se o produto é o principal (mesmo código de produto) ou filho(código diferente) | OPERACIONAL | — |
| QTUNITCT | NUMBER(6,2) | QTUNITCT | OPERACIONAL | — |
| RUACT | NUMBER(4,0) | RUACT | OPERACIONAL | — |
| NUMEROCT | NUMBER(6,2) | NUMEROCT | OPERACIONAL | — |
| APTOCT | NUMBER(2,0) | APTOCT | OPERACIONAL | — |
| MODULOCT | NUMBER(2,0) | MODULOCT | OPERACIONAL | — |
| RUACX | NUMBER(4,0) | Rua — Endereçamento do produto. Indica a Rua do produtos. Rua são considerados os corredores de movimentação. | OPERACIONAL | — |
| APTOCX | NUMBER(4,0) | Apartamento — Endereçamento do produto. Indica o Apartamento do produto. Apartamentos são considerados os andares dos paletes. | OPERACIONAL | — |
| MODULOCX | NUMBER(2,0) | Módulo — Endereçamento do produto, módulo são considerados depósitos dentro do sistema | OPERACIONAL | — |
| UNIDADECT | VARCHAR2(2) | UNIDADECT | OPERACIONAL | — |
| VLPAUTA | NUMBER(18,6) | Valor pauta — Valor de pauta para calculo do ST utilizado na entrada da mercadoria | OPERACIONAL | — |
| VLPAUTAIPI | NUMBER(18,6) | Informar valor da pauta do IPI na tabela PCPRODUT. | OPERACIONAL | — |
| EMBALAGEMMASTER | VARCHAR2(12) | Embalagem Master — Unidade da embalagem de Master do produto | OPERACIONAL | — |
| EMBALAGEMCT | VARCHAR2(12) | EMBALAGEMCT | OPERACIONAL | — |
| NUMDIASMAXVENDA | NUMBER(3,0) | NUMDIASMAXVENDA | OPERACIONAL | — |
| USAALIQCREDICMSDIFER | VARCHAR2(1) | USAALIQCREDICMSDIFER | OPERACIONAL | — |
| PERCALIQCREDICMSDIFEREST | NUMBER(5,2) | PERCALIQCREDICMSDIFEREST | OPERACIONAL | — |
| PERCALIQCREDICMSDIFERINTER | NUMBER(5,2) | PERCALIQCREDICMSDIFERINTER | OPERACIONAL | — |
| PSICOTROPICO | VARCHAR2(1) | Psicotrópico | OPERACIONAL | — |
| CODLINHAPROD | NUMBER(6,0) | Linha do Produto — indica qual é a linha que o produto pertence cadastro rotina 559. | OPERACIONAL | — |
| CUSTOREPTAB | NUMBER(18,6) | Preço compra fáb.futuro — Preço de compra futuro, cadastrado e atualizado pela rotina 240. | OPERACIONAL | — |
| PRECOMAXCONSUM | NUMBER(18,6) | Preço máximo comsumidor atual | OPERACIONAL | — |
| PRECOMAXCONSUMTAB | NUMBER(18,6) | Preço máximo comsumidor futuro | OPERACIONAL | — |
| PERCDESC5 | NUMBER(12,4) | % Desconto comercial 5 — Desconto comercial concedido pelo fornecedor dentro da NF | OPERACIONAL | — |
| NUMLISTAINVENTROT | NUMBER(6,0) | Nº Listagem — Indica que o produto pertence a uma determinada lista para a realização de inventários rotativos constantes. | OPERACIONAL | — |
| NUMSEQINVENTROT | NUMBER(6,0) | Nº Seq.item na listagem — Indica qual é a sequência do item na lista que está informado para o produto no linventário | OPERACIONAL | — |
| MEDICAMENTOHOSPITALAR | VARCHAR2(1) | MEDICAMENTOHOSPITALAR | OPERACIONAL | — |
| PERCBONIFICVENDA | NUMBER(5,2) | % Bonificação de Venda | OPERACIONAL | — |
| PRINCIPIOATIVO | VARCHAR2(100) | PRINCIPIOATIVO | OPERACIONAL | — |
| TIPOTRIBUTMEDIC | VARCHAR2(2) | Tipo Trib. Medicamento | OPERACIONAL | — |
| DEPOSITO | NUMBER(3,0) | DEPOSITO | OPERACIONAL | — |
| PREDIO | NUMBER(3,0) | PREDIO | OPERACIONAL | — |
| NIVEL | NUMBER(3,0) | NIVEL | OPERACIONAL | — |
| CODEQUIPE | NUMBER(4,0) | CODEQUIPE | OPERACIONAL | — |
| PERCSUFRAMA | NUMBER(12,4) | %Suframa/Repasse — A Superintendência da Zona Franca de Manaus (Suframa) é uma autarquia vinculada ao Ministério do Desenvolvimento, Indústria e Comércio Exterior que administra a Zona Franca de Manaus - ZFM, | OPERACIONAL | — |
| EXPORTABALANCA | VARCHAR2(1) | Exportação para balança | OPERACIONAL | — |
| CODINFNUTRI | NUMBER(14,0) | Código informação nutricional | OPERACIONAL | — |
| SOMENTETV3 | VARCHAR2(1) | SOMENTETV3 | OPERACIONAL | — |
| PCOMTLMKT | NUMBER(6,2) | PCOMTLMKT | OPERACIONAL | — |
| SEQTABPRECO | NUMBER(4,0) | Sequência | OPERACIONAL | — |
| QTPONTOPEDIDO | NUMBER(20,8) | QTPONTOPEDIDO | OPERACIONAL | — |
| QTMINPRODUZIR | NUMBER(20,8) | QTMINPRODUZIR | OPERACIONAL | — |
| PRAZOMEDIOPRODUCAO | NUMBER(5,0) | PRAZOMEDIOPRODUCAO | OPERACIONAL | — |
| NOMECOMERCIAL | VARCHAR2(100) | NOMECOMERCIAL | OPERACIONAL | — |
| FRACAOSEPARACAO | NUMBER(20,8) | Fração de separação | OPERACIONAL | — |
| FATORTRANSF | NUMBER(18,6) | FATORTRANSF | OPERACIONAL | — |
| TAMANHOLOTEFAB | NUMBER(18,6) | TAMANHOLOTEFAB | OPERACIONAL | — |
| VELOCIDADEESP | NUMBER(18,6) | VELOCIDADEESP | OPERACIONAL | — |
| VELOCIDADEOPERACIONAL | NUMBER(18,6) | VELOCIDADEOPERACIONAL | OPERACIONAL | — |
| EFICIENCIAOPERACIONAL | NUMBER(10,2) | EFICIENCIAOPERACIONAL | OPERACIONAL | — |
| CODFILIALPRODUTORA | VARCHAR2(2) | CODFILIALPRODUTORA | OPERACIONAL | — |
| FATORUNFARM | NUMBER(10,0) | FATORUNFARM | OPERACIONAL | — |
| VOLUMEREC | NUMBER(20,8) | VOLUMEREC | OPERACIONAL | — |
| PRAZO | NUMBER(4,0) | PRAZO | OPERACIONAL | — |
| PRAZOENTR | NUMBER(3,0) | PRAZOENTR | OPERACIONAL | — |
| CODPRINCIPATIVO | NUMBER(10,0) | Principio ativo — Indica o principio ativo do produto, gerlmente medicamentos. | OPERACIONAL | — |
| CODPRODSINTEGRA | VARCHAR2(20) | Cód. Produto Sintegra | OPERACIONAL | — |
| TIPORESTRICAOMED | VARCHAR2(2) | TIPORESTRICAOMED | OPERACIONAL | — |
| INFORMACOESTECNICAS | VARCHAR2(500) | Informações técnicas | OPERACIONAL | — |
| FRETEESPECIAL | VARCHAR2(1) | Usa frete especial | OPERACIONAL | — |
| DIRFOTOPROD | VARCHAR2(100) | Diretório para foto do produto — Indica o caminho para que as demais rotinas localizem a imagem salva do produto. | OPERACIONAL | — |
| CUSTOREPMC | NUMBER(18,6) | CUSTOREPMC | OPERACIONAL | — |
| TIPOMP | VARCHAR2(2) | TIPOMP | OPERACIONAL | — |
| PESOBRUTOMASTER | NUMBER(10,3) | Peso Master — Indica o peso bruto da embalagem master | OPERACIONAL | — |
| PESOLIQMASTER | NUMBER(10,3) | PESOLIQMASTER | OPERACIONAL | — |
| PCKROTATIVO | VARCHAR2(1) | PCKROTATIVO | OPERACIONAL | — |
| PRAZOEXPURGO | NUMBER(3,0) | PRAZOEXPURGO | OPERACIONAL | — |
| NUMULTEXPURGO | NUMBER(10,0) | NUMULTEXPURGO | OPERACIONAL | — |
| DTULTEXPURGO | DATE | DTULTEXPURGO | OPERACIONAL | — |
| DTPROXEXPURGO | DATE | DTPROXEXPURGO | OPERACIONAL | — |
| PERCDESC6 | NUMBER(12,4) | % Desconto comercial 6 — Desconto comercial concedido pelo fornecedor dentro da NF | OPERACIONAL | — |
| PERCDESC7 | NUMBER(12,4) | % Desconto comercial 7 — Desconto comercial concedido pelo fornecedor dentro da NF | OPERACIONAL | — |
| PERCDESC8 | NUMBER(12,4) | % Desconto comercial 8 — Desconto comercial concedido pelo fornecedor dentro da NF | OPERACIONAL | — |
| PERCDESC9 | NUMBER(12,4) | % Desconto comercial 9 — Desconto comercial concedido pelo fornecedor dentro da NF | OPERACIONAL | — |
| PERCDESC10 | NUMBER(12,4) | % Desconto comercial 10 — Desconto comercial concedido pelo fornecedor dentro da NF | OPERACIONAL | — |
| NUMORIGINAL | VARCHAR2(20) | Número original | OPERACIONAL | — |
| DEPOSITOCX | NUMBER(3,0) | DEPOSITOCX | OPERACIONAL | — |
| PREDIOCX | NUMBER(3,0) | PREDIOCX | OPERACIONAL | — |
| NIVELCX | NUMBER(3,0) | NIVELCX | OPERACIONAL | — |
| PONTOREPOSICAOCX | NUMBER(8,2) | PONTOREPOSICAOCX | OPERACIONAL | — |
| CAPACIDADEPICKINGCX | NUMBER(8,2) | CAPACIDADEPICKINGCX | OPERACIONAL | — |
| DENOMINACAOCOMUNBRASILEIRA | VARCHAR2(10) | DENOMINACAOCOMUNBRASILEIRA | OPERACIONAL | — |
| PERCTOLERANCIAVAL | NUMBER(6,3) | PERCTOLERANCIAVAL | OPERACIONAL | — |
| DESCRICAO5 | VARCHAR2(45) | Descrição 5 | OPERACIONAL | — |
| DESCRICAO6 | VARCHAR2(45) | Descrição 6 | OPERACIONAL | — |
| DESCRICAO7 | VARCHAR2(45) | Descrição 7 | OPERACIONAL | — |
| CUSTOPROXIMACOMPRA | NUMBER(18,6) | CUSTOPROXIMACOMPRA | OPERACIONAL | — |
| CODDISTRIB | VARCHAR2(4) | Distribuição — Indica o código da distribuição, utilizado para determinar se a separação será por Pedido ou por Rua | OPERACIONAL | — |
| ABASTEPALETE | VARCHAR2(1) | ABASTEPALETE | OPERACIONAL | — |
| ABASTEPALETECX | VARCHAR2(1) | ABASTEPALETECX | OPERACIONAL | — |
| FRACIONADO | VARCHAR2(1) | Fracionado | OPERACIONAL | — |
| MEDCODFUNCLIBVENDA | NUMBER(8,0) | MEDCODFUNCLIBVENDA | OPERACIONAL | — |
| MEDDTLIBVENDA | DATE | MEDDTLIBVENDA | OPERACIONAL | — |
| CODNESTLETERCEIROS | VARCHAR2(15) | CODNESTLETERCEIROS | OPERACIONAL | — |
| FATORCONVERSAONESTLE | NUMBER(10,6) | FATORCONVERSAONESTLE | OPERACIONAL | — |
| PERCVENDA | NUMBER(5,2) | Indica o percentual negociado na venda. | OPERACIONAL | — |
| CONFAZ | VARCHAR2(1) | CONFAZ | OPERACIONAL | — |
| MULTIPLO2 | NUMBER(18,6) | MULTIPLO2 | OPERACIONAL | — |
| ANVISANUMREGMED | VARCHAR2(20) | ANVISANUMREGMED | OPERACIONAL | — |
| ANVISAQTEMBALAGEM | NUMBER(5,0) | ANVISAQTEMBALAGEM | OPERACIONAL | — |
| ANVISAFORMAFARM | VARCHAR2(20) | ANVISAFORMAFARM | OPERACIONAL | — |
| ANVISAVIAADM | VARCHAR2(20) | ANVISAVIAADM | OPERACIONAL | — |
| ANVISACLASTERAPEUTICA | VARCHAR2(40) | ANVISACLASTERAPEUTICA | OPERACIONAL | — |
| ANVISAUSOCONTINUO | VARCHAR2(1) | ANVISAUSOCONTINUO | OPERACIONAL | — |
| ANVISACAPINSTAL | NUMBER(11,0) | ANVISACAPINSTAL | OPERACIONAL | — |
| ANVISACONCEN | NUMBER(8,0) | ANVISACONCEN | OPERACIONAL | — |
| ANVISAUNDOSAG | VARCHAR2(3) | ANVISAUNDOSAG | OPERACIONAL | — |
| ANVISANUMPRINCAT | NUMBER(4,0) | ANVISANUMPRINCAT | OPERACIONAL | — |
| ANVISADESCPRINCAT1 | VARCHAR2(100) | ANVISADESCPRINCAT1 | OPERACIONAL | — |
| ANVISADESCPRINCAT2 | VARCHAR2(100) | ANVISADESCPRINCAT2 | OPERACIONAL | — |
| ANVISADESCPRINCAT3 | VARCHAR2(100) | ANVISADESCPRINCAT3 | OPERACIONAL | — |
| ANVISADESCPRINCAT4 | VARCHAR2(100) | ANVISADESCPRINCAT4 | OPERACIONAL | — |
| ANVISACOEFTEC | VARCHAR2(20) | ANVISACOEFTEC | OPERACIONAL | — |
| ANVISAUNCOEFTEC | VARCHAR2(3) | ANVISAUNCOEFTEC | OPERACIONAL | — |
| PAISORIGEM | VARCHAR2(40) | País origem — País de origem do produto | OPERACIONAL | — |
| TIPOEMBALAGEMNESTLE | NUMBER(2,0) | TIPOEMBALAGEMNESTLE | OPERACIONAL | — |
| CODENDERECOAP | NUMBER(10,0) | CODENDERECOAP | OPERACIONAL | — |
| CODENDERECOCX | NUMBER(10,0) | CODENDERECOCX | OPERACIONAL | — |
| CUSTOREPZFM | NUMBER(18,6) | CUSTOREPZFM | OPERACIONAL | — |
| CUSTOREPZFMTAB | NUMBER(18,6) | CUSTOREPZFMTAB | OPERACIONAL | — |
| PRECOMAXCONSUMZFM | NUMBER(18,6) | PRECOMAXCONSUMZFM | OPERACIONAL | — |
| PRECOMAXCONSUMZFMTAB | NUMBER(18,6) | PRECOMAXCONSUMZFMTAB | OPERACIONAL | — |
| MEXIVA | NUMBER(10,6) | MEXIVA | OPERACIONAL | — |
| MEXIEPS | NUMBER(10,6) | MEXIEPS | OPERACIONAL | — |
| MEXFPGC | NUMBER(10,6) | MEXFPGC | OPERACIONAL | — |
| USACROSS | VARCHAR2(1) | USACROSS | OPERACIONAL | — |
| USAWMS | VARCHAR2(1) | Usa WMS — Define se o produto tem controle de estoque no WMS(módulo 17). | OPERACIONAL | — |
| CODGENEROFISCAL | NUMBER(6,0) | CODGENEROFISCAL | OPERACIONAL | — |
| QTMAXGONDULA | NUMBER(6,0) | QTMAXGONDULA | OPERACIONAL | — |
| QTMINGONDULA | NUMBER(6,0) | QTMINGONDULA | OPERACIONAL | — |
| UTILIZARVASILHAME | VARCHAR2(1) | Produto com vasilhame | OPERACIONAL | — |
| CODVASILHAME | NUMBER(6,0) | Código Vasilhame — Indica qual é o código do produto que é vasilhame do que está sendo editado ou pesquisado | OPERACIONAL | — |
| NUMSEQATU | NUMBER | NUMSEQATU | OPERACIONAL | — |
| TIPOEMBALAGE | VARCHAR2(2) | TIPOEMBALAGE | OPERACIONAL | — |
| TIPOCARGA | NUMBER(4,0) | TIPOCARGA | OPERACIONAL | — |
| ALIQAVULSADARE | NUMBER(5,2) | ALIQAVULSADARE | OPERACIONAL | — |
| PERCBASEREDENT | NUMBER(10,4) | PERCBASEREDENT | OPERACIONAL | — |
| VLIPIPORKG | NUMBER(18,6) | VLIPIPORKG | OPERACIONAL | — |
| TIPOPISCOFINSRETIDO | NUMBER(2,0) | TIPOPISCOFINSRETIDO | OPERACIONAL | — |
| ESPECIFICOATIVIDADEPR | VARCHAR2(1) | ESPECIFICOATIVIDADEPR | OPERACIONAL | — |
| CODROTINAULTALTER | NUMBER(6,0) | Codrotinaultalter | OPERACIONAL | — |
| COMISSAOPORLUCRATIVIDADE | VARCHAR2(1) | COMISSAOPORLUCRATIVIDADE | OPERACIONAL | — |
| VLIPIPESO | NUMBER(12,4) | VLIPIPESO | OPERACIONAL | — |
| TIPOCOMISSAO | VARCHAR2(1) | Define se o produto utiliza Comissão Padrão ou Comissão por Lucratividade. | OPERACIONAL | — |
| TIPOESTOQUE | VARCHAR2(2) | Tipo estoque — Indica se o produto é frios, padrão ou Rolos (Fios) | OPERACIONAL | — |
| PESOPECA | NUMBER(20,8) | Peso intermediário — Indica o peso médio de uma peça de produtos do tipo frios | OPERACIONAL | — |
| RESTRICAOTRANSP | VARCHAR2(1) | Define se o produto tem restrição "N" (Normal) ou "C" (Congelado). | OPERACIONAL | — |
| CODPRAZOENT | VARCHAR2(4) | Campo de ligação com o Prazo de Entrega (PCPRAZO), que será usado para cálculo da data de entrega do item do pedido de compra. | OPERACIONAL | — |
| QTMETROS | NUMBER(18,6) | Na rotina 203, pasta Armazenagem, receberá a metragem do produto. | OPERACIONAL | — |
| PESOPALETE | NUMBER(10,6) | Pesopalete | OPERACIONAL | — |
| CODENDERECOAL | NUMBER(10,0) | Codenderecoal | OPERACIONAL | — |
| VALIDARLOTE | VARCHAR2(1) | Indica se haverá validação de lote. | OPERACIONAL | — |
| CODGRADE | NUMBER(10,0) | Grade | OPERACIONAL | — |
| CODCOR | NUMBER(10,0) | Cor | OPERACIONAL | — |
| COLUNAGRADE | NUMBER(2,0) | Tamanho da grade | OPERACIONAL | — |
| ISENTOREGMS | VARCHAR2(2) | Indica se o produto é isento ou não do registro no Ministério da Saúde. | OPERACIONAL | — |
| REGMS | VARCHAR2(20) | Registro do produto no Ministério da Saúde. | OPERACIONAL | — |
| CODFISCALBONIFIC | NUMBER(10,0) | Código Fiscal utilizado nas Entradas Bonificadas. | OPERACIONAL | — |
| CODFISCALSR | NUMBER(10,0) | Código Fiscal utilizado nas Entradas de Simples Remessas. | OPERACIONAL | — |
| CUSTOREPANT | NUMBER(18,6) | Preco de Compra anterior a atualização. | OPERACIONAL | — |
| ESTOQUEPORLOTE | VARCHAR2(1) | Usa controle por lote — Indica se o controle de estoque do produto será realizado por lotes ou não (Parâmetro impacta diretamento no processo de expedição e faturamento do produto). | OPERACIONAL | — |
| PROXNUMLOTE | NUMBER(8,0) | Prox.nº lote | OPERACIONAL | — |
| CONTROLAVALIDADEDOLOTE | VARCHAR2(1) | Controla validade por lote — Informa se será permitido recebimento de mercadoria abaixo da data de validade informado pelo usuário | OPERACIONAL | — |
| PREFIXOLOTE | VARCHAR2(5) | Prefixo lote | OPERACIONAL | — |
| PRAZOMEDIOVENDA | NUMBER(5,0) | Prazo Médio de Venda. O Produto não poderá ser vendido quando o Prazo Médio é maior que o informado. | OPERACIONAL | — |
| PERCCREDICMPRESUMIDO | NUMBER(12,4) | Indica o percentual de crédito ICMS presumido para o produto. | OPERACIONAL | — |
| PONTOREPOSICAOAL | NUMBER(8,2) | Pontoreposicaoal | OPERACIONAL | — |
| CAPACIDADEPICKINGAL | NUMBER(8,2) | Indica capacidade de picking | OPERACIONAL | — |
| TIPONORMA | VARCHAR2(1) | Tiponorma | OPERACIONAL | — |
| RECMINARM | NUMBER(4,0) | Recminarm | OPERACIONAL | — |
| NORMAPALETE | VARCHAR2(1) | Normapalete | OPERACIONAL | — |
| REDBASEIVA | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo de Substituição Tributária na Entrada. | OPERACIONAL | — |
| REDBASEALIQEXT | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo da Aliquota Externa ref a substituição Tributária na Entrada. | OPERACIONAL | — |
| QTMINIMAATACADO | NUMBER(6,0) | QTMINIMAATACADO | OPERACIONAL | — |
| QTMINIMAATACADOF | NUMBER(6,0) | QTMINIMAATACADOF | OPERACIONAL | — |
| CONCILIAIMPORTACAO | VARCHAR2(1) | Indica se para o produto deverá ter ou não conciliação de importação. | OPERACIONAL | — |
| PERCBONOUTRAS | NUMBER(18,6) | % Bonific.Outras — Percentual de bonificação em mercadoria utilizado nos pedidos de compra | OPERACIONAL | — |
| PERCIMPORTACAO | NUMBER(12,4) | PERCIMPORTACAO | OPERACIONAL | — |
| PERCOFINSIMP | NUMBER(8,2) | PERCOFINSIMP | OPERACIONAL | — |
| PERPISIMP | NUMBER(8,2) | PERPISIMP | OPERACIONAL | — |
| VLMAODEOBRA | NUMBER(12,6) | Valor da Mão de Obra ao montar o Produto. | OPERACIONAL | — |
| PCOMPROF1 | NUMBER(6,2) | PCOMPROF1 | OPERACIONAL | — |
| CODRISCO | VARCHAR2(4) | Código Risco — Indica o código dos risco previamente cadatrado na rotina 235 | OPERACIONAL | — |
| CODACONDICIONAMENTO | VARCHAR2(4) | Código Acondicionamento — Indica o código do acondicionamento previamente cadatrado na rotina 235 | OPERACIONAL | — |
| CONFERENOCHECKOUT | VARCHAR2(1) | Conferir produtos no checkout — Incica se o produto será conferido nas rotina de checkout ou se passarão como conferidos | OPERACIONAL | — |
| VLCALORICO | VARCHAR2(100) | VLCALORICO | OPERACIONAL | — |
| PROTEINA | VARCHAR2(100) | PROTEINA | OPERACIONAL | — |
| LIPIDEO | VARCHAR2(100) | LIPIDEO | OPERACIONAL | — |
| UMIDADE | VARCHAR2(100) | UMIDADE | OPERACIONAL | — |
| COL95 | VARCHAR2(100) | COL95 | OPERACIONAL | — |
| SALMONELA | VARCHAR2(100) | SALMONELA | OPERACIONAL | — |
| BOLORESLEVEDURAS | VARCHAR2(100) | BOLORESLEVEDURAS | OPERACIONAL | — |
| ESTFAUREAUS | VARCHAR2(100) | ESTFAUREAUS | OPERACIONAL | — |
| MOFADO | VARCHAR2(100) | MOFADO | OPERACIONAL | — |
| TOTDEFEITO | VARCHAR2(100) | TOTDEFEITO | OPERACIONAL | — |
| CODAGRUPMAPASEP | VARCHAR2(2) | Código de Agrupamento de Mapa de Separação, utilizado na rotina 203. | OPERACIONAL | — |
| PERCPERDAKG | NUMBER(12,4) | Percentual de perda para rendimento de um Kg | OPERACIONAL | — |
| APROVEITACREDICMS | VARCHAR2(1) | Indica se o produto será aproveitado crédito ICMS na entrada. | OPERACIONAL | — |
| APROVEITACREDPISCOFINS | VARCHAR2(1) | APROVEITACREDPISCOFINS | OPERACIONAL | — |
| CUSTOFORNEC | NUMBER(12,6) | Custo de precificação por fornecedor, calculado a partir do preço de tabela do fornecedor informado pelo usuário. | OPERACIONAL | — |
| PERCDESCICMS | NUMBER(12,6) | Percentual de desconto a ser aplicado sobre o cálculo do ICMS. | OPERACIONAL | — |
| PERCACRES | NUMBER(12,6) | Percentual de acréscimo a ser aplicado sobre o custo de precificação por fornecedor. | OPERACIONAL | — |
| PTABELAFORNEC | NUMBER(12,6) | Preço de tabela do fornecedor, este preço é disponibilizado através de tabela de preços do fornecedor.. | OPERACIONAL | — |
| CHECARMULTIPLOVENDABNF | VARCHAR2(1) | Checar múltiplo em vendas bonificadas. Verifica obrigatoriedade de venda em quantidades múltiplas no caso de pedido de venda bonificado/troca (tps. 5, 6, 11 e 12). | OPERACIONAL | — |
| VLICMSANTECIPADO | NUMBER(18,6) | . \|Campo do tipo numérico, de tamanho 18, com 6 casas decimais, com valor default 0 , obrigatório. | OPERACIONAL | — |
| CLASSECOMISSAO | VARCHAR2(2) | Indica a classe para comissionamento do produto. | OPERACIONAL | — |
| FRACAOCIPA | NUMBER(8,0) | Fracaocipa | OPERACIONAL | — |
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
| CONTLOGANALISE | NUMBER(8,0) | Contloganalise | OPERACIONAL | — |
| PESQPATOGENOS | VARCHAR2(100) | Pesquisa de Patógenos. | OPERACIONAL | — |
| USAPULMAOREGULADOR | VARCHAR2(1) | Usapulmaoregulador | OPERACIONAL | — |
| QTPULMAOREGULADOR | NUMBER(4,0) | Qtpulmaoregulador | OPERACIONAL | — |
| CODENDERECOPA | NUMBER(10,0) | Codenderecopa | OPERACIONAL | — |
| CAPACIDADEPA | NUMBER(8,2) | Capacidadepa | OPERACIONAL | — |
| PONTOREPOSICAOPA | NUMBER(8,2) | Pontoreposicaopa | OPERACIONAL | — |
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
| CODFILIALRETIRA | VARCHAR2(2) | Indica o código da filial retira padrão. | OPERACIONAL | [PCFILIAL](PCFILIAL.md) (lógica) |
| CODMARCA | NUMBER(8,0) | Indica o peso da embalagem. | OPERACIONAL | [PCMARCA](PCMARCA.md) (lógica) |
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
| CODEXCECAOPISCOFINS | NUMBER(6,0) | Código da exceção PIS/COFINS | CHAVE ESTRANGEIRA (FK) | [PCEXPISCOFINS](../fiscal/PCEXPISCOFINS.md) |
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
| CODINTERNO | VARCHAR2(20) | Código interno — Caso esteja preenchido, será considerado como "Código do produto" na geração da NF-e e nos demais arquivos fiscais. Geralmente é informado o cód.do produto do sistema anterior. Ele deverá ser único e não poderá ser repetido. | OPERACIONAL | — |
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
| IDINTEGRACAOMYFROTA | RAW(16) | Identifica a integração com My Frota. | OPERACIONAL | — |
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
| CODSALMED | NUMBER(6,0) | Código Sal Medicamento — Código do Sal do Medicamento | OPERACIONAL | — |
| FORMAESTERILIZACAO | VARCHAR2(500) | Forma de Esterilização | OPERACIONAL | — |
| APLICAPERCREDALIQIPI | VARCHAR2(1) | Define se haverá redução da Alíquota de IPI | OPERACIONAL | — |
| GTINCODAUXILIARTRIB | NUMBER(2,0) | GTIN Unid. Venda Tributável | OPERACIONAL | — |
| CODAUXILIARTRIB | NUMBER(20,0) | Unidade Venda Tributável [EAN8, UPC12, EAN13, e DUN14] | OPERACIONAL | — |
| VERIFCRAMOATIVCALCST | VARCHAR2(1) | Verificar ramo de atividade para cálculo do ST | OPERACIONAL | — |
| COMODATO | VARCHAR2(1) | Controle de Comodato / Sped Fiscal — Esse campo será usado no SPED Fiscal para informar que o produto está no estoque mas é de outra empresa. Os produtos definidos como "Sim" serão gerados com código 2 no campo 7 do registro H010 | OPERACIONAL | — |
| LINKFABRICANTE | VARCHAR2(100) | Link do site do fabricante para visualizar informações do produto | OPERACIONAL | — |
| PRODUSAENGRADADO | VARCHAR2(1) | Produto Utiliza Engradado — Define se o produto utiliza engradado na venda. | OPERACIONAL | — |
| CODPRODENGRADADO | NUMBER(6,0) | Código Engradado — Indica qual é o engradado utilizado para o produto na venda. | OPERACIONAL | — |
| FATCONVPRODENGRAD | NUMBER(18,6) | Fator de Conversão Engradado — Indica o valor de conversão entre o produto vendido e o engradado. | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Código do CEST | OPERACIONAL | — |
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
| PERMITIRBROKERTV5 | VARCHAR2(1) | Utilizável em broker tv5 — Defini se o produto pode ser utilizado em pedidos broker do condvenda = 5 | OPERACIONAL | — |
| VLFRETE | NUMBER(18,6) | Valor Frete | OPERACIONAL | — |
| ANTIDUMPING | VARCHAR2(1) | Este campo é usado pela rotina 3010 para tratar o rateio do antidumping | OPERACIONAL | — |
| PERCFUNCEP | NUMBER(18,6) | Percentual de FUNCEP | OPERACIONAL | — |
| PERCFECP | NUMBER(18,6) | Percentual de FECP | OPERACIONAL | — |
| VERIFCDESCCAIXAFECHADA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCDESCCAIXAFECHADA | NUMBER(16,8) | Sem descrição | OPERACIONAL | — |
| ENDERECAMENTOCUBAGEM | VARCHAR2(1) | Endereçamento por cubagem | OPERACIONAL | — |
| DTULTALTCAD | DATE | Dt. Ult. Alteração Cadastral — Este campo será preenchido sempre que houver uma alteração no cadastro do produto pela rotina 203 | OPERACIONAL | — |
| CODFUNCULTALTCAD | NUMBER(8,0) | Cod.Func. Ult. Alteração Cadastral — Este campo será preenchido sempre que houver uma alteração no cadastro do produto pela rotina 203 | OPERACIONAL | — |
| PESOBRUTOFRETE | NUMBER(18,6) | Peso bruto do frete FOB. | OPERACIONAL | — |
| PERCCSLL | NUMBER(18,6) | Percentual do CSLL | OPERACIONAL | — |
| VLIPIPAUTATV10 | NUMBER(18,6) | Valor do IPI pauta para transferencias | OPERACIONAL | — |
| VLIPIPAUTATV10TAB | NUMBER(18,6) | Valor do IPI pauta para transferencias | OPERACIONAL | — |
| CODFISCALREMENTFUT | NUMBER(10,0) | Cod.Fiscal Remessa Entrega Futura | OPERACIONAL | — |
| CODFISCALENTENTFUT | NUMBER(10,0) | Cod.Fiscal Entrada Entrega futura | OPERACIONAL | — |
| SITTRIBUTENTFUT | VARCHAR2(3) | Sit.Tribut. Entrega Futura | OPERACIONAL | — |
| LICITUSARCAP | VARCHAR2(1) | Usar CAP — Usar CAP (Coeficiente de Adequação de Preços) | OPERACIONAL | — |
| LICITPERCDESONERACAP | NUMBER(18,6) | % Desoneração CAP — Percentual de Desoneração do CAP | OPERACIONAL | — |
| USAECOMMERCEUNILEVER | VARCHAR2(1) | Usa no E-commerce da Unilever — Com essa opção marcada o registro será enviado para o E-Commerce da Unilever | OPERACIONAL | — |
| LICITUSARDESONERAICM | VARCHAR2(1) | Usar Desoneração ICMS — Usar Desoneração de ICMS | OPERACIONAL | — |
| LICITPERCDESONERAICM | NUMBER(18,6) | % Desoneração ICMS — Percentual de Desoneração de ICMS | OPERACIONAL | — |
| PERCIVA2 | NUMBER(12,4) | Alíquota de ST Outorgado | OPERACIONAL | — |
| LICITCONVENIOISENCAOICMS | VARCHAR2(40) | Convênio Isen. ICMS — Convênio de Isenção de ICMS | OPERACIONAL | — |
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
| PGLP | NUMBER(7,4) | Percentual do GLP derivado de petroleo no produto GLP — Informar o percentual do GLP derivado de petroleo no produto. | OPERACIONAL | — |
| PGNN | NUMBER(7,4) | Percentual de gás natural nacional GLGNn para o produto GLP — Informar o percentual do GLP derivado de petroleo no produto. | OPERACIONAL | — |
| PGNI | NUMBER(7,4) | Percentual de gás natural importado GLGNi para o produto GLP — Informar o percentual do GLP derivado de petroleo no produto. | OPERACIONAL | — |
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
| NUMERO | NUMBER(9,2) | Número — Endereçamento do produto, Indica o Número do produto. Números são considerados Intervalos, geralmente o espaço de um palete é um número. | OPERACIONAL | — |
| NUMEROCX | NUMBER(9,2) | Indica o numero do endereço do produto. | OPERACIONAL | — |
| ALIQUOTATCIF | NUMBER(18,6) | Alíquota TCIF — Alíquota que será calcula o valor do TCIF. Caso não informado será considerado 1.5%. | OPERACIONAL | — |
| CLASSEVENDAQT | VARCHAR2(1) | Classe de Venda em Qtde. | OPERACIONAL | — |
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
| TIPOALCZFMCBS | VARCHAR2(2) | Tipo de Operação ALCZFM CBS | OPERACIONAL | — |
| NPROCSUFRAMA | VARCHAR2(20) | Número do Processo Suframa | OPERACIONAL | — |
| NPROCESSOSUFRAMA | VARCHAR2(12) | Número do Processo Suframa | OPERACIONAL | — |
| FATOR_CONV_IS | NUMBER(6,0) | Fator de Conversão Tributável do IS | OPERACIONAL | — |
| TEOR_ALCOOLICO | NUMBER(18,6) | Teor Alcoólico do IS | OPERACIONAL | — |
| CAPACIDADE_VOLUMETRICA | NUMBER(18,6) | Capacidade Volumétrica Bebidas | OPERACIONAL | — |
| UNID_TRIB_IS | VARCHAR2(6) | Unidade Tributavel do IS | OPERACIONAL | — |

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
