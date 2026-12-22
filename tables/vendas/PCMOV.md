# 📊 Tabela: PCMOV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTMOV | DATE | Data da movimentação | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | [PCPRODUT](../core/PCPRODUT.md) (lógica) |
| NUMNOTA | NUMBER(10,0) | Número da nota | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Código da Operação | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade faturada da mercadoria. | OPERACIONAL | — |
| PUNIT | NUMBER(18,6) | Preço unitario da mercadoria. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| STATUS | VARCHAR2(2) | Classificação ABC do produto. | OPERACIONAL | — |
| CODCLI | NUMBER(8,0) | Código do cliente | OPERACIONAL | [PCCLIENT](../core/PCCLIENT.md) (lógica) |
| CODUSUR | NUMBER(8,0) | Código do RCA | OPERACIONAL | [PCUSUARI](../core/PCUSUARI.md) (lógica) |
| CUSTOFIN | NUMBER(18,6) | Custo Financeiro | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do carregamento | OPERACIONAL | [PCCARREG](PCCARREG.md) (lógica) |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | [PCPEDC](PCPEDC.md) (lógica) |
| PTABELA | NUMBER(18,6) | Preço tabela | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Número da região | OPERACIONAL | [PCREGIAO](../core/PCREGIAO.md) (lógica) |
| CUSTOCONT | NUMBER(18,6) | Custo Contábíl | OPERACIONAL | — |
| ST | NUMBER(18,6) | Valor do ST | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situação tributária | OPERACIONAL | — |
| BASEICMS | NUMBER(18,6) | Base do icms | OPERACIONAL | — |
| BASEICST | NUMBER(18,6) | Valor Base de Substituição de Tributação. | OPERACIONAL | — |
| ALIQICST | NUMBER(4,2) | Alíquota de ICST. | OPERACIONAL | — |
| QTCONT | NUMBER(20,6) | Qt.Entrada. | OPERACIONAL | — |
| PUNITCONT | NUMBER(18,6) | Indica o valor unitário. | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Custo Real | OPERACIONAL | — |
| NUMNOTADEV | NUMBER(10,0) | Número da nota de devolução | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda | OPERACIONAL | [PCNFSAID](PCNFSAID.md) (lógica) |
| CODEPTO | NUMBER(6,0) | Código do departamento | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Código da Seção | OPERACIONAL | [PCSECAO](../core/PCSECAO.md) (lógica) |
| VLFRETE | NUMBER(18,6) | Valor do frete | OPERACIONAL | — |
| VLOUTROS | NUMBER(18,6) | Valor de outras despesas | OPERACIONAL | — |
| CUSTOCONTANT | NUMBER(18,6) | Custo contábil anterior | OPERACIONAL | — |
| CUSTOREALANT | NUMBER(18,6) | Custo real anterior. | OPERACIONAL | — |
| CUSTOFINANT | NUMBER(18,6) | Custo financeiro anterior. | OPERACIONAL | — |
| NUMBONUS | NUMBER(10,0) | Descricao coluna NUMBONUS | OPERACIONAL | [PCBONUSC](../compras/PCBONUSC.md) (lógica) |
| NUMTRANSENT | NUMBER(10,0) | Transação de entrada | OPERACIONAL | [PCNFENT](../compras/PCNFENT.md) (lógica) |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | OPERACIONAL | [PCFORNEC](../core/PCFORNEC.md) (lógica) |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagamento | OPERACIONAL | [PCPLPAG](../core/PCPLPAG.md) (lógica) |
| PERCIPI | NUMBER(12,4) | Percentual de IPI | OPERACIONAL | — |
| PERCICM | NUMBER(12,4) | Alíquota de ICMS | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | Percentual do st nf | OPERACIONAL | — |
| PERCBON | NUMBER(12,4) | Percentual de bonificacao. | OPERACIONAL | — |
| PERCFRETE | NUMBER(12,4) | Percentual do frete | OPERACIONAL | — |
| PERCDESC | NUMBER(18,6) | Percentual de desconto | OPERACIONAL | — |
| NUMTRANSDEV | NUMBER(10,0) | Número de transferência de devolução | OPERACIONAL | — |
| CUSTOULTENTANT | NUMBER(18,6) | Custo última entrada anterior | OPERACIONAL | — |
| VALORULTENTANT | NUMBER(18,6) | Valor ultima entrada anterior | OPERACIONAL | — |
| CUSTOULTENT | NUMBER(18,6) | Custo da Última Entrada | OPERACIONAL | — |
| VALORULTENT | NUMBER(18,6) | Valor da Última Entrada | OPERACIONAL | — |
| QTESTGERANT | NUMBER(16,3) | QUANTIDADE GERENCIAL ANTERIOR | OPERACIONAL | — |
| QTESTANT | NUMBER(16,3) | Quantidade estoque anterior | OPERACIONAL | — |
| QTSALDOESTGER | NUMBER(16,3) | Quantidade saldo estoque gerencial | OPERACIONAL | — |
| QTSALDOEST | NUMBER(16,3) | Quantidade saldo estoque | OPERACIONAL | — |
| VLBASEIPI | NUMBER(18,6) | Valor base de IPI | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Valor do IPI | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Código do motorista | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| PERICMSANTECIPADO | NUMBER(12,4) | Percentual do ICMS antecipado. | OPERACIONAL | — |
| NUMLANCCP | NUMBER(8,0) | Número do lançamento CCP | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Código Fiscal | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Código do ST | OPERACIONAL | [PCTRIBUT](../fiscal/PCTRIBUT.md) (lógica) |
| PUNITNF | NUMBER(18,6) | Preço unitário da NF | OPERACIONAL | — |
| PERCOM | NUMBER(8,4) | Percentual de comissão | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Filial Virtual | OPERACIONAL | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| VLDESCONTO | NUMBER(18,6) | Valor Desconto | OPERACIONAL | — |
| CODDEVOL | NUMBER(4,0) | Código | OPERACIONAL | — |
| ESTOQUEDESBLOQUEADO | VARCHAR2(1) | Estoque desbloqueado | OPERACIONAL | — |
| VLBONIFIC | NUMBER(18,6) | Valor de bonificação | OPERACIONAL | — |
| PERCDESPADICIONAL | NUMBER(12,4) | Percentual ST GUIA. | OPERACIONAL | — |
| PERCDESPFIN | NUMBER(12,4) | % Desp. financ. (Vendor) | OPERACIONAL | — |
| PERCFRETEFOB | NUMBER(12,4) | % de frete FOB para o fornecedor na filial. | OPERACIONAL | — |
| PERCOUTRASDESP | NUMBER(12,4) | Percentual Outras Despesas. | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(18,6) | Acréscimos no item | OPERACIONAL | — |
| PERCDESCFIN | NUMBER(12,4) | Percentual de desconto financeiro por linha de prazo | OPERACIONAL | — |
| VLDESCCUSTOCMV | NUMBER(12,4) | Valor desconto custo CMV | OPERACIONAL | — |
| PERCIVA | NUMBER(12,4) | Alíquota de iva | OPERACIONAL | — |
| PERCINTEIRO | NUMBER(6,3) | Classificação arroz rotina 1330. | OPERACIONAL | — |
| PERCQUEBRADO | NUMBER(6,3) | % quebrado | OPERACIONAL | — |
| PERCIMPUREZA | NUMBER(6,3) | Classificação arroz rotina 1330. | OPERACIONAL | — |
| PERCVERMELHO | NUMBER(6,3) | Classificação arroz rotina 1330. | OPERACIONAL | — |
| PERCUMIDADE | NUMBER(6,3) | % umidade | OPERACIONAL | — |
| NUMBONO | NUMBER(8,0) | Número do bonus | OPERACIONAL | — |
| PERCICMRED | NUMBER(12,4) | Alíquota de redução ICMS | OPERACIONAL | — |
| QTVENDAEMB | NUMBER(12,3) | Quantidade venda embralagem | OPERACIONAL | — |
| PVENDAEMB | NUMBER(12,3) | Preço de venda embalagem | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número sequencial dos itens | OPERACIONAL | — |
| QTEMBALAGEM | NUMBER(12,3) | Quantidade embalagem | OPERACIONAL | — |
| PVENDAEMBALAGEM | NUMBER(18,6) | Preço de venda embalagem | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Custo de reposição | OPERACIONAL | — |
| NUMIDF | VARCHAR2(30) | Número IDF | OPERACIONAL | — |
| NUMFORMULARIO | NUMBER(10,0) | Número do formulário. | OPERACIONAL | — |
| CODCERTIFIC | NUMBER(8,0) | Código do certificado | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Cód.Auxiliar do produto. | OPERACIONAL | [PCEMBALAGEM](../core/PCEMBALAGEM.md) (lógica) |
| DTCANCEL | DATE | Data de cancelamento | OPERACIONAL | — |
| DTMOVLOG | DATE | Data de gravação do registro no banco de dados | OPERACIONAL | — |
| CODPRODPRINC | NUMBER(6,0) | Código do produto principal | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Percentual PIS | OPERACIONAL | — |
| VLCREDPIS | NUMBER(18,6) | Valor do crédito de pis | OPERACIONAL | — |
| VLCREDICMS | NUMBER(18,6) | Valor do crédito de icms | OPERACIONAL | — |
| PERICMFRETE | NUMBER(6,2) | Percentual ICMS frete CIF. | OPERACIONAL | — |
| VLCREDICMSFRETE | NUMBER(18,6) | Valor do ICMS frete CIF. | OPERACIONAL | — |
| QTULTENTANT | NUMBER(16,3) | Quantidade ultima entrada anterior | OPERACIONAL | — |
| DTULTENTANT | DATE | Data de última entrada anterior. | OPERACIONAL | — |
| CUSTOULTENTMED | NUMBER(18,6) | backup campo PCHISTEST | OPERACIONAL | — |
| VALORULTENTMED | NUMBER(18,6) | backup campo PCHISTEST | OPERACIONAL | — |
| CUSTOULTENTMEDANT | NUMBER(18,6) | Custo Última Entrada média anterior. | OPERACIONAL | — |
| VALORULTENTMEDANT | NUMBER(18,6) | Valor ultima entrada medicamento anterior | OPERACIONAL | — |
| PTABELA2 | NUMBER(18,6) | Preço tabela 2 | OPERACIONAL | — |
| QTAVARIA | NUMBER(20,6) | Quantidade de item avariado | OPERACIONAL | — |
| HORAPRODUCAO | DATE | Hora da produção. | OPERACIONAL | — |
| VLDESCSUFRAMA | NUMBER(18,6) | Valor desconto suframa | OPERACIONAL | — |
| PERCOUTROSCUSTOS | NUMBER(12,4) | Percentual de outros custos do item de importação. | OPERACIONAL | — |
| CODFUNCREQ | NUMBER(8,0) | Código do funcionário requisição | OPERACIONAL | — |
| DATAFABRICACAO | DATE | Indica a data de fabricação do item. | OPERACIONAL | — |
| DATAVALIDADE | DATE | Data de Validade | OPERACIONAL | — |
| REFCOR | VARCHAR2(20) | Referencia | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código Funcionário. | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| DATALIBQUARENTENA | DATE | Data de liberação da quarentena. | OPERACIONAL | — |
| CODFUNCQUARENTENA | NUMBER(8,0) | Código do funcionário em quarentena. | OPERACIONAL | — |
| QTHORAS | NUMBER(6,2) | Quantidade horas | OPERACIONAL | — |
| QTDEVOL | NUMBER(20,6) | Quantidade devolvida da indenização. | OPERACIONAL | — |
| VLDESCICMISENCAO | NUMBER(18,6) | VALOR DESONERAÇÃO IMPOSTO | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote | OPERACIONAL | — |
| NUMOP | NUMBER(8,0) | Indica o numero da ordem de produção. | OPERACIONAL | — |
| NUMTRANSOP | NUMBER(10,0) | Número de transação de ordem de produção | OPERACIONAL | — |
| CUSTOREALSEMSTANT | NUMBER(18,6) | Custo real sem ST anterior. | OPERACIONAL | — |
| CUSTOREALSEMST | NUMBER(18,6) | Custo real sem st | OPERACIONAL | — |
| VLINDENIZ | NUMBER(18,6) | Valor indenização | OPERACIONAL | — |
| PERCSUFRAMA | NUMBER(12,4) | Percentual do suframa | OPERACIONAL | — |
| VLSUFRAMA | NUMBER(18,6) | Valor total da suframa | OPERACIONAL | — |
| TIPOTIS | VARCHAR2(1) | Tipo TIS | OPERACIONAL | — |
| ALIQUOTATIS | NUMBER(5,2) | Aliquota TATIS | OPERACIONAL | — |
| INDLOCAL | VARCHAR2(1) | Indicador local | OPERACIONAL | — |
| PERICMGUIAPROPRIA | NUMBER(5,2) | Percentual de ICM quando é guia própria | OPERACIONAL | — |
| CUSTOREPANT | NUMBER(18,6) | Custo Reposição Anterior. | OPERACIONAL | — |
| PERCICMCP | NUMBER(10,2) | Percentual de ICM Contas a Pagar | OPERACIONAL | — |
| NUMTRANSAVULSA | NUMBER(10,0) | O número da transação de Ordem de serviço avulsa usada na reserva. | OPERACIONAL | — |
| IVA | NUMBER(8,4) | Valor do IVA, que será informada quando o ST for agregado ao valor de outras despesas | OPERACIONAL | — |
| ALIQICMS1 | NUMBER(12,4) | Alíquota de ICMS Interna. | OPERACIONAL | — |
| ALIQICMS2 | NUMBER(12,4) | Alíquota de ICMS Externa. | OPERACIONAL | — |
| PAUTA | NUMBER(18,6) | Valor de pauta do ICMS | OPERACIONAL | — |
| PERCBASERED | NUMBER(8,4) | Percentual de Base de Redução. | OPERACIONAL | — |
| VLDESCCOM | NUMBER(18,6) | Valor desconto de comissão | OPERACIONAL | — |
| PERDESCCOM | NUMBER(12,4) | Percentual de desconto comercial. | OPERACIONAL | — |
| VLDESCFIN | NUMBER(18,6) | Valor do desconto financeiro | OPERACIONAL | — |
| PERDESCFIN | NUMBER(12,4) | Mesmo campo gravado no pedido, que é replicado durante o faturamento. | OPERACIONAL | — |
| PERBONIFIC | NUMBER(12,4) | Percentual de bonificação | OPERACIONAL | — |
| HORALANC | VARCHAR2(2) | Hora de entrega | OPERACIONAL | — |
| MINUTOLANC | VARCHAR2(2) | Minuto do lançamento. | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | ROTINA QUE GRAVOU A INFORMACAO | OPERACIONAL | — |
| EQUIPLANC | VARCHAR2(64) | Equipamento Lançamento | OPERACIONAL | — |
| FUNCLANC | VARCHAR2(30) | Funcionário logado que alterou o registro | OPERACIONAL | — |
| PERFRETECMV | NUMBER(8,4) | Percentual frete CMV | OPERACIONAL | — |
| VLDESCRODAPE | NUMBER(18,6) | Valor desconto rodapé | OPERACIONAL | — |
| STCLIENTEGNRE | NUMBER(18,6) | Situação tributária cliente GNRE | OPERACIONAL | — |
| COMPLEMENTO | VARCHAR2(40) | Complemento | OPERACIONAL | — |
| CUSTOFINEST | NUMBER(18,6) | Campo para registrar o custo financeiro original do produto. | OPERACIONAL | — |
| PERCBASEREDSTFONTE | NUMBER(8,4) | Percentual de base de redução ST fonte | OPERACIONAL | — |
| PERCBASEREDST | NUMBER(8,4) | Será utilizado para o cálculo de redução de base de ST (rotina 209). | OPERACIONAL | — |
| PERDESCCUSTO | NUMBER(8,4) | Percentual de desconto do custo | OPERACIONAL | — |
| CODICMTAB | NUMBER(8,4) | Codigo ICMS | OPERACIONAL | — |
| TXVENDA | NUMBER(8,6) | Taxa de venda | OPERACIONAL | — |
| NUMFORMULARIO2 | NUMBER(10,0) | Número do formulário 2 | OPERACIONAL | — |
| PERCOM2 | NUMBER(8,4) | Indica a comissão do primeiro profissional. | OPERACIONAL | — |
| PERCOM3 | NUMBER(8,4) | Indica a comissão do segundo profissional. | OPERACIONAL | — |
| PERCISS | NUMBER(8,4) | Percentual de ISS de serviço de transporte | OPERACIONAL | — |
| VLISS | NUMBER(18,6) | Valor ISS | OPERACIONAL | — |
| PERCCREDICMPRESUMIDO | NUMBER(8,4) | Percentual do crédido presumido | OPERACIONAL | — |
| CUSTOULTENTFIN | NUMBER(18,6) | Custo Financeiro última entrada | OPERACIONAL | — |
| CUSTOULTENTFINANT | NUMBER(18,6) | Custo da Última Entrada Financeira Anterior | OPERACIONAL | — |
| BASEBCR | NUMBER(18,6) | Valor base BCR | OPERACIONAL | — |
| STBCR | NUMBER(18,6) | ST de BCR | OPERACIONAL | — |
| CODPROMOCAO | VARCHAR2(10) | Código da promoção. | OPERACIONAL | — |
| PRAZOMEDIO | NUMBER(4,0) | Prazo médio | OPERACIONAL | — |
| LOCALIZACAO | VARCHAR2(40) | Descricao coluna LOCALIZACAO | OPERACIONAL | — |
| VLCREDPRESUMIDO | NUMBER(18,6) | Indica o valor do credito presumido de ICMS. | OPERACIONAL | — |
| VLREPASSE | NUMBER(18,6) | Valor Repasse | OPERACIONAL | — |
| PBONIFIC | NUMBER(18,6) | Preço bonificação | OPERACIONAL | — |
| PERCVENDA | NUMBER(5,2) | Indica o percentual negociado na venda. | OPERACIONAL | — |
| NUMTRANSENTULTENT | NUMBER(10,0) | Número da transação da última entrada | OPERACIONAL | — |
| NUMTRANSENTULTENTANT | NUMBER(10,0) | Número de transação de entrada da ultima entrada anterior | OPERACIONAL | — |
| PERCIVA2 | NUMBER(12,4) | Alíquota de ST Outorgado | OPERACIONAL | — |
| PERCALIQINT2 | NUMBER(12,4) | Não utilizado. | OPERACIONAL | — |
| VLPAUTA2 | NUMBER(12,4) | Não utilizado. | OPERACIONAL | — |
| PERCALIQEXT2 | NUMBER(12,4) | Não utilizado. | OPERACIONAL | — |
| VLBASEGNRE | NUMBER(20,6) | Valor base GNRE | OPERACIONAL | — |
| VLDESCPISSUFRAMA | NUMBER(18,6) | Valor desconto PIS suframa | OPERACIONAL | — |
| QTBLOQUEADA | NUMBER(20,6) | Quantidade bloqueada | OPERACIONAL | — |
| BRINDE | VARCHAR2(1) | Brinde. | OPERACIONAL | — |
| ITEMDIVERGENTE | VARCHAR2(1) | Item divergente | OPERACIONAL | — |
| PVENDABASE | NUMBER(18,6) | Preço de venda base | OPERACIONAL | — |
| QUALDIVERGENCIA | VARCHAR2(6) | Divergencia do item | OPERACIONAL | — |
| CUSTOULTENTANT2 | NUMBER(18,6) | Custo Última Entrada anterior 2. | OPERACIONAL | — |
| PRODBONIFICADO | VARCHAR2(1) | Identificador produto bonificado. | OPERACIONAL | — |
| PERCMEXIVA | NUMBER(10,6) | Campo usado no Winthor Mexico. | OPERACIONAL | — |
| PERCMEXIEPS | NUMBER(10,6) | Campo usado no Winthor Mexico. | OPERACIONAL | — |
| PERCMEXFPGC | NUMBER(10,6) | Campo usado no Winthor Mexico. | OPERACIONAL | — |
| VLMEXIVA | NUMBER(10,6) | Valor de IVA informado para NFs de consumo/imobilizado (quando a NF não tem itens). | OPERACIONAL | — |
| VLMEXIEPS | NUMBER(10,6) | Campo usado no Winthor Mexico. | OPERACIONAL | — |
| VLMEXFPGC | NUMBER(10,6) | Campo usado no Winthor Mexico. | OPERACIONAL | — |
| VLADICIONALBCST | NUMBER(18,6) | Valor adicional base de calculo st | OPERACIONAL | — |
| PERDESCFLEX | NUMBER(18,6) | Percentual de desconto Flex | OPERACIONAL | — |
| VLDESCFLEX | NUMBER(18,6) | Valor desconto Flex | OPERACIONAL | — |
| PERREDCOMISS | NUMBER(18,6) | Percentual de Redução da Comissão | OPERACIONAL | — |
| VLREDCOMISS | NUMBER(18,6) | Valor redução comissão supervisor | OPERACIONAL | — |
| TIPODESCAPLICADO | VARCHAR2(2) | Tipo de desconto aplicado | OPERACIONAL | — |
| PBASERCA | NUMBER(18,6) | Preço base RCA. | OPERACIONAL | — |
| PESOBRUTO | NUMBER(18,6) | Peso Bruto | OPERACIONAL | — |
| VLFRETEPORKG | NUMBER(18,6) | Valor do frete FOB por KG para o fornecedor na filial. | OPERACIONAL | — |
| VLFRETECONHEC | NUMBER(18,6) | Valor frete FOB. | OPERACIONAL | — |
| VLVERBACMV | NUMBER(18,6) | Valor verba fornecedor para redução CMV. | OPERACIONAL | — |
| NUMVERBAREBCMV | NUMBER(6,0) | Número da verba CMV | OPERACIONAL | — |
| CODEQUIPAMENTO | NUMBER(10,0) | Código do equipamento | OPERACIONAL | — |
| BASEICMSBCR | NUMBER(18,6) | Base ICMS Retido | OPERACIONAL | — |
| VLICMSBCR | NUMBER(18,6) | Valor ICMS BCR | OPERACIONAL | — |
| PERCOMSUP | NUMBER(8,4) | Percentual de comissão do supervisor | OPERACIONAL | — |
| PERREDCOMISSSUP | NUMBER(18,6) | Percentual de redução comissão por supervisor | OPERACIONAL | — |
| VLREDCOMISSSUP | NUMBER(18,6) | Valor redução comissão supervisor | OPERACIONAL | — |
| PERCICM2 | NUMBER(10,2) | Percentual de ICM 2 | OPERACIONAL | — |
| ALIQSTSAIDA | NUMBER(8,4) | Alíquota de Substituição Tributária para uso em casos de redução de base de st conforme legislação estadual como exemplo legislação do estado de Alagoas. Esta substituição tributária não afeta o valor da venda ou CMV. | OPERACIONAL | — |
| BASESTSAIDA | NUMBER(18,6) | Base de Substituição Tributária para uso em casos de redução de base de st conforme legislação estadual, como exemplo legislação do estado de Alagoas. Esta substituição tributária não afeta o valor da venda ou CMV. | OPERACIONAL | — |
| STSAIDA | NUMBER(18,6) | Base de Substituição Tributária para uso em casos de redução de base de st conforme legislação estadual, como exemplo legislação do estado de Alagoas. | OPERACIONAL | — |
| QTCX | NUMBER(14,6) | Quantidade caixa | OPERACIONAL | — |
| QTPECAS | NUMBER(14,6) | Quantidade de peças | OPERACIONAL | — |
| CODECF | VARCHAR2(4) | Cód.de tributação do ECF . | OPERACIONAL | — |
| PERCIVAMEX | NUMBER(8,4) | Utilizado no cálculo do IVA (México) | OPERACIONAL | — |
| BASEIVAMEX | NUMBER(18,6) | Utilizado no cálculo do IVA (México) | OPERACIONAL | — |
| VLIVAMEX | NUMBER(18,6) | Utilizado no cálculo do IVA (México) | OPERACIONAL | — |
| BASEICMS2 | NUMBER(18,6) | Base de ICMS 2. | OPERACIONAL | — |
| NUMSEQPED | NUMBER(6,0) | Identificar qual é o produto do pedido de compra que gerou o desdobramento do mesmo no Item da Nota. | OPERACIONAL | — |
| PERACRESCIMOPF | NUMBER(8,4) | Percentual acrescimo | OPERACIONAL | — |
| BASEACRESCIMOPF | NUMBER(18,6) | Base de acrescimo | OPERACIONAL | — |
| VLACRESCIMOPF | NUMBER(18,6) | Valor acrescimo | OPERACIONAL | — |
| REDBASEIVA | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo de Substituição Tributária na Entrada. | OPERACIONAL | — |
| REDBASEALIQEXT | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo da Aliquota Externa ref a substituição Tributária na Entrada. | OPERACIONAL | — |
| NUMNEGOCIACAO | NUMBER(12,0) | Numero da negociação de importação. | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Código da Filial Retira. | OPERACIONAL | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| NUMVERBAOUTRAS | NUMBER(8,0) | Número de outras verbas | OPERACIONAL | — |
| PERCBONOUTRAS | NUMBER(14,4) | % Bonificação Outras Verbas | OPERACIONAL | — |
| VLBONIFICOUTRAS | NUMBER(18,6) | Valor de outras bonificacoes. | OPERACIONAL | — |
| PERCIMPORTACAO | NUMBER(8,2) | Percentual de Importação | OPERACIONAL | — |
| VLSISCOMEX | NUMBER(18,6) | Valor referente a despesas com SISCOMEX | OPERACIONAL | — |
| VLADUANEIRA | NUMBER(18,6) | Valor referente a despesas aduaneiras | OPERACIONAL | — |
| VLIMPORTACAO | NUMBER(18,6) | Percentual imposto importação | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Percentual COFINS | OPERACIONAL | — |
| VLCREDCOFINS | NUMBER(18,6) | Valor do crédito de cofins | OPERACIONAL | — |
| VLOUTRASDESPIMP | NUMBER(18,6) | Valor referente a outras despesas de importação | OPERACIONAL | — |
| VLACRESCRODAPE | NUMBER(18,6) | Valor acrescimo rodape | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Valor do PIS. | OPERACIONAL | — |
| NUMTRANSDEVFOR | NUMBER(10,0) | Valor do PIS. \|Campo do tipo numérico, de tamanho 18, com 6 casas decimais. | OPERACIONAL | — |
| PERDESCISENTOICMS | NUMBER(4,2) | % DESCONTO ISENÇÃO ICMS | OPERACIONAL | — |
| PLIQPED | NUMBER(18,6) | Preço líquido do pedido | OPERACIONAL | — |
| PROMOCAOBIRO | VARCHAR2(1) | Promoção BIRO | OPERACIONAL | — |
| CODFISCALOUTRASDESPENT | NUMBER(4,0) | Indicar a CFOP a ser utilizado para a tributação do valor de outras despesas. | OPERACIONAL | — |
| ALIQICMOUTRASDESPENT | NUMBER(4,2) | Indicar a alíquota a ser utilizada para tributação do valor de outras despesas. | OPERACIONAL | — |
| CODFISCALFRETEENT | NUMBER(4,0) | Indicar CFOP a ser utilizado para tributação do valor de frete CIF. | OPERACIONAL | — |
| ALIQICMFRETEENT | NUMBER(4,2) | Indicar a alíquota a ser utilizado para tributação do valor de frete CIF. | OPERACIONAL | — |
| FATORCUSTONATRANSF | NUMBER(18,6) | Indicar a alíquota a ser utilizado para tributação do valor de frete CIF. \|Campo do tipo numérico, de tamanho 4, com 2 casas decimais. | OPERACIONAL | — |
| TIPOITEM | VARCHAR2(1) | Utilizado no Faturamento (rotina 1400), gravando os seguintes valores: C - Cesta / I - Item da Cesta / N - nda. | OPERACIONAL | — |
| VLBASESTFORANF | NUMBER(18,6) | Utilizado no Faturamento (rotina 1400), gravando os seguintes valores: C - Cesta / I - Item da Cesta / N - nda. \|Campo caracter de tamanho 1 | OPERACIONAL | — |
| VLDESPADICIONAL | NUMBER(18,6) | Valor do ST GUIA. | OPERACIONAL | — |
| PVENDA1 | NUMBER(18,6) | Valor do preço a vista, para realização de cálculo de comissão sobre preço a vista. | OPERACIONAL | — |
| PERCAGREGADORST | NUMBER(8,4) | Valor do preço a vista, para realização de cálculo de comissão sobre preço a vista. \|Campo do tipo numérico, de tamanho 18, sendo 6 casas decimais. | OPERACIONAL | — |
| PRECOPAUTA | NUMBER(18,6) | Indica o Preço de Pauta. | OPERACIONAL | — |
| PERCBASEREDADICIONAL | NUMBER(18,6) | Indica o valor de Redução de Base de ICMS Adicional. | OPERACIONAL | — |
| BASEICMSADICIONAL | NUMBER(18,6) | Indica o valor Base de ICMS Adicional. | OPERACIONAL | — |
| VLVERBACMVCLI | NUMBER(18,6) | Indica o valor total da verba CMV registrado no pedido. | OPERACIONAL | — |
| PERCICMORIGINAL | NUMBER(10,2) | Percentual do ICMS original sem redução\|Campo do tipo numérico, de tamanho 10, com 2 casas decimais. | OPERACIONAL | — |
| VLPERCBON | NUMBER(18,6) | Valor da verba em mercadoria (segue padrão da tabela PCITEM) | OPERACIONAL | — |
| PERCVLBONIFIC | NUMBER(12,4) | Percentual da verba em dinheiro (segue padrão da tabela PCITEM) | OPERACIONAL | — |
| APROVEITACREDICMS | VARCHAR2(1) | Campo para indicar se o produto sera aproveitado credito de icms na entrada | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Campo para indicar se o produto sera aproveitado credito de icms na entrada\|Campo do tipo caracter, de tamanho 1. | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Exportado servidor | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Importado do servidor | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Data de importação do servidor principal. | OPERACIONAL | — |
| CODVASILHAME | NUMBER(6,0) | Código do Vasilhame associado ao produto. \|Campo do tipo numérico, de tamanho 6, sem casas decimais. | OPERACIONAL | — |
| APROVEITACREDPISCOFINS | VARCHAR2(1) | Código do Vasilhame associado ao produto. \|Campo do tipo numérico, de tamanho 6, sem casas decimais. | OPERACIONAL | — |
| VLULTENTCONTSEMST | NUMBER(18,6) | Valor da última entrada contábil. | OPERACIONAL | — |
| VLULTENTCONTSEMSTANT | NUMBER(18,6) | Valor da última entrada contábil anterior. | OPERACIONAL | — |
| TRUNCARITEM | VARCHAR2(1) | Para correção de diferenças de truncamento/arredondamento no subtotal do item das impressoras fiscais. | OPERACIONAL | — |
| DTEXPORTACAOWMS | DATE | Data de exportação para WMS | OPERACIONAL | — |
| CODFUNCEXPORTACAOWMS | NUMBER(8,0) | Código do funcionário da exportação WMS | OPERACIONAL | — |
| DTIMPORTACAOWMS | DATE | Data de importação para WMS | OPERACIONAL | — |
| CODFUNCIMPORTACAOWMS | NUMBER(8,0) | Código do funcionário da importação WMS | OPERACIONAL | — |
| PRODDESCRICAOCONTRATO | VARCHAR2(300) | Campo armazena a descrição do produto registrada no contrato. | OPERACIONAL | — |
| PERCDIREITOSADUANEIROS | NUMBER(8,4) | Campo para armazenar o percentual dos direitos aduaneiros. | OPERACIONAL | — |
| PERCIMPOSTOCONSUMO | NUMBER(8,4) | Campo para armazenar o percentual do imposto de consumo. | OPERACIONAL | — |
| PERCIMPOSTOSELO | NUMBER(8,4) | Campo para armazenar o percentual do imposto de selo. | OPERACIONAL | — |
| VALORDIREITOSADUANEIROS | NUMBER(18,6) | Campo para armazenar o valor dos direitos aduaneiros. | OPERACIONAL | — |
| VALORIMPOSTOCONSUMO | NUMBER(18,6) | Campo para armazenar o valor do imposto de consumo. | OPERACIONAL | — |
| VALORIMPOSTOSELO | NUMBER(18,6) | Campo para armazenar o valor do imposto de selo. | OPERACIONAL | — |
| VLIPIPORKG | NUMBER(18,6) | Indica valor do IPI por KG. | OPERACIONAL | — |
| PERCREDICMS | NUMBER(12,4) | Indica o percentual de crédito ICMS. | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Valor da diferença de aliquotas. | OPERACIONAL | — |
| BASEDIFALIQUOTAS | NUMBER(18,6) | Base da diferença entre alíquotas. | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(8,4) | Percentual de diferença de tributação. | OPERACIONAL | — |
| GERAGNRE_CNPJCLIENTE | VARCHAR2(1) | Campo para definir se a GNRE será paga pelo cliente. | OPERACIONAL | — |
| DTAPURACAO | DATE | Indica a data de apuração rebaixa CMV. | OPERACIONAL | — |
| PERCIMPPRODUTORURAL | NUMBER(12,2) | Indica o percentual do imposto do produtor rural. | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(20,6) | Indica o valor da base para o PIS/COFINS. | OPERACIONAL | — |
| QTCONF | NUMBER(20,6) | Indica a quantidade conferida. | OPERACIONAL | — |
| DTINICIOCONF | DATE | Indica a data de inicio da conferência. | OPERACIONAL | — |
| DTFIMCONF | DATE | Indica a data de fim da conferência. | OPERACIONAL | — |
| CODFUNCCONF | NUMBER(8,0) | Indica o código do funcionário que realizou a conferência. | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| CODFUNCEMBAL | NUMBER(8,0) | Indica o código do funcionário embalador. | OPERACIONAL | — |
| QTUNITEMB | NUMBER(18,6) | Indica a quantidade uitaria da embalagem. | OPERACIONAL | — |
| VLFRETE_RATEIO | NUMBER(18,6) | Indica o valor do frete no raterio. | OPERACIONAL | — |
| VLOUTRAS_RATEIO | NUMBER(18,6) | Indica o valor de outras despesas no rateio. | OPERACIONAL | — |
| NUMLOTEFAB | VARCHAR2(20) | Indica o número de frabricação do lote. | OPERACIONAL | — |
| GERAICMSLIVROFISCAL | VARCHAR2(1) | Gera ICMS livro fiscal | OPERACIONAL | — |
| TRGPCLOTE | VARCHAR2(1) | Definir se a trigger que atualiza o PCLOTE foi acionada ao inserir o registro no PCMOV. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(40) | Descrição do produto. | OPERACIONAL | — |
| PERICM | NUMBER(12,4) | % ICMS produto. | OPERACIONAL | — |
| ALIQICMSVIGENTE | NUMBER(5,2) | Aliq. ICMS vigente para o produto na UF. | OPERACIONAL | — |
| UNIDADE | VARCHAR2(2) | Unidade de medida do produto. | OPERACIONAL | — |
| TIPOMERCDEPTO | VARCHAR2(2) | Tipo merc. do departamento do produto. | OPERACIONAL | — |
| NBM | VARCHAR2(15) | NCM do produto. | OPERACIONAL | — |
| DV | NUMBER(1,0) | Digito verificador do produto. | OPERACIONAL | — |
| IVATRIBUT | NUMBER(8,4) | IVA da tributação do produto. | OPERACIONAL | — |
| CODPRODSINTEGRA | VARCHAR2(20) | Cód.Prod. para envio no arquivo sintegra. | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Indica se o produto é Importado. | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(12) | Embalagem do produto. | OPERACIONAL | — |
| CLASSIFICFISCAL | VARCHAR2(20) | Classificação fiscal do produto. | OPERACIONAL | — |
| PESOLIQ | NUMBER(12,6) | Peso liquido do produto. | OPERACIONAL | — |
| RUA | NUMBER(4,0) | Rua do produto no estoque. | OPERACIONAL | — |
| UFFORNEC | VARCHAR2(2) | UF do fornecedor do produto. | OPERACIONAL | — |
| HISTORICO | VARCHAR2(1) | Gerou histórico para o registro, sim ou não. | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Indica se o PIS/COFINS é retido. | OPERACIONAL | — |
| PERCICMSFRETEFOBST | NUMBER(12,4) | Percentual de crédito de ICMS sobre o valor Frete FOB, utilizado no calculo do ST | OPERACIONAL | — |
| PERACRESCIMOCUSTO | NUMBER(8,4) | Indica o precentual de acrescimo para o produto informática. | OPERACIONAL | — |
| VLPAUTAICMS | NUMBER(18,6) | Indica o valor de pauta ICMS. | OPERACIONAL | — |
| BCISS | NUMBER(18,6) | Indica a base de ISSQN | OPERACIONAL | — |
| COMPRACONSIGNADO | VARCHAR2(1) | Indica o produto adquirido em consignação | OPERACIONAL | — |
| CONTROLANUMSERIE | VARCHAR2(1) | Controla número de série. | OPERACIONAL | — |
| TIPOSEPARACAO | VARCHAR2(1) | Indica o tipo de separação. | OPERACIONAL | — |
| NUMVOLUMESCONFERENCIA | NUMBER(4,0) | Indica o número de volumes na conferência. | OPERACIONAL | — |
| PERCDESPFORANF | NUMBER(12,4) | Indica o percentual de despesa fora da nota. | OPERACIONAL | — |
| VLDESPFORANF | NUMBER(18,6) | Indica o valor da despesa fora da nota. | OPERACIONAL | — |
| CUSTOFORNEC | NUMBER(18,6) | Indica o último custo do produto no fornecedor. | OPERACIONAL | — |
| DTWMS | DATE | Data de gravação do WMS. | OPERACIONAL | — |
| PERCOMFILIALBROKER | NUMBER(8,4) | Indica o percentual de comissão para filial broker. | OPERACIONAL | — |
| PERCOMMOT | NUMBER(8,4) | Indica o percentual de comissão para motorista. | OPERACIONAL | — |
| TRANSACAOTRANSFERIDA | VARCHAR2(1) | Transferência já efetuada. | OPERACIONAL | — |
| VLCOFINS | NUMBER(24,6) | Indica o valor do COFINS. | OPERACIONAL | — |
| PERCDESCPIS | NUMBER(12,4) | Indica o % de desconto PIS aplicado na venda. | OPERACIONAL | — |
| PERCDESCCOFINS | NUMBER(12,4) | Indica o % de desconto COFINS aplicado na venda. | OPERACIONAL | — |
| VLDESCREDUCAOPIS | NUMBER(24,6) | Indica o valor de desconto PIS aplicado na venda. | OPERACIONAL | — |
| VLDESCREDUCAOCOFINS | NUMBER(24,6) | Indica o valor de desconto COFINS aplicado na venda. | OPERACIONAL | — |
| PERCOM4 | NUMBER(8,4) | Indica a comissão do terceiro profissional. | OPERACIONAL | — |
| TIPOFORNEC | VARCHAR2(1) | Indica o tipo do fornecedor. | OPERACIONAL | — |
| VOLUME | NUMBER(20,8) | Indica o volume do produto. | OPERACIONAL | — |
| DESCRICAO1 | VARCHAR2(45) | Descrição secundaria do produto. | OPERACIONAL | — |
| IVARESSARC | NUMBER(10,2) | IVA para ressarcimento. | OPERACIONAL | — |
| ICMSRESSARC | NUMBER(10,2) | Aliq. ICMS para ressarcimento. | OPERACIONAL | — |
| CALCCREDIPI | VARCHAR2(1) | Calcula custo com cred. IPI. | OPERACIONAL | — |
| ALIQAVULSADARE | NUMBER(5,2) | Aliquota avulsa de DARE. | OPERACIONAL | — |
| VLPAUTAICMSANTEC | NUMBER(18,6) | Vl.Pauta para ICMS antecipado. | OPERACIONAL | — |
| PERCIVAICMANTECIP | NUMBER(12,4) | Aliquota de ICMS antecipado. | OPERACIONAL | — |
| PERCALIQINTICMANTECIP | NUMBER(12,4) | Aliquota interna para ICMS antecipado. | OPERACIONAL | — |
| PERCALIQEXTICMANTECIP | NUMBER(12,4) | Aliquota externa para ICMS antecipado. | OPERACIONAL | — |
| TRIBFEDERAL | VARCHAR2(15) | Tributação federal. | OPERACIONAL | — |
| QTUNIT | NUMBER(6,2) | Menor Qt.Unitária. | OPERACIONAL | — |
| QTUNITCX | NUMBER(8,2) | Quantidade master. | OPERACIONAL | — |
| CODPASSEFISCAL | NUMBER(8,0) | Código do passe fiscal. | OPERACIONAL | — |
| PASSELIVRE | VARCHAR2(1) | Passe Livre. | OPERACIONAL | — |
| TIPOTRIBUTMEDIC | VARCHAR2(2) | Tipo tributação de medicamentos. | OPERACIONAL | — |
| CODFORNECPROD | NUMBER(6,0) | Código do fornecedor do produto. | OPERACIONAL | — |
| CODGENEROFISCAL | NUMBER(6,0) | Código genero fiscal. | OPERACIONAL | — |
| TIPOMERC | VARCHAR2(2) | Tipo da mercadoria. | OPERACIONAL | — |
| PERCINSS | NUMBER(8,4) | Indica o percentual de INSS. | OPERACIONAL | — |
| VLINSS | NUMBER(18,6) | Indica o valor do INSS. | OPERACIONAL | — |
| NUMCARANTERIOR | NUMBER(8,0) | Indica o numero do carregamento anterior. | OPERACIONAL | — |
| PERCICMSDIFERIDO | NUMBER(8,4) | Indica o percentual do ICMS diferido. | OPERACIONAL | — |
| VLICMSDIFERIDO | NUMBER(14,4) | Indica o valor do ICMS diferido. | OPERACIONAL | — |
| PAGTOGNRENOMEDOREMETENTE | VARCHAR2(1) | Gerar GNRE em nome do remetente. | OPERACIONAL | — |
| PERCSEGURO | NUMBER(12,4) | Indica o percentual de seguro. | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Indica o valor do seguro. | OPERACIONAL | — |
| PERCDESPDENTRONF | NUMBER(12,4) | Indica o percentual outras despesa na NF. | OPERACIONAL | — |
| VLDESPDENTRONF | NUMBER(18,6) | Indica o Valor outras despesas na NF. | OPERACIONAL | — |
| FUNDAPIANO | VARCHAR2(1) | Produto pertencente ao FUNDAP, legislação do Espirito Santos, para impressão de livros fiscais. | OPERACIONAL | — |
| CUSTONFSEMST | NUMBER(18,6) | Custo da NF sem ST. | OPERACIONAL | — |
| BASEICMSULTENT | NUMBER(18,6) | Base de ICMS para última entrada. | OPERACIONAL | — |
| CUSTONFSEMSTANT | NUMBER(18,6) | Custo da NF sem ST/anterior. | OPERACIONAL | — |
| BASEICMSULTENTANT | NUMBER(18,6) | Base de ICMS para última entrada / Anterior. | OPERACIONAL | — |
| PERCDESCICMSDIF | NUMBER(8,4) | Percentual do desconto de ICMS Difererido. | OPERACIONAL | — |
| VLDESCICMSDIF | NUMBER(18,6) | Valor do desconto de ICMS Difererido. | OPERACIONAL | — |
| ALTERNATIVO | VARCHAR2(10) | alternativa da formula de tinta. | OPERACIONAL | — |
| SIGLAQUALIDADE | VARCHAR2(10) | sigla da qualidade da tinta. | OPERACIONAL | — |
| VOLUMEDESEJADO | NUMBER(12,4) | volume de tinta vendido. | OPERACIONAL | — |
| CODBASE | VARCHAR2(40) | código da base vendida. | OPERACIONAL | — |
| CODFORMULA | VARCHAR2(20) | código da formula vendida. | OPERACIONAL | — |
| USADEBCREDRCABRIND | VARCHAR2(1) | Gerar débito ou crédito para o RCA no pedido brinde. | OPERACIONAL | — |
| PERCICMOP | NUMBER(10,2) | Percentual de ICMS de uma nota fical para orgão público | OPERACIONAL | — |
| CODDESCONTO | NUMBER(8,0) | Código de desconto (rotina 561) | OPERACIONAL | — |
| ISSRETIDO | VARCHAR2(1) | Se ISS retido sobre o valor do serviço prestado. | OPERACIONAL | — |
| PERCALIQEXTGUIA | NUMBER(12,4) | Percentual da alíquota externa para calculo do ST Guia. | OPERACIONAL | — |
| VLDIFPUNITCONT | NUMBER(18,6) | Valor da diferença entre a soma dos itens e total da nota fiscal. | OPERACIONAL | — |
| NUMADICAO | NUMBER(3,0) | Indica o número de adição em que está ligados os produtos. | OPERACIONAL | — |
| NUMSEQADICAO | NUMBER(3,0) | Indica o número sequencial de controle de adição. | OPERACIONAL | — |
| CODPRODRELEV | NUMBER(10,0) | Código de Produto Relevante. | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Código da Situação tributária do PIS/COFINS. | OPERACIONAL | — |
| CODPRODDNF | NUMBER(3,0) | Código do produto DNF. | OPERACIONAL | — |
| CAPVOLDNF | NUMBER(5,0) | Capacidade volumetrica DNF. | OPERACIONAL | — |
| FATORCONVDNF | NUMBER(18,6) | Fator de conversão DNF. | OPERACIONAL | — |
| PERCIISUSPENSO | NUMBER(8,4) | Percenctual de imposto de importação suspenso para cáculo do PIS, COFINS, ICMS e IPI. | OPERACIONAL | — |
| MOVIMENTACONTACORRENTERCA | VARCHAR2(1) | Movimenta conta corrente RCA. | OPERACIONAL | — |
| NUMTRANSITEM | NUMBER(18,0) | Número do item relacionado a tabela PCMOVCOMPLE. | OPERACIONAL | — |
| ROTINACAD | VARCHAR2(48) | Gravar a rotina que inseriu o registro na PCMOV | OPERACIONAL | — |
| APLICPERCIVAPAUTA | VARCHAR2(1) | Aplica %IVA sobre a Pauta ST.. | OPERACIONAL | — |
| SEQMOV | NUMBER(18,0) | GRAVAR A SEQUENCIA DA PCMOV | OPERACIONAL | — |
| TIPOEMBALAGEMPEDIDO | VARCHAR2(1) | Tipo da embalagem do item | OPERACIONAL | — |
| APROVEITACREDITOICMS | VARCHAR2(1) | Aproveita crédito de ICMS | OPERACIONAL | — |
| CALCBCRMANUAL | VARCHAR2(1) | Calcula BCR Manual ou automatico | OPERACIONAL | — |
| DTDENEGADA | DATE | Data denegada | OPERACIONAL | — |
| CODINTERNO | VARCHAR2(20) | Código interno do produto da empresa | OPERACIONAL | — |
| MOVESTOQUEGERENCIAL | VARCHAR2(1) | Movimenta estoque gerencial | OPERACIONAL | — |
| MOVESTOQUECONTABIL | VARCHAR2(1) | Movimenta estoque contabil | OPERACIONAL | — |
| NUMTRANSENTDESDLOTE | NUMBER(10,0) | Transação original do desdobramento do lote | OPERACIONAL | — |
| NUMTRANSENTORIGDESDLOTE | NUMBER(10,0) | Transação original do desdobramento do lote | OPERACIONAL | — |
| NUMTRANSHISTORICO | NUMBER(18,0) | Número Transação Histórico Movimentação | OPERACIONAL | — |
| DATACONSOLIDACAOPREFAT | DATE | Data consolidação Pré-Faturamento | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código do Depósito da Filial de Venda | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Código da Promoção Medicamento | OPERACIONAL | — |
| PCT_ESTOQUE | VARCHAR2(1) | Informa se a movimentação em questão passou pela PKG_ESTOQUE | OPERACIONAL | — |
| DATAESTOQUE | DATE | DATA DE MOVIMENTAÇÃO DE ESTOQUE | OPERACIONAL | — |
| QTINDUSTRIA | NUMBER(20,6) | Estoque indústira na movimentação de entrada, saída e cancelamento | OPERACIONAL | — |
| DEVSIMBOLICA | VARCHAR2(1) | Devolucao Simbolica S ou N | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| CODMARCA | NUMBER(8,0) | Código da marca do produto que está cadastrado no cadastro de produto | OPERACIONAL | [PCMARCA](../core/PCMARCA.md) (lógica) |
| CUSTOULTENTFISCAL | NUMBER(18,6) | Custo Patrimonial | OPERACIONAL | — |
| CODIGOTRIBUTACAOCBS | NUMBER(10,0) | Código da tributação cadastrada na rotina 4000 PCTRIBUTACAO. | OPERACIONAL | — |
| CSTCBS | VARCHAR2(3) | Código de Situação Tributária específico da CBS. | OPERACIONAL | — |
| CCLASSTRIBCBS | VARCHAR2(6) | Código de Classificação Tributária da CBS. | OPERACIONAL | — |
| VLBASECBS | NUMBER(18,6) | Valor da Base de Cálculo da CBS. | OPERACIONAL | — |
| ALIQCBS | NUMBER(10,4) | Alíquota CBS | OPERACIONAL | — |
| PERCREDBASECBS | NUMBER(10,4) | Percentual de redução da base de cálculo da CBS, se aplicável. | OPERACIONAL | — |
| VLCBS | NUMBER(23,10) | Valor da CBS | OPERACIONAL | — |
| ALIQESPECIFICACBS | NUMBER(10,4) | Alíquota específica da CBS, utilizada em casos onde a tributação é baseada em unidades de medida específicas. | OPERACIONAL | — |
| CODIGOTRIBUTACAOIBS | NUMBER(10,0) | Código da tributação IBS cadastrada na rotina 4000 PCTRIBUTACAO. | OPERACIONAL | — |
| CSTIBS | VARCHAR2(3) | Código de Situação Tributária específico do IBS. | OPERACIONAL | — |
| CCLASSTRIBIBS | VARCHAR2(6) | Código de Classificação Tributária do IBS. | OPERACIONAL | — |
| VLBASEIBS | NUMBER(18,6) | Valor da Base de Cálculo do IBS. | OPERACIONAL | — |
| ALIQIBS | NUMBER(10,4) | Alíquota percentual do IBS. | OPERACIONAL | — |
| PERCREDBASEIBS | NUMBER(10,4) | Percentual de redução da base de cálculo do IBS, se aplicável. | OPERACIONAL | — |
| VLIBS | NUMBER(23,10) | Valor do IBS calculado. | OPERACIONAL | — |
| ALIQESPECIFICAIBS | NUMBER(10,4) | Alíquota específica do IBS, utilizada em casos onde a tributação é baseada em unidades de medida específicas. | OPERACIONAL | — |
| CODIGOTRIBUTACAOIS | NUMBER(10,0) | Código da figura tributária na Rotina 4000 | OPERACIONAL | — |
| CSTIS | VARCHAR2(3) | Código de Situação Tributária do Imposto Seletivo E | OPERACIONAL | — |
| CCLASSTRIBIS | VARCHAR2(6) | Código de Classificação Tributária do Imposto Seletivo | OPERACIONAL | — |
| VLBASEIS | NUMBER(23,10) | Valor da Base de Cálculo do Imposto Seletivo | OPERACIONAL | — |
| ALIQIS | NUMBER(10,4) | Alíquota do Imposto Seletivo | OPERACIONAL | — |
| VLIS | NUMBER(23,10) | Valor do Imposto Seletivo | OPERACIONAL | — |
| ALIQESPECIFICAIS | NUMBER(10,4) | Alíquota específica por unidade de medida apropriada | OPERACIONAL | — |
| SOMATOTALNF_CBS | VARCHAR2(1) | Define se o valor do CBS irá somar no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| SOMATOTALNF_IBS | VARCHAR2(1) | Define se irá somar o valor do IBS no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| SOMATOTALNF_IS | VARCHAR2(1) | Define se irá somar o valor do IS no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| DFEREF_CHAVEACESSO | VARCHAR2(45) | Chave de acesso do DF-e referenciado | OPERACIONAL | — |
| DFEREF_NITEM | NUMBER(3,0) | Número do item do documento referenciado | OPERACIONAL | — |
| CODIGOTRIBUTACAOCBSIBS | NUMBER(10,0) | Código da figura tributária na Rotina 4000 | OPERACIONAL | — |
| CSTIBSCBS | VARCHAR2(3) | CST de IBS e CBS | OPERACIONAL | — |
| CCLASSTRIBIBSCBS | VARCHAR2(6) | CClassTrib IBS e CBS | OPERACIONAL | — |
| VLBASEIBSCBS | NUMBER(23,10) | Base de cálculo para IBS CBS | OPERACIONAL | — |
| VLTOTALITEMNFE | NUMBER(18,6) | Valor Total do Item da NF-e | OPERACIONAL | — |
| IBSUF | NUMBER(7,4) | Alíquota do IBS de competência das UF | OPERACIONAL | — |
| PDIFIBSUF | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| VDIFIBSUF | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PREDALIQIBSUF | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| PALIQEFETIBSUF | NUMBER(7,4) | Alíquota Efetiva do IBS de competência das UF que será aplicada a Base de Cálculo | OPERACIONAL | — |
| VIBSUF | NUMBER(23,10) | Valor do IBS de competência da UF | OPERACIONAL | — |
| PIBSMUN | NUMBER(7,4) | Alíquota do IBS de competência dos municípios | OPERACIONAL | — |
| PDIFIBSMUN | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| VDIFIBSMUN | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PREDALIQIBSMUN | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| PALIQEFETIBSMUN | NUMBER(7,4) | Alíquota Efetiva do IBS de competência do Município que será aplicada a Base de Cálculo | OPERACIONAL | — |
| VIBSMUN | NUMBER(23,10) | Valor do IBS de competência do Município | OPERACIONAL | — |
| PDIFCBS | NUMBER(7,4) | Percentual do diferimento | OPERACIONAL | — |
| VDIFCBS | NUMBER(23,10) | Valor do Diferimento | OPERACIONAL | — |
| PREDALIQCBS | NUMBER(7,4) | Percentual da redução de alíquota | OPERACIONAL | — |
| PALIQEFETCBS | NUMBER(7,4) | Alíquota Efetiva da CBS que será aplicada a Base de Cálculo | OPERACIONAL | — |
| CSTTRIBREG | VARCHAR2(3) | Código de Situação Tributária do IBS e CBS | OPERACIONAL | — |
| CCLASSTRIBREG | VARCHAR2(6) | Código de Classificação Tributária do IBS e CBS | OPERACIONAL | — |
| PALIQEFETREGIBSUF | NUMBER(7,4) | Valor da alíquota do IBS da UF | OPERACIONAL | — |
| VTRIBREGIBSUF | NUMBER(23,10) | Valor do Tributo do IBS da UF | OPERACIONAL | — |
| ALIQEFETREGIBSMUN | NUMBER(7,4) | Valor da alíquota do IBS do Município | OPERACIONAL | — |
| VTRIBREGIBSMUN | NUMBER(23,10) | Valor do Tributo do IBS do Município | OPERACIONAL | — |
| PALIQEFETREGCBS | NUMBER(7,4) | Valor da alíquota da CBS | OPERACIONAL | — |
| VTRIBREGCBS | NUMBER(23,10) | Valor do Tributo da CBS | OPERACIONAL | — |
| PIBSUFCOMPRAGOV | NUMBER(7,4) | Alíquota do IBS de competência do Estado para compra governamental | OPERACIONAL | — |
| VIBSUFCOMPRAGOV | NUMBER(23,10) | Valor do Tributo do IBS da UF calculado  para compra governamental | OPERACIONAL | — |
| PIBSMUNCOMPRAGOV | NUMBER(7,4) | Alíquota do IBS de competência do Município para compra governamental | OPERACIONAL | — |
| VIBSMUNCOMPRAGOV | NUMBER(23,10) | Valor do Tributo do IBS do Município calculado para compra governamental | OPERACIONAL | — |
| PCBGCOMPRAGOV | NUMBER(7,4) | Alíquota da CBS para compra governamental | OPERACIONAL | — |
| VCBSCOMPRAGOV | NUMBER(23,10) | Valor do Tributo da CBS calculado para compra governamental | OPERACIONAL | — |
| VITEM | NUMBER(22,10) | Valor do item | OPERACIONAL | — |
| SOMATOTALNF_CBSIBS | VARCHAR2(1) | Define se o valor do CBSIBS irá somar no valor total da nota S(Sim) ou N(Não) | OPERACIONAL | — |
| NUMLISTA | NUMBER(6,0) | Número da Lista de Presente | OPERACIONAL | — |
| PERCREDBASEIS | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| CPFRESPTECNICOAGRICOLA | VARCHAR2(14) | CPF Responsável Técnico Agrícola | OPERACIONAL | — |
| NUMRECEITUARIOAGRICOLA | VARCHAR2(30) | Nº Receituário Agrícola | OPERACIONAL | — |
| QTORIGEMTV10 | NUMBER(20,6) | QT ORIGINAL DA NOTA TV10 | OPERACIONAL | — |
| CODPRODORIGEMTV10 | NUMBER(6,0) | CODPROD DA NOTA TV10 | OPERACIONAL | — |
| INDTOT | NUMBER(1,0) | Gravar valor da tag indTot do xml | OPERACIONAL | — |
| VCBSESTCRED | NUMBER(15,2) | Valor CBS Estorno de Crédito | OPERACIONAL | — |
| VIBSESTCRED | NUMBER(15,2) | Valor IBS Estorno de Crédito | OPERACIONAL | — |
| CODROTA | NUMBER(10,0) | Código da rota de abastecimento de compra PCROTACOMPRAC | OPERACIONAL | [PCROTAEXP](../core/PCROTAEXP.md) (lógica) |
| CODFILIALDESTINO | VARCHAR2(2) | Código da filial de destino da compra da rota de abastecimento de compra | OPERACIONAL | — |
| VDEVTRIBIBSMUN | NUMBER(23,10) | Valor do tributo devolvido referente ao IBS Mun | OPERACIONAL | — |
| VDEVTRIBIBSUF | NUMBER(23,10) | Valor do tributo devolvido referente ao IBS UF | OPERACIONAL | — |
| VDEVTRIBCBS | NUMBER(23,10) | Valor do tributo devolvido referente ao CBS | OPERACIONAL | — |
| PERIBSCREDPRES | NUMBER(7,4) | Percentual do Crédito Presumido | OPERACIONAL | — |
| VIBSCREDPRES | NUMBER(23,10) | Valor do Crédito Presumido referente ao IBS | OPERACIONAL | — |
| PERCBSCREDPRES | NUMBER(7,4) | Percentual do Crédito Presumido | OPERACIONAL | — |
| VCBSCREDPRES | NUMBER(23,10) | Valor do Crédito Presumido referente ao CBS | OPERACIONAL | — |
| CCREDPRESIBS | NUMBER(2,0) | Código de classificação do crédito presumido IBS | OPERACIONAL | — |
| CCREDPRESCBS | NUMBER(2,0) | Código de classificação do crédito presumido CBS | OPERACIONAL | — |
| VIBSCREDPRESCONDSUS | NUMBER(23,10) | Valor do crédito presumido em condição suspensiva IBS | OPERACIONAL | — |
| VCBSCREDPRESCONDSUS | NUMBER(23,10) | Valor do crédito presumido em condição suspensiva CBS | OPERACIONAL | — |
| CCREDPRES | NUMBER(2,0) | Código de classificação do crédito presumido IBS/CBS | OPERACIONAL | — |
| VBCCREDPRES | NUMBER(23,10) | Base de calculo do crédito presumido IBS/CBS | OPERACIONAL | — |
| NUMNOTASERVICO | VARCHAR2(60) | Campo de 60 caracteres para nota de serviço | OPERACIONAL | — |
| PALIQEFETREGCBSZFM | NUMBER(7,4) | Alíquota Efetiva de Referência da CBS | OPERACIONAL | — |
| VTRIBREGCBSZFM | NUMBER(23,10) | Valor do Tributo Regular da CBS | OPERACIONAL | — |
| NUMSEQDEVOLUCAO | NUMBER(20,0) | Numero de sequencia da devolução | OPERACIONAL | — |
| RETORNO_SERVICO_CBS | CLOB | Retorno completo do serviço Fiscal referente à CBS, armazenado em formato JSON (CLOB) | OPERACIONAL | — |
| RETORNO_SERVICO_IBS | CLOB | Retorno completo do serviço Fiscal referente à IBS, armazenado em formato JSON (CLOB) | OPERACIONAL | — |
| RETORNO_SERVICO_IS | CLOB | Retorno completo do serviço Fiscal referente ao IS, armazenado em formato JSON (CLOB) | OPERACIONAL | — |
| CATIVSN | VARCHAR2(2) | Código de atividade do Simples Nacional para apuração do IBS/CBS (NT 2026.005) | OPERACIONAL | — |
| PIBSSN | NUMBER(7,4) | Alíquota efetiva do IBS para os Optantes do Simples Nacional (NT 2026.005) | OPERACIONAL | — |
| VIBSSN | NUMBER(13,2) | Valor do IBS para os Optantes do Simples Nacional (NT 2026.005) | OPERACIONAL | — |
| PCBSSN | NUMBER(7,4) | Alíquota efetiva da CBS para os Optantes do Simples Nacional (NT 2026.005) | OPERACIONAL | — |
| VCBSSN | NUMBER(13,2) | Valor da CBS para os Optantes do Simples Nacional (NT 2026.005) | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Movimentações válidas:** filtre `M.DTCANCEL IS NULL`.
- **Complemento de item:** valores detalhados de subtotal e ST de transferência ficam em `PCMOVCOMPLE` (`LEFT JOIN PCMOVCOMPLE MC ON M.NUMTRANSITEM = MC.NUMTRANSITEM`).
- **Operações (`CODOPER`):**
  - Em apurações de faturamento junto com `PCNFSAID`, exclua `M.CODOPER NOT IN ('SR', 'SO')`.
  - Para devoluções de entrada de clientes, filtre `M.CODOPER = 'ED'` (em conjunto com `PCNFENT` e `PCESTCOM`).
  - Em bonificações (`CODOPER = 'SB'` ou `CONDVENDA IN (5, 6, 11, 12)`), IPI/ST não compõem o valor líquido da venda.

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
