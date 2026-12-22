# 📊 Tabela: PCAPLICVERBAI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMAPLIC | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMVERBA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DTAPLIC | DATE | Sem descrição | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| QTESTGER | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| CUSTOFINANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREALANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLAPLIC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOFINATUAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREALATUAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREPANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREPATUAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOULTENTANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOULTENTATUAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTVENDA | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| VLVENDA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOFINANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREALANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREALSEMSTANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREALSEMSTATUAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| DTINICIOVIGENCIA | DATE | Sem descrição | OPERACIONAL | — |
| DTFIMVIGENCIA | DATE | Sem descrição | OPERACIONAL | — |
| PERCAPLIC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLAPLICUNITARIO | NUMBER(18,6) | Indica o valor unitário rebaixa CMV. | OPERACIONAL | — |
| CUSTOPROXIMACOMPRAANT | NUMBER(18,6) | Custo da próxima compra antes da aplicação de verba | OPERACIONAL | — |
| CUSTOPROXIMACOMPRAATUAL | NUMBER(18,6) | Custo da próxima compra após a aplicação da verba | OPERACIONAL | — |
| CUSTOFORNECANT | NUMBER(18,6) | Custo fornecedor após a aplicação da verba | OPERACIONAL | — |
| CUSTOFORNECATUAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Condição de Venda | OPERACIONAL | — |
| CUSTOFINSEMSTANT | NUMBER(18,6) | Custo financeiro sem ST Ant | OPERACIONAL | — |
| CUSTOFINSEMSTATUAL | NUMBER(18,6) | Custo financeiro sem ST Atual | OPERACIONAL | — |
| CUSTOFORNECSEMSTANT | NUMBER(18,6) | Custo fornecedor sem ST Ant | OPERACIONAL | — |
| CUSTOFORNECSEMSTATUAL | NUMBER(18,6) | Custo fornecedor sem ST Atual | OPERACIONAL | — |
| CUSTOPROXIMACOMPRASEMSTANT | NUMBER(18,6) | Custo próxima compra sem ST Ant | OPERACIONAL | — |
| CUSTOPROXIMACOMPRASEMSTATUAL | NUMBER(18,6) | Custo próxima compra sem ST Atual | OPERACIONAL | — |
| CUSTOULTENTSEMSTANT | NUMBER(18,6) | Custo última entrada sem ST Ant | OPERACIONAL | — |
| CUSTOULTENTSEMSTATUAL | NUMBER(18,6) | Custo última entrada sem ST Atual | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(13) | Nome da rotina de lançamento | OPERACIONAL | — |
| CODCLI | NUMBER(9,0) | Código do cliente | OPERACIONAL | — |
| CUSTOULTENTFINANT | NUMBER(18,6) | Custo da Última Entrada Financeira Anterior | OPERACIONAL | — |
| CUSTOULTENTFINATUAL | NUMBER(18,6) | Custo da Última Entrada Financeira Atual | OPERACIONAL | — |
| CUSTOULTENTFINSEMSTANT | NUMBER(18,6) | Custo da Última Entrada Financeira sem ST Anterior | OPERACIONAL | — |
| CUSTOULTENTFINSEMSTATUAL | NUMBER(18,6) | Custo da Última Entrada Financeira sem ST Atual | OPERACIONAL | — |
| TIPORATEIOVALORVERBA | VARCHAR2(1) | Tipo de rateio do valor da verba | OPERACIONAL | — |
| CODROTINAPOLITICA | VARCHAR2(48) | Nome/Código da rotina que criou a política comercial | OPERACIONAL | — |
| CODPOLITICA | NUMBER(10,0) | Código da politica comercial de venda | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Transação de venda de origem | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Numero do pedido de origem | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Numero de sequência da movimentação de origem | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
