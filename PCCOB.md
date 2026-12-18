# 📊 Tabela: PCCOB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCOB | VARCHAR2(4) | Código | CHAVE PRIMÁRIA (PK) | — |
| COBRANCA | VARCHAR2(30) | Nome | OPERACIONAL | — |
| PAGCOMISSAO | VARCHAR2(1) | Comissão | OPERACIONAL | — |
| TXJUROS | NUMBER(6,2) | Taxa de juros | OPERACIONAL | — |
| CODMOEDA | VARCHAR2(4) | Moeda | OPERACIONAL | — |
| BAIXACXBANCO | VARCHAR2(1) | Baixar no contas a receber | OPERACIONAL | — |
| NIVELVENDA | NUMBER(2,0) | Nível de venda | OPERACIONAL | — |
| FLUXOCX | VARCHAR2(1) | Fluxo de caixa | OPERACIONAL | — |
| COLUNAFLUXOCX | NUMBER(2,0) | Coluna fluxo | OPERACIONAL | — |
| NUMDIASVENCFLUXOCX | NUMBER(2,0) | Dias fluxo | OPERACIONAL | — |
| BLOQAUTOMATICO | VARCHAR2(1) | Bloqueio automático | OPERACIONAL | — |
| NUMDIASBLOQAUTOMATIC | NUMBER(4,0) | Nº de dias para bloqueio automático | OPERACIONAL | — |
| EXIBIRCXMOT | VARCHAR2(1) | Exibe no acerto de caixa | OPERACIONAL | — |
| EXIBIRBK | VARCHAR2(1) | Exibir no faturamento | OPERACIONAL | — |
| PERCACRESVENDA | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| PRAZOMAXIMOVENDA | NUMBER(4,0) | Prazo máximo de venda | OPERACIONAL | — |
| LETRACOB | VARCHAR2(2) | Letra cobrança | OPERACIONAL | — |
| BOLETO | VARCHAR2(1) | Boleto bancário | OPERACIONAL | — |
| CUSTODIA | VARCHAR2(1) | Cobrança de custódia | OPERACIONAL | — |
| PERMITEALTCOBDESD | VARCHAR2(1) | Altera no desdobramento | OPERACIONAL | — |
| PERCOM | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| VLTARIFA | NUMBER(14,2) | Valor tarifa bancária varejo — Utilizado em faturamento varejo. | OPERACIONAL | — |
| CODECF | VARCHAR2(6) | Forma de pagamento ECF | OPERACIONAL | — |
| CARTAO | VARCHAR2(1) | Cartão de crédito | OPERACIONAL | — |
| OBSNF | VARCHAR2(100) | Observação para nota fiscal | OPERACIONAL | — |
| NUMDIASLIBERACAOCREDITO | NUMBER(2,0) | Nº de dias para liberação de crédito | OPERACIONAL | — |
| CODCLICC | NUMBER(6,0) | Cliente (bandeira cartão) | OPERACIONAL | — |
| PRAZOCC | NUMBER(4,0) | Prazo (dias) | OPERACIONAL | — |
| PERCTXADMINCC | NUMBER(5,2) | % Taxa administração | OPERACIONAL | — |
| CODCONTACC | NUMBER(10,0) | Conta | OPERACIONAL | — |
| CODCOBCC | VARCHAR2(4) | Cobrança | OPERACIONAL | — |
| ENVIACOBRANCAFV | VARCHAR2(1) | Envia para força de vendas | OPERACIONAL | — |
| VALIDALIMCREDECF | VARCHAR2(1) | Valida limite de crédito ECF | OPERACIONAL | — |
| DIASCARENCIA | NUMBER(4,0) | Dias carência | OPERACIONAL | — |
| ACERTOAUTOCXMOT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODPARAPROTESTO | VARCHAR2(2) | Código do protesto | OPERACIONAL | — |
| ENVIOPARAPROTESTO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMDIASPROTESTO | VARCHAR2(2) | Prazo protesto | OPERACIONAL | — |
| NUMBANCO | NUMBER(4,0) | Nº do Banco C.M. — Utilizado na cobrança magnética, rotina 1504. | OPERACIONAL | — |
| PERMITEDESCDEVCLI | VARCHAR2(1) | Exibe devolução de cliente | OPERACIONAL | — |
| PERCOMMOT | NUMBER(5,2) | Percentual de Comissão da Cobrança para Motorista. Serão verificadas as cobranças existentes nos carregamento do Motorista, e aplicado este percentual sobre o valor dos títulos da cobrança | OPERACIONAL | — |
| COBRANCABROKER | VARCHAR2(1) | Cobrança broker | OPERACIONAL | — |
| VLMINPEDIDO | NUMBER(12,2) | Valor minimo de venda permitido para a cobrança. | OPERACIONAL | — |
| DEPOSITOBANCARIO | VARCHAR2(1) | Indica se a cobrança é relativa a Depósito Bancário. Caso positivo, no desdobramento das rotinas 1210 e 402, será obrigatório informar (Banco, Agência, Conta), seguindo o mesmo conceito de Cheques. | OPERACIONAL | — |
| TIPOCOMISSAO | VARCHAR2(1) | Indica qual o tipo de comissão da cobrança usado na apuração, que podem ser: [V] Vendas (1249, 1266), [L] Liquidez (1248) ou [A] Ambas (1248, 1249, 1266). | OPERACIONAL | — |
| CODBANCOTARIFA | NUMBER(4,0) | Código do Banco associado a cobrança no qual será utilizado o valor da tarifa bancária. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica qual filial a cobrança poderá ser usada. É opcional, logo, se estiver vazio, pode ser utilizado em todas as filiais. | OPERACIONAL | — |
| EXPORTARECF | VARCHAR2(1) | Indica se a cobrança é exporta para o Auto-Serviço. Será usado na rotina PCAUX2075. | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| SOMATARIFABANCDUPLIC | VARCHAR2(1) | Indica se a se a taxa de boleto da cobrança bancária será somada ao Contas a Receber (PCPREST). | OPERACIONAL | — |
| SOMATARIFABANCNF | VARCHAR2(1) | Indica se a se a taxa de boleto da cobrança bancária será somada ao Cabeçalho da Nota Fiscal (PCNFSAID). | OPERACIONAL | — |
| CODOPERADORACARTAO | VARCHAR2(6) | Campo para armazenar o código da operadora de cartão associada à cobrança. | OPERACIONAL | — |
| TIPOOPERACAOTEF | VARCHAR2(4) | Tipo de Operação de Cartão Tef. | OPERACIONAL | — |
| TIPOPAGTOECF | VARCHAR2(1) | Indica o tipo de pagamento. | OPERACIONAL | — |
| NUMMAXPARCELAS | NUMBER(4,0) | Indica o número maximo de parcelas. | OPERACIONAL | — |
| CODPARANAOPROTESTO | VARCHAR2(2) | Indica o código para não protesto. | OPERACIONAL | — |
| PERMITEBAIXAMANUAL | VARCHAR2(1) | Indica se retringe ou permite a baixa manual por cobrança. | OPERACIONAL | — |
| NUMVIASCPADICIONAL | VARCHAR2(3) | Indica o números de vias para cupons de convenio e entrega. | OPERACIONAL | — |
| CODBANDEIRA | NUMBER(6,0) | Código da Bandeira do Sitef. | OPERACIONAL | — |
| SELECIONACLIENTEECF | VARCHAR2(1) | Permite seleção de cliente para cobrança. | OPERACIONAL | — |
| AUTENTICARACERTOCX402 | VARCHAR2(1) | Autenticação mecânica no acerto de carga . | OPERACIONAL | — |
| UTILIZACHDESC | VARCHAR2(1) | Utiliza Cobrança desconto de cheque. | OPERACIONAL | — |
| CODCOBCHDESC | VARCHAR2(4) | Código de Cobrança desconto de cheque. | OPERACIONAL | — |
| CODCOBDEVCHDESC | VARCHAR2(4) | Código de Cobrança devolução desconto de cheque. | OPERACIONAL | — |
| PERMITECONTRAVALE | VARCHAR2(1) | PERMITE CONTRA VALE | OPERACIONAL | — |
| COBRANCAEMTRANSITO | VARCHAR2(1) | Utilizado para validação do pedido no momento do acerto realizado. | OPERACIONAL | — |
| CALCJUROSCOBRANCA | VARCHAR2(1) | Utilizar taxa cadastrada na cobrança | OPERACIONAL | — |
| CODIGOBANDEIRA | VARCHAR2(6) | Código da bandeira do cartão de crédito para cobrança | OPERACIONAL | — |
| CONVENIO | VARCHAR2(1) | Verificar se a empresa e conveniada. | OPERACIONAL | — |
| MXDIASINAD | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| MXINAD | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| RECARGACELULAR | VARCHAR2(1) | Restringir a recarga de celular | OPERACIONAL | — |
| CODREDE | NUMBER(6,0) | Código de rede | OPERACIONAL | — |
| TXPRIMEIRAPARCELA | VARCHAR2(1) | Define se a taxa da administradora do cartão será debitada na primeira parcela | OPERACIONAL | — |
| NAOVALIDAPRAZOMEDIO | VARCHAR2(1) | Não validar prazo médio no ato na venda | OPERACIONAL | — |
| CHEQUE | VARCHAR2(1) | Indica se a cobrança é cheque | OPERACIONAL | — |
| FLEXIVEL | VARCHAR2(1) | identificar que é uma cobrança do tipo flexível | OPERACIONAL | — |
| PERCMULTA | NUMBER(7,4) | Percentual de multa da cobrança | OPERACIONAL | — |
| COBSUPPLIERCARD | VARCHAR2(1) | É uma cobrança suppliercard | OPERACIONAL | — |
| CODCOBSEFAZ | VARCHAR2(4) | Código de cobrança da SEFAZ | OPERACIONAL | — |
| CODBANDEIRAOPERADORACARTAO | VARCHAR2(4) | Código da bandeira da operadora do cartão | OPERACIONAL | — |
| BANDEIRACARTAO | NUMBER(3,0) | Bandeira do Cartão de Credito ou Debito | OPERACIONAL | — |
| INDPAG | NUMBER(1,0) | Indicador da Forma de Pagamento(0= Pagamento à Vista/ 1= Pagamento à Prazo) | OPERACIONAL | — |
| CARTEIRADIGITAL | VARCHAR2(1) | Se é ou não uma carteira digital | OPERACIONAL | — |
| NOMECARTEIRADIGITAL | VARCHAR2(50) | Nome da carteira digital | OPERACIONAL | — |
| DESCRICAOFORMAPAGTO | VARCHAR2(60) | Descrição da forma de pagamento quando escolhido a opção 99 - Outros da tabela PCCOBSEFAZ | OPERACIONAL | — |
| VALIDALIMITECREDITO | VARCHAR2(1) | Define se a cobrança valida limite de crédito na venda | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| QTDEHORASEXPIRALINKPGTODIGITAL | NUMBER(4,0) | Quantidade de horas para expirar o link de pagamento (Cobrança Digital - PIX) | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração do registro | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de criação do registro | OPERACIONAL | — |
| CODCLIINTERMEDIADOR | NUMBER(9,0) | Código de cliente intermediador | OPERACIONAL | — |
| NUMDIASVENCPIX | NUMBER(2,0) | Numero de dias de vencimento do link de pagamento do PIX | OPERACIONAL | — |
| NAOBLOQPEDCOBDIG | VARCHAR2(1) | Não bloquear pedido cuja cobrança seja Digital(Cobrança Digital - PIX) | OPERACIONAL | — |
| CARTEIRAPIX | VARCHAR2(1) | Identificação do PIX Cobrança | OPERACIONAL | — |
| NAOVALIDARCLIBLOQVENDA | VARCHAR2(1) | Não validar cliente bloqueado em vendas com essa cobrança | OPERACIONAL | — |
| MODALIDADETEF | VARCHAR2(4) | Coluna referente ao valor retornado pelo Sitef | OPERACIONAL | — |
| REALIZACONFCEGAPDV | VARCHAR2(1) | Permite digitar os valores da cobrança no fechamento de caixa cego da rotina 2075. | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data alteracao | OPERACIONAL | — |
| CHAVEBOLEPIX | VARCHAR2(260) | Chave PIX vinculada a conta bancária utilizada para o recebimento do Bolepix | OPERACIONAL | — |
| BOLEPIX | VARCHAR2(1) | Indica se a cobrança é do tipo bolepix | OPERACIONAL | — |
| CODBANCOBOLEPIX | NUMBER(4,0) | Código do banco associado a cobrança no qual será utilizado para emitir o bolepix | OPERACIONAL | — |
| PERMITEBAIXABOLEPIXAMAIOR | VARCHAR2(1) | Indica se permite baixa à maior gerando receita da diferença | OPERACIONAL | — |
| PERMITEBAIXABOLEPIXAMENOR | VARCHAR2(1) | Indica se permite baixa à menor gerando despesa da diferença | OPERACIONAL | — |
| CREDIARIO | VARCHAR2(1) | Cobrança do tipo Crediário | OPERACIONAL | — |
| PERCTAXAADMCREDIARIO | NUMBER(6,2) | Percentual da taxa de administração do crediário | OPERACIONAL | — |
| GERACASHBACK | VARCHAR2(1) | Flag para armazenar se Cobrança gerará cashback ao ser utilizada | OPERACIONAL | — |
| PERCCASHBACK | NUMBER(5,2) | Armazena o percentual de cashback que a cobrança gerará ao ser utilizada | OPERACIONAL | — |
| COBANTECIPADA | VARCHAR2(1) | CAMPO QUE IDENTIFICA SE A COBRANÇA É DO TIPO PAGAMENTO ANTECIPADO | OPERACIONAL | — |
| QUITAPCPREST | VARCHAR2(1) | CAMPO QUE IDENTIFICA SE A PCPREST DEVERÁ SER QUITADA NO ATO DO FATURAMENTO | OPERACIONAL | — |
| CODBCOCOBANTECIPADA | NUMBER(4,0) | CAMPO QUE IDENTIFICA EM QUE BANCO GERA NUMERÁRIOS NO CASO DE QUITAÇÃO DA PCPREST NA COBRANÇA ANTECIPADA | OPERACIONAL | — |
| CODMOEDACOBANTECIPADA | VARCHAR2(4) | CAMPO QUE IDENTIFICA EM QUE MOEDA GERA NUMERÁRIOS NO CASO DE QUITAÇÃO DA PCPREST NA COBRANÇA ANTECIPADA | OPERACIONAL | — |
| LAYOUTBOLEPIX | NUMBER(1,0) | Campo que indica o layout para impressão de bolepix | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
