# 📊 Tabela: PCLOGESTOQUE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| QTESTGERANT | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTESTGER | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTESTANT | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTEST | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTRESERVANT | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTRESERV | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTBLOQUEADAANT | NUMBER(20,6) | Descricao coluna QTBLOQUEADAANT | OPERACIONAL | — |
| QTBLOQUEADA | NUMBER(20,6) | Descricao coluna QTBLOQUEADA | OPERACIONAL | — |
| QTINDENIZANT | NUMBER(20,6) | Descricao coluna QTINDENIZANT | OPERACIONAL | — |
| QTINDENIZ | NUMBER(20,6) | Descricao coluna QTINDENIZ | OPERACIONAL | — |
| QTPENDENTEANT | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTPENDENTE | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTPEDIDAANT | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QTPEDIDA | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| USUARIO | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| MAQUINA | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| CUSTOCONT_ANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOCONT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTODOLAR_ANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTODOLAR | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOFIN_ANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREAL_ANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREP_ANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOULTENT_ANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOULTENT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREALSEMST_ANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREALSEMST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOULTENTFIN_ANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOULTENTFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTVENDAMES | NUMBER(16,3) | Indica a qunatidade venda mês. | OPERACIONAL | — |
| QTVENDAMESANT | NUMBER(16,3) | Indica a qunatidade venda mês anterior. | OPERACIONAL | — |
| QTVENDADIA | NUMBER(16,3) | Indica a quantidade de venda dia. | OPERACIONAL | — |
| QTVENDADIAANT | NUMBER(16,3) | Indica a quantidade de venda dia anterior. | OPERACIONAL | — |
| BASEICMSULTENT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| BASEICMSULTENT_ANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTONFSEMSTGUIAULTENT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTONFSEMSTGUIAULTENT_ANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTONFSEMST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTONFSEMST_ANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTFRENTELOJAANT | NUMBER(22,6) | Quantidade frente de loja anterior | OPERACIONAL | — |
| QTFRENTELOJA | NUMBER(22,6) | Quantidade frente de loja atual | OPERACIONAL | — |
| OBSAPLICACAO | VARCHAR2(200) | Observações da aplicação | OPERACIONAL | — |
| IDENTIFICADOR | NUMBER(16,0) | Identificar o número da transação que realizou a ultima alteração | OPERACIONAL | — |
| OBSAPLICACAO_ANT | VARCHAR2(200) | Observação de aplicação anterior | OPERACIONAL | — |
| VALORULTENT | NUMBER(18,6) | Valor da última entrada | OPERACIONAL | — |
| VALORULTENT_ANT | NUMBER(18,6) | Valor da última entrada anterior | OPERACIONAL | — |
| VLULTENTCONTSEMST | NUMBER(18,6) | Valor da última entrada contábil sem ST | OPERACIONAL | — |
| VLULTENTCONTSEMST_ANT | NUMBER(18,6) | Valor da última entrada contábil sem ST anterior | OPERACIONAL | — |
| CUSTOULTENTCONT | NUMBER(18,6) | Custo da última entrada contábil | OPERACIONAL | — |
| CUSTOULTENTCONT_ANT | NUMBER(18,6) | Custo da última entrada contábil anterior | OPERACIONAL | — |
| QTTRANSITO | NUMBER(22,8) | Quantidade de estoque em transito de importação | OPERACIONAL | — |
| QTTRANSITO_ANT | NUMBER(22,8) | Quantidade de estoque em transito de importação anterior | OPERACIONAL | — |
| QTTRANSITOTV13 | NUMBER(22,8) | Quantidade de estoque em transito de venda manifesto (TV13) | OPERACIONAL | — |
| QTTRANSITOTV13_ANT | NUMBER(22,8) | Quantidade de estoque em transito de venda manifesto (TV13) anterior | OPERACIONAL | — |
| QTINDUSTRIA | NUMBER(20,6) | Campo destinado a quantidade de produtos que está em poder da indústria, aguardando liberação. | OPERACIONAL | — |
| QTINDUSTRIAANT | NUMBER(20,6) | Campo destinado a quantidade de produtos que anteriormente estava em poder da indústria, aguardando liberação. | OPERACIONAL | — |
| ESTBONIFIC | VARCHAR2(1) | Estoque bonificado | OPERACIONAL | — |
| ESTBONIFICANT | VARCHAR2(1) | Estoque bonificado anterior | OPERACIONAL | — |
| QTESTOQUEEMTERCEIRO | NUMBER(22,8) | Quantidade de estoque em terceiros. | OPERACIONAL | — |
| QTESTOQUEDETERCEIRO | NUMBER(22,8) | Quantidade de estoque de terceiros. | OPERACIONAL | — |
| QTTRANSITOTV10 | NUMBER(22,8) | Quantidade em transito com o tipo de venda igual a 10 - Transferência. | OPERACIONAL | — |
| QTESTOQUEEMTERCEIRO_ANT | NUMBER(22,8) | Quantidade anterior de estoque em terceiros. | OPERACIONAL | — |
| QTESTOQUEDETERCEIRO_ANT | NUMBER(22,8) | Quantidade anterior de estoque de terceiros. | OPERACIONAL | — |
| QTTRANSITOTV10_ANT | NUMBER(22,8) | Quantidade anterior em transito com o tipo de venda igual a 10 - Transferência. | OPERACIONAL | — |
| CUSTOREALLIQ_ANT | NUMBER(18,6) | Descricao coluna CUSTOREALLIQ_ANT | OPERACIONAL | — |
| CUSTOREALLIQ | NUMBER(18,6) | Descricao coluna CUSTOREALLIQ | OPERACIONAL | — |
| CUSTOULTENTLIQ_ANT | NUMBER(18,6) | Descricao coluna CUSTOULTENTLIQ_ANT | OPERACIONAL | — |
| CUSTOULTENTLIQ | NUMBER(18,6) | Descicao coluna CUSTOULTENTLIQ | OPERACIONAL | — |
| CUSTOFINSEMST_ANT | NUMBER(18,6) | Descricao coluna CUSTOFINSEMST_ANT | OPERACIONAL | — |
| CUSTOFINSEMST | NUMBER(18,6) | Descricao coluna CUSTOFINSEMST | OPERACIONAL | — |
| CUSTOULTENTFINSEMST_ANT | NUMBER(18,6) | Descricao coluna CUSTOULTENTFINSEMST_ANT | OPERACIONAL | — |
| CUSTOULTENTFINSEMST | NUMBER(18,6) | Descricao Coluna CUSTOULTENTFINSEMST | OPERACIONAL | — |
| CUSTOFISCAL_ANT | NUMBER(18,6) | Descricao coluna CUSTOFISCAL_ANT | OPERACIONAL | — |
| CUSTOFISCAL | NUMBER(18,6) | Descricao Coluna CUSTOFISCAL | OPERACIONAL | — |
| CUSTOULTENTFISCAL_ANT | NUMBER(18,6) | Descricao coluna CUSTOULTENTFISCAL_ANT | OPERACIONAL | — |
| CUSTOULTENTFISCAL | NUMBER(18,6) | Descricao Coluna CUSTOULTENTFISCAL | OPERACIONAL | — |
| CUSTOULTENTSEMST_ANT | NUMBER(18,6) | Descricao coluna CUSTOULTENTSEMST_ANT | OPERACIONAL | — |
| CUSTOULTENTSEMST | NUMBER(18,6) | Descricao coluna CUSTOULTENTSEMST | OPERACIONAL | — |
| QTTRANSITOBENEFICANT | NUMBER(22,8) | Quantidade de estoque em trânsito específico para beneficiamento anterior | OPERACIONAL | — |
| QTTRANSITOBENEFIC | NUMBER(22,8) | Quantidade de estoque em trânsito específico para beneficiamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
