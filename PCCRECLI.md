# 📊 Tabela: PCCRECLI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DTLANC | DATE | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| VALOR | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| DTDESCONTO | DATE | Sem descrição | OPERACIONAL | — |
| CODFILIALDESC | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMNOTADESC | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| SERIEDESC | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| HORA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| ORIGEM | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDADESC | NUMBER(12,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENTDEVCLI | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| HISTORICO | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMERARIO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODMOVIMENTO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMLANCBAIXA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSBAIXA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMLANC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANS | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Indica a situação do Crédito: Nulo, P (Pendente) ou C (Cashback). P indica que o crédito não será usado durante o faturamento. C indica que o crédito é Cashback | OPERACIONAL | — |
| NUMINDENIZ | NUMBER(10,0) | Número da Indenização que gerou o Crédito. | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Código da rotina na qual o crédito foi gerado. | OPERACIONAL | — |
| PRESTRESTCLI | VARCHAR2(2) | Prestação usado somente na Restituição de Cliente (1259). | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Indica o número do Pedido gerado pela rotina 2075 no caixa. | OPERACIONAL | — |
| NUMCAIXA | NUMBER(8,0) | Indica o número do Caixa gerado pela 2075. | OPERACIONAL | — |
| CODFUNCCX | NUMBER(8,0) | Indica o código do Funcionário gerado pela 2075. | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Indica o número de Série da Impressora Fiscal. | OPERACIONAL | — |
| CODIGO | NUMBER(10,0) | Indica o numero identificador. | CHAVE PRIMÁRIA (PK) | — |
| VALORESTORNOLIBERADO | NUMBER(14,2) | Indica o valor de estorno liberado no caixa varejo. | OPERACIONAL | — |
| OBS | VARCHAR2(60) | Indica a observação para estorno do crédito. | OPERACIONAL | — |
| CODADMCARTAO | VARCHAR2(6) | Indica o código de operadora realizou operação SISCRED. | OPERACIONAL | — |
| NUMCUPOM | NUMBER(10,0) | Indica o numero do cupom. | OPERACIONAL | — |
| NSUTEF | VARCHAR2(15) | Indica o NSU da transação TEF. | OPERACIONAL | — |
| BIN | NUMBER(6,0) | Indica o BIN do cartão transação TEF. | OPERACIONAL | — |
| CODCLIORIG | NUMBER(6,0) | Código do cliente orignial | OPERACIONAL | — |
| NUMGIFTCARD | NUMBER(25,0) | Número do cartão GiftCard | OPERACIONAL | — |
| DTEMISSAOTITULO | DATE | Data de emissão do título desdobrado pela 410 ou 1228 | OPERACIONAL | — |
| NUMCRED | NUMBER(10,0) | Número do crédito de baixa / estorno | OPERACIONAL | — |
| DTESTORNO | DATE | Data do estorno ou cancelamento do crédito | OPERACIONAL | — |
| ROTINAINSERT | VARCHAR2(100) | Rotina e versão que criou o registro de crédito | OPERACIONAL | — |
| ROTINAULTIMAALTERACAO | VARCHAR2(100) | Rotina e versão que fez a última alteração no registro de crédito | OPERACIONAL | — |
| ROTINAESTORNO | VARCHAR2(100) | Rotina e versão que estornou o crédito | OPERACIONAL | — |
| ROTINABAIXA | VARCHAR2(100) | Rotina e versão que baixou ou descontou o crédito | OPERACIONAL | — |
| PRESTORIG | VARCHAR2(2) | Prest que originou o crédito. Para rastreabilidade de onde veio o crédito. | OPERACIONAL | — |
| DTVENC | DATE | Data de vencimento do crédito | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Plano de pagamento da venda que gerou o crédito | OPERACIONAL | — |
| OBSLIBERADO | VARCHAR2(18) | Observação | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento do crédito | OPERACIONAL | — |
| NUMDOCTOPDV | NUMBER(11,0) | Numero de documento do PDV Supermercados | OPERACIONAL | — |
| CODEMPRESAPDV | NUMBER(3,0) | Codigo da empresa do PDV Supermercados | OPERACIONAL | — |
| CODCHECKOUTPDV | NUMBER(3,0) | Codigo do checkout do PDV Supermercados | OPERACIONAL | — |
| DTVALIDADECASHBACK | DATE | Data de validade para cashback | OPERACIONAL | — |
| CASHBACK | VARCHAR2(1) | Campo para identificar se credito é oriundo de cashback ou não | OPERACIONAL | — |
| CODTIPOCHAVEPIX | VARCHAR2(2) | Código do tipo da chave pix que originou o crédito | OPERACIONAL | — |
| CHAVEPIX | VARCHAR2(100) | Chave pix que originou o crédito | OPERACIONAL | — |
| NUMTRANSPAGADIANTADO | NUMBER(10,0) | CAMPO QUE IDENTIFICA COM QUAL TRANSAÇÃO DE PAGTO ADIANTADO ESSE CRÉDITO ESTÁ VINCULADO | OPERACIONAL | — |
| COBANTECIPADA | VARCHAR2(1) | CAMPO QUE IDENTIFICA SE O CRÉDITO É DO TIPO PAGAMENTO ANTECIPADO | OPERACIONAL | — |
| QUITAPCPREST | VARCHAR2(1) | CAMPO QUE IDENTIFICA SE A PCPREST DEVERÁ SER QUITADA NO ATO DO FATURAMENTO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
