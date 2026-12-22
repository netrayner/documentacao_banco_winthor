# 📊 Tabela: PCLANCPREFAT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ADIANTAMENTO | VARCHAR2(1) | Campo para identificar se o lançamento de contas a pagar é proveniente de um adiantamento - (Rotina 745). | OPERACIONAL | — |
| AGENDAMENTO | VARCHAR2(1) | Indica se o lançamento foi enviado para agendamento S ou N. | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(40) | Assinatura borderô/cheque | OPERACIONAL | — |
| BANDEIRACARTAO | NUMBER(3,0) | Bandeira do Cartão de Credito ou Debito | OPERACIONAL | — |
| BOLETO | VARCHAR2(1) | Se já emitiu boleto | OPERACIONAL | — |
| CHAPA_RM | VARCHAR2(16) | Chapa de identificação da RM | OPERACIONAL | — |
| CNPJCREDENCCARTAO | VARCHAR2(18) | CNPJ da Credenciadora do Cartão | OPERACIONAL | — |
| CODCOBSEFAZ | VARCHAR2(4) | Código de cobrança da SEFAZ | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Comprador do produto. Na rotina de 1301 - Entrada de Mercadoria será pesquisado o código comprador do pedido de compra e gravar nesse campo. | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da conta | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| CODFORNEC | NUMBER(8,0) | Código do fornecedor | OPERACIONAL | — |
| CODFORNECPRINC | NUMBER(8,0) | Código do fornecedor principal | OPERACIONAL | — |
| CODFUNCAUTOR | NUMBER(8,0) | Código do funcionário | OPERACIONAL | — |
| CODFUNCAUTSUPLORC | NUMBER(8,0) | CODIGO FUNCIONARIO AUTORIZACAO SUPLEMENTACAO ORCAMENTARIA | OPERACIONAL | — |
| CODFUNCBAIXA | NUMBER(8,0) | Código do funcionário que fez a baixa | OPERACIONAL | — |
| CODFUNCESTORNOBAIXA | NUMBER(8,0) | Código do funcionário que fez o estorno | OPERACIONAL | — |
| CODFUNCRECLASSIFIC | NUMBER(8,0) | Código do funcionário que fez a reclassificação | OPERACIONAL | — |
| CODFUNCREJEICAOSUPLORC | NUMBER(8,0) | Funcionário que rejeitou a suplementqação orçamentária | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código do funcionário da última alteração do lançamento pela rotina 750. | OPERACIONAL | — |
| CODLANCAMENTORM | VARCHAR2(30) | Código de lançamento RM | OPERACIONAL | — |
| CODMOEDABAIXA | VARCHAR2(4) | Código da moeda de baixa de movimentação bancária | OPERACIONAL | — |
| CODPROJETO | NUMBER(6,0) | Código de Projeto. Cadastrado na 607 e informado na 749 e 631. | OPERACIONAL | — |
| CODRECEITA | NUMBER(4,0) | Código da Receita para Lançamentos de Tributos | OPERACIONAL | — |
| CODROTINAALT | VARCHAR2(40) | Rotina de alteração do contas a pagar | OPERACIONAL | — |
| CODROTINABAIXA | NUMBER(6,0) | Rotina da Baixa | OPERACIONAL | — |
| CODROTINACAD | VARCHAR2(40) | Rotina de cadastro do contas a pagar | OPERACIONAL | — |
| CODROTINAVERSAOALT | VARCHAR2(100) | Código e versão da rotina de alteração | OPERACIONAL | — |
| CODROTINAVERSAOBAIXA | VARCHAR2(100) | Código e versão da rotina de baixa | OPERACIONAL | — |
| CODROTINAVERSAOCAD | VARCHAR2(100) | Código e versão da rotina de cadastro | OPERACIONAL | — |
| CODROTINAVERSAODESD | VARCHAR2(100) | Código e versão da rotina de desdobramento | OPERACIONAL | — |
| CODSERVICOSPEDEFD | NUMBER(8,0) | Código do serviço da NF de serviço. | OPERACIONAL | — |
| COTACAO | NUMBER(18,6) | Valor da contação | OPERACIONAL | — |
| COTACAOBAIXA | NUMBER(18,6) | Valor da baixa da cotação | OPERACIONAL | — |
| DATAAUTSUPLORC | DATE | DATA AUTORIZACAO SUPLEMENTACAO ORCAMENTARIA | OPERACIONAL | — |
| DESCONTOFIN | NUMBER(14,2) | Desconto | OPERACIONAL | — |
| DTAGENDAMENTO | DATE | Data do agendamento. | OPERACIONAL | — |
| DTASSINATURA | DATE | Data da assinatura | OPERACIONAL | — |
| DTAUTOR | DATE | Data do autor | OPERACIONAL | — |
| DTBLOQ | DATE | Data do bloqueio. | OPERACIONAL | — |
| DTBORDER | DATE | Data do borderô | OPERACIONAL | — |
| DTCANCEL | DATE | Data cancelamento contas a pagar de entrada de NF. | OPERACIONAL | — |
| DTCHEQ | DATE | Data do cheque | OPERACIONAL | — |
| DTCOMPETENCIA | DATE | Indica a data da competencia. | OPERACIONAL | — |
| DTCOTACAO | DATE | Campo para armazenar a data da cotação do pedido de compra. | OPERACIONAL | — |
| DTDESD | DATE | Indica a data de desdobramento dos títulos gerados. | OPERACIONAL | — |
| DTEMISSAO | DATE | Data de emissão | OPERACIONAL | — |
| DTENVIOFLUIG | DATE | Campo indicador de envio de documento para o Fluig | OPERACIONAL | — |
| DTESTORNOBAIXA | DATE | Data do estorno da baixa | OPERACIONAL | — |
| DTIMPRESSAO | DATE | Data de impressão do Cheque/Boleto. | OPERACIONAL | — |
| DTLANC | DATE | Data do lançamento | OPERACIONAL | — |
| DTMOEDA | VARCHAR2(1) | Data da moeda | OPERACIONAL | — |
| DTPAGADIANTFOR | DATE | Data que o lancto. adiant. fornecedor foi pago (conciliado) pela 746. | OPERACIONAL | — |
| DTPAGTO | DATE | Data do pagamento | OPERACIONAL | — |
| DTPROCESSAMENTO | DATE | Data de processamento do arquivo retorno. | OPERACIONAL | — |
| DTPRORROG | DATE | Data da prorrogação | OPERACIONAL | — |
| DTRECLASSIFIC | DATE | Data da reclassificação | OPERACIONAL | — |
| DTREJEICAOSUPLORC | DATE | Data da rejeição da suplementação orçamentária | OPERACIONAL | — |
| DTREMESSA | DATE | Data de geração da remessa de pagamento. | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração do lançamento pela rotina 750. | OPERACIONAL | — |
| DTVENC | DATE | Data de vencimento | OPERACIONAL | — |
| DTVENCORIGEM | DATE | Data de vencimento origem | OPERACIONAL | — |
| DUPLIC | VARCHAR2(1) | Número da parcela | OPERACIONAL | — |
| DVAG | VARCHAR2(2) | Digito verificador da agência | OPERACIONAL | — |
| FORMAPGTO | VARCHAR2(4) | Forma de pagamento | OPERACIONAL | — |
| FORNECEDOR | VARCHAR2(60) | Parceiro do lançamento. | OPERACIONAL | — |
| FROTA_CODPRACA | NUMBER(4,0) | Dados de Frota: praça que foi feito o abastecimento, conserto, troca de pneu, travessia de balsa, etc. (rotinas 631/749). | OPERACIONAL | — |
| FROTA_CODVEICULO | NUMBER(4,0) | Dados de Frota: código do veículo. Necessário para infomar despesas que não são feitas em viagem, como pintura de baú (rotina 749). | OPERACIONAL | — |
| FROTA_COMISSAO | NUMBER(14,2) | Dados de Frota: valor da comissão paga ao motorista (rotina 1206). | OPERACIONAL | — |
| FROTA_DTABASTECE | DATE | Dados de Frota: data e horário do abastecimento. | OPERACIONAL | — |
| FROTA_KMABASTECE | NUMBER(12,2) | Dados de Frota: quilometragem do abastecimento. | OPERACIONAL | — |
| FROTA_NUMCAR | NUMBER(8,0) | Dados de Frota: carregamento (viagem) em que as despesas foram feitas (rotina 749). | OPERACIONAL | — |
| FROTA_PESO | NUMBER(5,0) | Dados de Frota: quantidade de peso do frete. | OPERACIONAL | — |
| FROTA_QTLITROS | NUMBER(20,6) | Dados de Frota: quantidade de litros que foi abastecido (rotinas 631/749). | OPERACIONAL | — |
| FUNCBLOQ | NUMBER(10,0) | Funcionário que realizou o bloqueio. | OPERACIONAL | — |
| GNRE | VARCHAR2(1) | Informar se o titulo foi gerado pela GNRE | OPERACIONAL | — |
| HISTORICO | VARCHAR2(200) | Histórico | OPERACIONAL | — |
| HISTORICO2 | VARCHAR2(200) | Histórico 2 | OPERACIONAL | — |
| HISTORICOREJEICAOSUPLORC | VARCHAR2(200) | Histórico da rejeição da suplementação orçamentária | OPERACIONAL | — |
| IDCONTROLEEMBARQUE | VARCHAR2(20) | Identificação do controle de embarque. | OPERACIONAL | — |
| IDENTIFICADORFGTS | VARCHAR2(16) | Indice de risco do título. | OPERACIONAL | — |
| INDICE | VARCHAR2(1) | Lacre + Digito de Conectividade Social | OPERACIONAL | — |
| LACREDIGCONECSOCIAL | NUMBER(11,0) | Identificador da conectitividade social | OPERACIONAL | — |
| LOCALIZACAO | VARCHAR2(20) | Localização | OPERACIONAL | — |
| MOEDA | VARCHAR2(1) | Moeda | OPERACIONAL | — |
| MOEDAESTRANGEIRA | NUMBER(6,0) | Moeda estrangeira | OPERACIONAL | — |
| MOEDAPARIDADE | NUMBER(6,0) | Moeda da Paridade. | OPERACIONAL | — |
| NFSERVICO | VARCHAR2(1) | Campo para indicar se o título gerado é referente a uma nota fiscal de serviço. | OPERACIONAL | — |
| NOMEFUNC | VARCHAR2(40) | Nome do funcionário | OPERACIONAL | — |
| NSUTEF | VARCHAR2(15) | Número de autorização do Cartão | OPERACIONAL | — |
| NUMAGDESTDOC | NUMBER(6,0) | Número da agência de destino do documento | OPERACIONAL | — |
| NUMAGDESTDOC2 | NUMBER(6,0) | Número da agência de destino do documento 2 | OPERACIONAL | — |
| NUMBANCO | NUMBER(4,0) | Número do banco | OPERACIONAL | — |
| NUMBANCOCONTRATO | NUMBER(10,0) | Número do banco do contrato de cambio | OPERACIONAL | — |
| NUMBCODESTDOC | NUMBER(4,0) | Número do banco de destino do documento | OPERACIONAL | — |
| NUMBORDERO | NUMBER(6,0) | Número do borderô | OPERACIONAL | — |
| NUMCCDESTDOC | NUMBER(10,0) | Número da conta corrente destino do documento | OPERACIONAL | — |
| NUMCHEQUE | VARCHAR2(20) | Número do cheque | OPERACIONAL | — |
| NUMCHEQUE2 | NUMBER(8,0) | Número do cheque 2 | OPERACIONAL | — |
| NUMCODBARRA | VARCHAR2(44) | Número do código de barras | OPERACIONAL | — |
| NUMCONTRATOCAMBIO | VARCHAR2(20) | Número do contrato de câmbio. | OPERACIONAL | — |
| NUMDIIMPORTACAO | VARCHAR2(40) | Campo utilizado para armazenar o número do documento de importação | OPERACIONAL | — |
| NUMDVDESTDOC | VARCHAR2(2) | Número do digito verificador de destino do documento | OPERACIONAL | — |
| NUMNEGOCIACAO | NUMBER(12,0) | Numero da negociação de importação. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota | OPERACIONAL | — |
| NUMNOTADEV | NUMBER(10,0) | Número da nota de devolução | OPERACIONAL | — |
| NUMPARCELAMENTO | NUMBER(6,0) | Número chave do parcelamento | OPERACIONAL | — |
| NUMSEQBORDERO | NUMBER(6,0) | Número de sequencia do borderô | OPERACIONAL | — |
| NUMSEQCONTRATOEMPRESTIMO | NUMBER(10,0) | Número sequencial do contrato. | OPERACIONAL | — |
| NUMSEQPARCELAMENTO | NUMBER(10,0) | Número sequencial de parcelamento utilizado para ordenação | OPERACIONAL | — |
| NUMSOLICITACAOFLUIG | NUMBER(10,0) | Campo com numero de solicitacao gerado pelo Fluig para indicacao de recebimento do documento pelo mesmo. | OPERACIONAL | — |
| NUMTAB | NUMBER(8,0) | Número da tabela | OPERACIONAL | — |
| NUMTRANS | NUMBER(10,0) | Número de transação | OPERACIONAL | — |
| NUMTRANSADIANTFOR | NUMBER(10,0) | Número de transação do adiantamento de fornecedor | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número de transação de entrada | OPERACIONAL | — |
| NUMTRANSENTNF | NUMBER(10,0) | Número de transação da NF de entrada | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação de venda | OPERACIONAL | — |
| NUMVIA | NUMBER(2,0) | Número da via | OPERACIONAL | — |
| NUMVIASFICHACP | NUMBER(4,0) | Número de vias da ficha | OPERACIONAL | — |
| OBSBLOQ | VARCHAR2(200) | Observação de bloqueio. | OPERACIONAL | — |
| OBSRETORNO | VARCHAR2(200) | Observação do processamento do arquivo retorno. | OPERACIONAL | — |
| OPCAOPAGAMENTOIPVA | NUMBER(1,0) | Campo referente a opção de pagamento de IPVA | OPERACIONAL | — |
| PAGTONOMEDOCLIENTE | VARCHAR2(1) | Indica se o responsável pela pagamento da GNRE é o cliente. | OPERACIONAL | — |
| PARCELA | VARCHAR2(6) | Número de prestação | OPERACIONAL | — |
| PERCDESCFINREAL | NUMBER(14,2) | Indica o percentual de desconto financeiro. | OPERACIONAL | — |
| PERCRECEITABRUTA | NUMBER(4,2) | Percentual da receita bruta utilizado no darf simples | OPERACIONAL | — |
| PORTADORCHEQUE | VARCHAR2(40) | Portador do cheque | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Ligação com PCPREST.PREST. | OPERACIONAL | — |
| PRORROG | NUMBER(4,0) | Se foi prorrogado | OPERACIONAL | — |
| QTDENVIOSFLUIG | NUMBER(4,0) | Campo com a quantidade de vezes de envio do documento ao Fluig. | OPERACIONAL | — |
| RAZAOCREDENCCARTAO | VARCHAR2(60) | Razão Social da Credenciadora do Cartão | OPERACIONAL | — |
| RECNUM | NUMBER(8,0) | Número do ID | CHAVE PRIMÁRIA (PK) | — |
| RECNUMBAIXA | NUMBER(8,0) | RecNum do lançamento principal da baixa. | OPERACIONAL | — |
| RECNUMPRINC | NUMBER(8,0) | Armazena em cada lançamento de rateio, o número do primeiro lançamento gerado. Agrupara lançamentos gerados que foram rateados em diversas contas diferentes. | OPERACIONAL | — |
| SERIE | VARCHAR2(5) | Serie | OPERACIONAL | — |
| TIPOAUTORIZACAO | VARCHAR2(2) | Tipo de autorização do pagamento do borderô. | OPERACIONAL | — |
| TIPOLANC | VARCHAR2(1) | Tipo de lançamento | OPERACIONAL | — |
| TIPOPAGTO | VARCHAR2(3) | Tipo de pagamento | OPERACIONAL | — |
| TIPOPARCEIRO | VARCHAR2(1) | Tipo de parceiro | OPERACIONAL | — |
| TIPOSERVICO | VARCHAR2(2) | Tipo de Serviço (20 - Pag. Fornecedor, 30 - Pag. Salários, 22 - Pag. Tributos, 99 - Outros Pag.) | OPERACIONAL | — |
| TXPERM | NUMBER(14,2) | Taxa de juros | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Valor do documento | OPERACIONAL | — |
| VALORDEV | NUMBER(12,2) | Valor de devolução | OPERACIONAL | — |
| VALORMOEDAESTRANGEIRA | NUMBER(18,6) | Campo para armazenar o valor do lançamento em moeda estrangeira. | OPERACIONAL | — |
| VLCOFINS | NUMBER(18,6) | Valor do imposto COFINS. | OPERACIONAL | — |
| VLCSRF | NUMBER(18,6) | Grava o valor do CSRF da NF de serviço. | OPERACIONAL | — |
| VLDESPFIN | NUMBER(18,6) | Valor Desp. financ. (Vendor) | OPERACIONAL | — |
| VLINSS | NUMBER(18,6) | Grava o valor do INSS da NF de serviço. | OPERACIONAL | — |
| VLINSSTOMADOR | NUMBER(18,6) | Grava o valor do INSS do tomador de serviço. | OPERACIONAL | — |
| VLIRRF | NUMBER(8,2) | Grava o valor do IRRF | OPERACIONAL | — |
| VLISS | NUMBER(18,6) | Grava o valor do ISS da NF de serviço. | OPERACIONAL | — |
| VLOUTRAS | NUMBER(12,0) | Outros valores. | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Valor do imposto PIS. | OPERACIONAL | — |
| VLRPARIDADEMOEDA | NUMBER(14,2) | Valor da Paridade da Moeda. | OPERACIONAL | — |
| VLRUTILIZADOADIANTFORNEC | NUMBER(12,2) | Valor que já foi utilizado pelo adiantamento a Fornecedor | OPERACIONAL | — |
| VLSESTSENAT | NUMBER(18,6) | Valor do imposto SEST SENAT | OPERACIONAL | — |
| VLVARIACAOCAMBIAL | NUMBER(18,6) | Valor da variação cambial. | OPERACIONAL | — |
| VPAGO | NUMBER(12,2) | Valor pago | OPERACIONAL | — |
| VPAGOBORDERO | NUMBER(14,2) | Valor pago do borderô | OPERACIONAL | — |
| VRECEITABRUTA | NUMBER(18,2) | Valor da Receita bruta utilizado no darf simples | OPERACIONAL | — |
| DATACONSOLIDACAOPREFAT | DATE | Data Consolidação Pré Faturamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
