# 📊 Tabela: PCHISTEST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QTEST | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTESTGER | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| CUSTOCONT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOULTENT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLVENDA | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VALORULTENT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTODOLAR | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREALSEMST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOULTENTMED | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOULTPEDCOMPRA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VALORULTENTMED | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTRESERV | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTBLOQUEADA | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTINDENIZ | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTPENDENTE | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| DTGERACAO | DATE | Sem descrição | OPERACIONAL | — |
| TOTALVLICMS | NUMBER(16,2) | Total de ICMS contido no estoque. | OPERACIONAL | — |
| TOTALVLST | NUMBER(16,2) | Total de ST contido no estoque. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(40) | Descrição do produto. | OPERACIONAL | — |
| PERICM | NUMBER(10,2) | % ICMS produto. | OPERACIONAL | — |
| ALIQICMSVIGENTE | NUMBER(5,2) | Aliq. ICMS vigente para o produto na UF. | OPERACIONAL | — |
| UNIDADE | VARCHAR2(2) | Unidade de medida do produto. | OPERACIONAL | — |
| TIPOMERCDEPTO | VARCHAR2(2) | Tipo Merc. Do departamento do departamento. | OPERACIONAL | — |
| NBM | VARCHAR2(15) | NCM do produto. | OPERACIONAL | — |
| DV | NUMBER(1,0) | Digito verificador do código do produto. | OPERACIONAL | — |
| TIPOMERC | VARCHAR2(2) | Tipo Merc. do produto. | OPERACIONAL | — |
| CODPRODSINTEGRA | VARCHAR2(20) | Cód.Prod. para envio no arquivo Sintegra. | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Indica se o produto é Importado. | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(12) | Embalagem do produto. | OPERACIONAL | — |
| CLASSIFICFISCAL | VARCHAR2(20) | Classificação fiscal do produto. | OPERACIONAL | — |
| CODAUXILIAR | VARCHAR2(20) | Cód.Auxiliar do produto. | OPERACIONAL | — |
| DTEXCLUSAOPROD | DATE | Data de exclusão do produto. | OPERACIONAL | — |
| HISTORICO | VARCHAR2(1) | Gerou histórico para o registro, sim ou não. | OPERACIONAL | — |
| CUSTOFORNEC | NUMBER(12,6) | Indica o custo do fornecedor. | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Indica se o PIS/COFINS é retido. | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Indica o percentual do PIS do produto. | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Indica o percentual COFINS do produto. | OPERACIONAL | — |
| CODICM | NUMBER(8,4) | Indica o percentual do ICMS do produto. | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Indica a situação tributária. | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | Indica o percentual de ST. | OPERACIONAL | — |
| CODGENEROFISCAL | NUMBER(6,0) | Indica o código do genero fiscal. | OPERACIONAL | — |
| FUNDAPIANO | VARCHAR2(1) | Produto pertencente ao FUNDAP, legislação do Espirito Santo, para impressão de livros fiscais. | OPERACIONAL | — |
| QTULTENT | NUMBER(16,3) | Indica a quantidade da ultima entrada. | OPERACIONAL | — |
| CODPRODRELEV | NUMBER(10,0) | Código de Produto Relevante. | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Código da Situação tributária do PIS/COFINS. | OPERACIONAL | — |
| QTTRANSITO | NUMBER(22,8) | Quantidade em Trânsito | OPERACIONAL | — |
| TOTALVLBASEICMS | NUMBER(16,2) | Valor Total da Base de ICMS | OPERACIONAL | — |
| TOTALVLIPI | NUMBER(16,2) | Total Valor IPI. | OPERACIONAL | — |
| TOTALVLPIS | NUMBER(16,2) | Total Valor PIS. | OPERACIONAL | — |
| TOTALVLCOFINS | NUMBER(16,2) | Total Valor COFINS. | OPERACIONAL | — |
| CODINTERNO | VARCHAR2(20) | Código interno do produto da empresa | OPERACIONAL | — |
| QTFRENTELOJA | NUMBER(22,6) | Quantidade no estoque da loja | OPERACIONAL | — |
| CUSTOFINSEMST | NUMBER(18,6) | Custo financeiro sem ST | OPERACIONAL | — |
| CUSTOULTENTFINSEMST | NUMBER(18,6) | Custo financeiro sem ST da última entrada | OPERACIONAL | — |
| CUSTOULTENTSEMST | NUMBER(18,6) | Custo sem ST da ultima entrada | OPERACIONAL | — |
| CUSTOFORNECSEMST | NUMBER(18,6) | Custo fornece sem ST | OPERACIONAL | — |
| CUSTONFSEMSTGUIAULTENT | NUMBER(18,6) | Custo NF sem ST Guia da última entrada | OPERACIONAL | — |
| CUSTONFSEMST | NUMBER(18,6) | Custo da NF sem ST | OPERACIONAL | — |
| CUSTONFSEMSTGUIAULTENTTAB | NUMBER(18,6) | Custo NF sem ST Guia da última entrada TAB | OPERACIONAL | — |
| CUSTONFSEMSTTAB | NUMBER(18,6) | Custo NF sem ST Tab | OPERACIONAL | — |
| CUSTOPROXIMACOMPRA | NUMBER(18,6) | Custo próxima compra | OPERACIONAL | — |
| CUSTOPROXIMACOMPRASEMST | NUMBER(18,6) | Custo próxima compra sem ST | OPERACIONAL | — |
| CUSTOREALLIQ | NUMBER(18,6) | Custo real Líquido | OPERACIONAL | — |
| CUSTOULTENTANT | NUMBER(18,6) | Custo última entrada anterior | OPERACIONAL | — |
| CUSTOULTENTCONT | NUMBER(18,6) | Custo contabil da última entrada | OPERACIONAL | — |
| CUSTOULTENTFIN | NUMBER(18,6) | Custo Financeiro última entrada | OPERACIONAL | — |
| CUSTOULTENTLIQ | NUMBER(18,6) | Custo Líquido da última entrada | OPERACIONAL | — |
| DTULTENT | DATE | Data última entrada | OPERACIONAL | — |
| VLCUSTODIAFIN | NUMBER(12,2) | Custo Financeiro dia | OPERACIONAL | — |
| VLCUSTODIAREAL | NUMBER(12,2) | Custo Real do dia | OPERACIONAL | — |
| VLCUSTOMESFIN | NUMBER(12,2) | Custo Financeiro do Mês | OPERACIONAL | — |
| VLCUSTOMESFINANT | NUMBER(14,2) | Custo Financeiro do Mês anterior | OPERACIONAL | — |
| VLCUSTOMESREAL | NUMBER(12,2) | Custo Real do Mês | OPERACIONAL | — |
| VLCUSTOMESREALANT | NUMBER(14,2) | Custo Real do Mês anterior | OPERACIONAL | — |
| VLFRETECONHECULTENT | NUMBER(18,6) | Valor conhecimento de frete última entrada | OPERACIONAL | — |
| VLFRETECONHECULTENTTAB | NUMBER(18,6) | Valor conhecimento de frete última entrada Futuro | OPERACIONAL | — |
| VLIMPORTACAOFCI | NUMBER(18,6) | Valor importação FCI | OPERACIONAL | — |
| VLPARCELAIMPFCI | NUMBER(18,6) | Valor Parcela Importação FCI | OPERACIONAL | — |
| VLSTGUIAULTENT | NUMBER(18,6) | Valor do ST guia da última entrada | OPERACIONAL | — |
| VLSTGUIAULTENTTAB | NUMBER(18,6) | Valor Tab do ST guia da última entrada | OPERACIONAL | — |
| VLSTULTENT | NUMBER(18,6) | Valor do ST da última entrada | OPERACIONAL | — |
| VLSTULTENTTAB | NUMBER(18,6) | Valor do ST da última entrada TAB | OPERACIONAL | — |
| VLULTENTCONTSEMST | NUMBER(18,6) | Valor contabil da última entrada sem ST | OPERACIONAL | — |
| VLULTPCOMPRA | NUMBER(18,6) | Valor do última pedido de compra | OPERACIONAL | — |
| BASEBCR | NUMBER(18,6) | Valor base BCR | OPERACIONAL | — |
| STBCR | NUMBER(18,6) | ST de BCR | OPERACIONAL | — |
| VLIPIULTENT | NUMBER(18,6) | Valor de IPI da ultima entrada | OPERACIONAL | — |
| BASEIPIULTENT | NUMBER(18,6) | Base de IPI da ultima entrada | OPERACIONAL | — |
| PERCIPIULTENT | NUMBER(18,6) | Percentual de IPI da ultima entrada | OPERACIONAL | — |
| QTTRANSITOTV13 | NUMBER(22,8) | Quantidade de estoque em trânsito | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Sem descrição | OPERACIONAL | — |
| QTEST_BKP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTESTGER_BKP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTINDUSTRIA | NUMBER(20,6) | Campo destinado a quantidade de produtos que está em poder da indústria, aguardando liberação. | OPERACIONAL | — |
| QTCROSSDOCK | NUMBER(22,8) | Saldo Estoque em Crossdocking | OPERACIONAL | — |
| VLMEDIAST | NUMBER(18,6) | Valor médio da ST com base nas entradas | OPERACIONAL | — |
| VLMEDIAICMS | NUMBER(18,6) | Valor Médio do ICMS com base nas entradas | OPERACIONAL | — |
| VLMEDIAFCPST | NUMBER(18,6) | Valor médio do FCP ST com base nas entradas | OPERACIONAL | — |
| QTESTOQUEEMTERCEIRO | NUMBER(22,8) | Quantidade de estoque em terceiros. | OPERACIONAL | — |
| QTESTOQUEDETERCEIRO | NUMBER(22,8) | Quantidade de estoque de terceiros. | OPERACIONAL | — |
| QTTRANSITOTV10 | NUMBER(22,8) | Quantidade em transito com o tipo de venda igual a 10 - Transferência. | OPERACIONAL | — |
| CUSTOFISCAL | NUMBER(18,6) | Custo Medio Fiscal | OPERACIONAL | — |
| CUSTOULTENTFISCAL | NUMBER(18,6) | Custo Ultima Entrada Fiscal | OPERACIONAL | — |
| VLMEDIABASEST | NUMBER(18,6) | Valor da média da base de ST | OPERACIONAL | — |
| RECALCULO | VARCHAR2(1) | Indica se o dado foi gerado automaticamente pelo processo de agendamento padrão da rotina 820 ou posteriormente por algum recálculo | OPERACIONAL | — |
| QTTRANSITOBENEFIC | NUMBER(22,8) | Quantidade de estoque em trânsito específica para beneficiamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
