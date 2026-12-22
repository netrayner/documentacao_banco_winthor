# 📊 Tabela: PCEST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCPRODUT](../core/PCPRODUT.md) (lógica) |
| QTEST | NUMBER(22,8) | Estoque Contábil do produto | OPERACIONAL | — |
| ESTMIN | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| DTULTENT | DATE | Data da última entrada | OPERACIONAL | — |
| DTULTSAIDA | DATE | Data da última saída | OPERACIONAL | — |
| QTVENDMES | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTVENDMES1 | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTVENDMES2 | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTVENDMES3 | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTPERDADIA | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTPERDAMES | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| VLVENDMES | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| QTVENDDIA | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| VLVENDDIA | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| QTPEDIDA | NUMBER(16,3) | Qtde pedida de compra | OPERACIONAL | — |
| VLCUSTODIAREAL | NUMBER(12,2) | Custo Real do dia | OPERACIONAL | — |
| VLCUSTOMESREAL | NUMBER(12,2) | Custo Real do Mês | OPERACIONAL | — |
| VLCUSTODIAFIN | NUMBER(12,2) | Custo Financeiro dia | OPERACIONAL | — |
| VLCUSTOMESFIN | NUMBER(12,2) | Custo Financeiro do Mês | OPERACIONAL | — |
| QTESTANT | NUMBER(16,3) | Quantidade estoque anterior | OPERACIONAL | — |
| PCUSTOANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTRESERV | NUMBER(22,8) | Qtde reservada | OPERACIONAL | — |
| QTULTENT | NUMBER(16,3) | Indica a quantidade da ultima entrada. | OPERACIONAL | — |
| CUSTOULTENT | NUMBER(18,6) | Custo da Última Entrada | OPERACIONAL | — |
| QTESTGER | NUMBER(22,8) | Qtde de estoque gerencial | OPERACIONAL | — |
| QTENTDIA | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTENTMES | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| VLVENDDIAREAL | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLVENDMESREAL | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| CUSTOCONT | NUMBER(18,6) | Custo Contábíl | OPERACIONAL | — |
| QTBLOQUEADA | NUMBER(20,6) | Quantidade bloqueada | OPERACIONAL | — |
| FIMESTOQUE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| QTINDENIZ | NUMBER(20,6) | QUANTIDADE INDENIZADA | OPERACIONAL | — |
| QTULTINVENT | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTVENDAPERDIDA | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Custo Real | OPERACIONAL | — |
| CUSTOFIN | NUMBER(18,6) | Custo Financeiro | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Custo de reposição | OPERACIONAL | — |
| VALORULTENT | NUMBER(18,6) | Valor da Última Entrada | OPERACIONAL | — |
| QTBLOQTRANSF | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTPENDENTE | NUMBER(16,3) | QUANTIDADE PENDENTE | OPERACIONAL | — |
| QTVENDSEMANA | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTVENDSEMANA1 | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTVENDSEMANA2 | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTVENDSEMANA3 | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTGIRODIA | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| PERCEVOLUCAOVENDA | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLVENDMESANT | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLCUSTOMESFINANT | NUMBER(14,2) | Custo Financeiro do Mês anterior | OPERACIONAL | — |
| VLCUSTOMESREALANT | NUMBER(14,2) | Custo Real do Mês anterior | OPERACIONAL | — |
| NUMNOTAULTENT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| PCOMPRAULTENT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLSTULTENT | NUMBER(18,6) | Valor do ST da última entrada | OPERACIONAL | — |
| MODULO | NUMBER(2,0) | Módulo | OPERACIONAL | — |
| RUA | NUMBER(4,0) | Rua do produto no estoque. | OPERACIONAL | — |
| APTO | NUMBER(4,0) | Descricao coluna APTO | OPERACIONAL | — |
| DTULTINVENT | DATE | Sem descrição | OPERACIONAL | — |
| CUSTODOLAR | NUMBER(18,6) | Custo Dolar | OPERACIONAL | — |
| CUSTOULTENTMED | NUMBER(18,6) | backup campo PCHISTEST | OPERACIONAL | — |
| VALORULTENTMED | NUMBER(18,6) | backup campo PCHISTEST | OPERACIONAL | — |
| QTRESERVMED | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTREQUISICAO | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| CUSTOREALSEMST | NUMBER(18,6) | Custo real sem st | OPERACIONAL | — |
| DTULTPEDCOMPRA | DATE | Sem descrição | OPERACIONAL | — |
| CUSTOULTPEDCOMPRA | NUMBER(18,6) | backup campo PCHISTEST | OPERACIONAL | — |
| CUSTOULTENTFIN | NUMBER(18,6) | Custo Financeiro última entrada | OPERACIONAL | — |
| DTULTDESDOBRA | DATE | Sem descrição | OPERACIONAL | — |
| CORREDOR | NUMBER(4,0) | CORREDOR | OPERACIONAL | — |
| QTLOJA | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| BASEBCR | NUMBER(18,6) | Valor base BCR | OPERACIONAL | — |
| STBCR | NUMBER(18,6) | ST de BCR | OPERACIONAL | — |
| CUSTOPROXIMACOMPRA | NUMBER(18,6) | Custo próxima compra | OPERACIONAL | — |
| NUMTRANSENTULTENT | NUMBER(10,0) | Número da transação da última entrada | OPERACIONAL | — |
| CUSTOULTENTANT | NUMBER(18,6) | Custo última entrada anterior | OPERACIONAL | — |
| MOTIVOBLOQESTOQUE | VARCHAR2(80) | Indica o motivo do bloqueio do estoque por lote. | OPERACIONAL | — |
| CODDEVOL | NUMBER(4,0) | Código do motivo de devolução que é cadastrada na rotina 518 onde o tipo é BO. | OPERACIONAL | — |
| QTDEVOLMES | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTDEVOLMES1 | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTDEVOLMES2 | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTDEVOLMES3 | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| ESTMAX | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| VLULTENTCONTSEMST | NUMBER(18,6) | Valor última entrada contábil. | OPERACIONAL | — |
| CUSTOULTENTLIQ | NUMBER(18,6) | Custo da última entrada sempre deduzindo o crédito de icms e pis/cofins, independente dos parâmetros da filial. | OPERACIONAL | — |
| CUSTOREALLIQ | NUMBER(18,6) | Custo real sempre deduzindo o crédito de icms e pis/cofins, independente dos parâmetros da filial. | OPERACIONAL | — |
| MODULOCX | NUMBER(2,0) | Indica o modulo do endereço do produto. | OPERACIONAL | — |
| RUACX | NUMBER(4,0) | Indica rua do endereço do produto. | OPERACIONAL | — |
| APTOCX | NUMBER(4,0) | Indica o apto do endereço do produto. | OPERACIONAL | — |
| DTULTFAT | DATE | Indica a data do último faturamento. | OPERACIONAL | — |
| VLULTPCOMPRA | NUMBER(18,6) | Indica o valor do último preço de compra. | OPERACIONAL | — |
| ESTIDEAL | NUMBER(16,3) | Indica o estoque ideal por filial. | OPERACIONAL | — |
| DTULTALTERSRVPRC | DATE | Indica a data da ultima alteração nesta tabela. | OPERACIONAL | — |
| DTPRIMCOMPRA | DATE | Indica a data da primeira compra. | OPERACIONAL | — |
| CUSTONFSEMST | NUMBER(18,6) | Custo da NF sem ST | OPERACIONAL | — |
| BASEICMSULTENT | NUMBER(18,6) | Base de ICMS para última entrada | OPERACIONAL | — |
| CUSTOULTENTCONT | NUMBER(18,6) | Custo da última entrada utilizado para cálculo do custo contábil | OPERACIONAL | — |
| QTTRANSITO | NUMBER(22,8) | Quantidade em Trânsito | OPERACIONAL | — |
| VLSTULTENTTAB | NUMBER(18,6) | Valor do ST futuro. | OPERACIONAL | — |
| VLSTGUIAULTENTTAB | NUMBER(18,6) | Valor do ST GUIA futuro. | OPERACIONAL | — |
| CUSTONFSEMSTTAB | NUMBER(18,6) | Custo da NF sem ST futuro. | OPERACIONAL | — |
| CUSTONFSEMSTGUIAULTENTTAB | NUMBER(18,6) | Base de cálculo ST GUIA futuro. | OPERACIONAL | — |
| IVAULTENTTAB | NUMBER(8,4) | Valor do IVA futuro. | OPERACIONAL | — |
| ALIQICMS1ULTENTTAB | NUMBER(12,4) | Alíquota ICMS interna futuro. | OPERACIONAL | — |
| ALIQICMS2ULTENTTAB | NUMBER(12,4) | Alíquota ICMS externa futuro. | OPERACIONAL | — |
| REDBASEIVAULTENTTAB | NUMBER(18,6) | Redução da base cálculo ST futuro. | OPERACIONAL | — |
| PERCICMSFRETEFOBSTULTENTTAB | NUMBER(12,4) | Percentual ICMS frete FOB ST futuro. | OPERACIONAL | — |
| VLFRETECONHECULTENTTAB | NUMBER(18,6) | Valor frete FOB futuro. | OPERACIONAL | — |
| PERCALIQEXTGUIAULTENTTAB | NUMBER(12,4) | Percentual alíquota externa GUIA futuro. | OPERACIONAL | — |
| VLSTGUIAULTENT | NUMBER(18,6) | Valor do ST GUIA da última entrada. | OPERACIONAL | — |
| CUSTONFSEMSTGUIAULTENT | NUMBER(18,6) | Base de cálculo ST GUIA. | OPERACIONAL | — |
| IVAULTENT | NUMBER(8,4) | IVA. | OPERACIONAL | — |
| ALIQICMS1ULTENT | NUMBER(12,4) | Alíquota ICMS interna. | OPERACIONAL | — |
| ALIQICMS2ULTENT | NUMBER(12,4) | Alíquota ICMS externa. | OPERACIONAL | — |
| REDBASEIVAULTENT | NUMBER(18,6) | Redução base de cálculo do ST. | OPERACIONAL | — |
| PERCICMSFRETEFOBSTULTENT | NUMBER(12,4) | % ICMS frete FOB ST. | OPERACIONAL | — |
| VLFRETECONHECULTENT | NUMBER(18,6) | Valor frete FOB. | OPERACIONAL | — |
| PERCALIQEXTGUIAULTENT | NUMBER(12,4) | % aliq. externa guia. | OPERACIONAL | — |
| BASEICMSULTENTTAB | NUMBER(18,6) | Base do ICMS Futuro. | OPERACIONAL | — |
| DTALTERACAO1107 | DATE | Dt. Alteração pela rotina 1107 | OPERACIONAL | — |
| DTEMISSAOULTENT | DATE | Data da última NF de Entrada | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | ROTINA QUE GRAVOU A INFORMACAO | OPERACIONAL | — |
| PERCMVAORIGULTENT | NUMBER(12,4) | Percentual de MVA Original para cálculo do MVA ajustado - Última entrada | OPERACIONAL | — |
| PERCMVAORIGTAB | NUMBER(12,4) | Percentual de MVA Original para cálculo do MVA ajustado - Futuro | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(255) | Código MD-5. | OPERACIONAL | — |
| QTESTORNOPRODUZDIA | NUMBER(22,8) | QUANTIDADE ESTORNADA NO DIA. | OPERACIONAL | — |
| QTESTORNOPRODUZMES | NUMBER(22,8) | QUANTIDADE ESTORNADA NO MES. | OPERACIONAL | — |
| QTPRODUZIDADIA | NUMBER(22,8) | QUANTIDADE PRODUZIDA NO DIA. | OPERACIONAL | — |
| QTPRODUZIDAMES | NUMBER(22,8) | QUANTIDADE PRODUZIDA NO MES. | OPERACIONAL | — |
| CUSTOFORNEC | NUMBER(12,6) | Custo fornecedor | OPERACIONAL | — |
| QTGIROCURVATURA | NUMBER(16,3) | Qtde de giro curvatura | OPERACIONAL | — |
| QTGIROCURVATURAANT | NUMBER(16,3) | Qtde de giro curvatura anterior | OPERACIONAL | — |
| QTFRENTELOJA | NUMBER(22,6) | Quantidade no estoque da loja | OPERACIONAL | — |
| NUMFCI | VARCHAR2(36) | Ficha de Conteúdo de Importação. | OPERACIONAL | — |
| VLPARCELAIMPFCI | NUMBER(18,6) | Valor da Parcela Importada. | OPERACIONAL | — |
| PERCCONTEUDOIMPFCI | NUMBER(5,2) | Conteúdo de Importação. | OPERACIONAL | — |
| VLIMPORTACAOFCI | NUMBER(18,6) | Valor de Importação. | OPERACIONAL | — |
| CUSTOFORNECSEMST | NUMBER(18,6) | Valor do Custo Fornecedor sem ST. | OPERACIONAL | — |
| CUSTOPROXIMACOMPRASEMST | NUMBER(18,6) | Valor do Custo da próxima compra sem ST. | OPERACIONAL | — |
| CUSTOFINSEMST | NUMBER(18,6) | Valor do Custo médio Financeiro sem ST NF e GUIA. | OPERACIONAL | — |
| CUSTOULTENTFINSEMST | NUMBER(18,6) | Custo Ult.Entrada Financeira sem ST. | OPERACIONAL | — |
| CUSTOULTENTSEMST | NUMBER(18,6) | Custo Ult.Entrada sem ST. | OPERACIONAL | — |
| CUSTOULTPEDCOMPRASEMST | NUMBER(18,6) | Custo Ult.Pedido de Compra sem ST. | OPERACIONAL | — |
| BASEIPIULTENT | NUMBER(18,6) | Base de IPI da ultima entrada | OPERACIONAL | — |
| VLIPIULTENT | NUMBER(18,6) | Valor de IPI da ultima entrada | OPERACIONAL | — |
| PERCIPIULTENT | NUMBER(18,6) | Percentual de IPI da ultima entrada | OPERACIONAL | — |
| QTTRANSITOTV13 | NUMBER(22,8) | Quantidade de estoque em trânsito | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Código do CEST | OPERACIONAL | — |
| IDENTIFICADOR | NUMBER(16,0) | Identificar o número da transação que realizou a ultima alteração | OPERACIONAL | — |
| TEMESTOQUEECOMMERCE | VARCHAR2(1) | Identifica se tem ou não estoque no e-commerce (InfraCommerce/Unilever) | OPERACIONAL | — |
| QTINDUSTRIA | NUMBER(20,6) | Estoque físico da industria no estoque geral | OPERACIONAL | — |
| VLFCPICMSULTENTTAB | NUMBER(18,6) | Valor do Fundo de Combate a Pobreza ICMS | OPERACIONAL | — |
| VLFCPSTULTENTTAB | NUMBER(18,6) | Valor do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLBASEFCPSTULTENTTAB | NUMBER(18,6) | Valor de base de calculo do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLBCFCPSTRET | NUMBER(18,6) | Valor da base de calculo do FCP retido anteriormente por ST | OPERACIONAL | — |
| PERFCPSTRET | NUMBER(12,4) | Percentual do FCP retido anteriormente por Substituição Tributaria | OPERACIONAL | — |
| VLFCPSTRET | NUMBER(18,6) | Valor do FCP retido por Substituição Tributária | OPERACIONAL | — |
| PERCREDBASEEFET | NUMBER(8,4) | Percentual de redução de base de calculo efetiva | OPERACIONAL | — |
| VLBASEEFET | NUMBER(18,6) | Valor da base de calculo efetiva | OPERACIONAL | — |
| PERCICMSEFET | NUMBER(8,4) | Percentual do ICMS efetivo | OPERACIONAL | — |
| VLICMSEFET | NUMBER(18,6) | Valor do ICMS efetivo | OPERACIONAL | — |
| NUMTRANSULTENTET | NUMBER(10,0) | Transação de entrada de transferência | OPERACIONAL | — |
| NUMTRANSULTENTED | NUMBER(10,0) | Transação de entrada de devolução | OPERACIONAL | — |
| ALIQICMS1 | NUMBER(12,4) | Alíquota interna de ICMS para cálculo de ST. | OPERACIONAL | — |
| NUMTRANSULTENTST | NUMBER(16,0) | Transação da última entrada com ST Retido | OPERACIONAL | — |
| ESTBONIFIC | VARCHAR2(1) | ESTOQUE BONIFICADO | OPERACIONAL | — |
| VLICMSBCR | NUMBER(18,6) | Valor de ICMS Substituto. | OPERACIONAL | — |
| BASEICMSBCR | NUMBER(18,6) | Base de ICMS Substituto. | OPERACIONAL | — |
| TIPOCURVA | VARCHAR2(1) | Tipo de Curva para giro customizado | OPERACIONAL | — |
| CURVA | VARCHAR2(250) | Chave da Curva para giro customizado | OPERACIONAL | — |
| SUBCURVA | VARCHAR2(250) | Chave da Sub-Curva para giro customizado | OPERACIONAL | — |
| FREQUENCIA | VARCHAR2(250) | Chave da Frequencia para giro customizado | OPERACIONAL | — |
| NUMTRANSENTULTENTBNF | NUMBER(12,0) | Última transação de entrada bonificada | OPERACIONAL | — |
| VLVENDMESMED | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLVENDMESMED3 | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLVENDMESMED2 | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLVENDMESMED1 | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| QTCROSSDOCK | NUMBER(22,8) | Saldo Estoque em Crossdocking | OPERACIONAL | — |
| QTESTOQUEEMTERCEIRO | NUMBER(22,8) | Quantidade de estoque em terceiros. | OPERACIONAL | — |
| QTESTOQUEDETERCEIRO | NUMBER(22,8) | Quantidade de estoque de terceiros. | OPERACIONAL | — |
| QTTRANSITOTV10 | NUMBER(22,8) | Quantidade em transito com o tipo de venda igual a 10 - Transferência. | OPERACIONAL | — |
| DTHORAULTSAIDA | DATE | Data e hora da última movimentação de saida do estoque | OPERACIONAL | — |
| DTHORAULTALTDISP | DATE | Data e hora da ultima alteração do disponível \t | OPERACIONAL | — |
| QBCMONORET | NUMBER(21,10) | Informar a base de cálculo do ICMS retida anteriormente em quantidade (tributada) conforme unidade de medida estabelecida na legislação. | OPERACIONAL | — |
| ADREMICMSRET | NUMBER(7,4) | Alíquota ad rem do imposto retido anteriormente estabelecida em legislação para o produto. | OPERACIONAL | — |
| VICMSMONORET | NUMBER(23,10) | Valor do ICMS retido anteriormente obtido pela multiplicação da alíquota ad rem pela quantidade do produto conforme unidade de medida estabelecida em legislação. | OPERACIONAL | — |
| CUSTOULTENTFISCAL | NUMBER(18,6) | Custo Ultima Entrada Fiscal | OPERACIONAL | — |
| CUSTOFISCAL | NUMBER(18,6) | Custo Medio Fiscal | OPERACIONAL | — |
| VLIPISUSPENSOULTENT | NUMBER(18,6) | Valor de IPI Suspenso da Ultima Entrada | OPERACIONAL | — |
| VLIISUSPENSOULTENT | NUMBER(18,6) | Valor de II Suspenso da Ultima Entrada | OPERACIONAL | — |
| PLIQULTENT | NUMBER(18,6) | Preço de compra da última entrada. | OPERACIONAL | — |
| PERICMSANTECIPADOULTENT | NUMBER(12,4) | PERCENTUAL DE ICMS ANTECIPADO DA ULTIMA ENTRADA | OPERACIONAL | — |
| PERICMULTENT | NUMBER(12,4) | PERCENTUAL DE ICMS DA ULTIMA ENTRADA | OPERACIONAL | — |
| QTTRANSITOBENEFIC | NUMBER(22,8) | Quantidade de estoque em trânsito específica para beneficiamento | OPERACIONAL | — |
| NUMERO | NUMBER(9,2) | Número | OPERACIONAL | — |
| NUMEROCX | NUMBER(9,2) | Indica o numero do endereço do produto. | OPERACIONAL | — |
| CSTULTENT | VARCHAR2(3) | CST relativo à ultima entrada | OPERACIONAL | — |
| ORIGEMERCTRIBULTENT | VARCHAR2(3) | Origem do produto para situação tributária relativo a ultima entrada | OPERACIONAL | — |
| TIPOCALCSTULTENT | VARCHAR2(1) | Tipo calculo CST relativo a ultima entrada | OPERACIONAL | — |
| PERCIVAULTENT | NUMBER(18,6) | Percentual de alíquota do IVA relativo a ultima entrada | OPERACIONAL | — |
| PERCALIQINTULTENT | NUMBER(18,6) | Percentual de alíquota interna relativa a última entrada | OPERACIONAL | — |
| PERCALIQEXTULTENT | NUMBER(18,6) | Percentual de alíquota externa relativa à ultima entrada | OPERACIONAL | — |
| REDBASEALIQEXTULTENT | NUMBER(18,6) | Redução de base de alíquota externa relativa última entrada | OPERACIONAL | — |
| VALORSTULTENT | NUMBER(18,6) | Valor ST relativo à ultima entrada | OPERACIONAL | — |
| VALORSTGUIAULTENT | NUMBER(18,6) | Valor ST Guia relativo a ultima entrada | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Chave composta:** sempre filtre ou faça `JOIN` por `CODPROD` **e** `CODFILIAL` (`JOIN PCPRODUT P ON E.CODPROD = P.CODPROD`).
- **Estoque disponível vs. físico:** `QTESTGER` representa o estoque gerencial e `QTEST` o físico; para produtos com saldo positivo use `NVL(E.QTESTGER, 0) > 0 OR NVL(E.QTEST, 0) > 0`.
- **Custo e cobertura:** custo financeiro/contábil via `NVL(E.CUSTOFIN, NVL(E.CUSTOCONT, 0))`; dias de cobertura via `QTESTGER / QTVENDDIA` (quando `QTVENDDIA > 0`).

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
