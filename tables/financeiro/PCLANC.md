# 📊 Tabela: PCLANC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| RECNUM | NUMBER(8,0) | RecNum da tabela PCLANC | CHAVE PRIMÁRIA (PK) | — |
| DTLANC | DATE | Data de lançamento do título no sistema (data)\tData de lançamento do título no sistema (data) | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da conta | OPERACIONAL | [PCCONTA](PCCONTA.md) (lógica) |
| CODFORNEC | NUMBER(9,0) | Descricao coluna CODFORNEC | OPERACIONAL | [PCFORNEC](../core/PCFORNEC.md) (lógica) |
| HISTORICO | VARCHAR2(200) | Gerou histórico para o registro, sim ou não. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota | OPERACIONAL | — |
| DUPLIC | VARCHAR2(1) | Número da duplicata (parcela) a pagar\tNúmero da duplicata (parcela) a pagar | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Valor | OPERACIONAL | — |
| DTVENC | DATE | Data de vencimento | OPERACIONAL | — |
| VPAGO | NUMBER(12,2) | Valor que foi pago no título\tValor que foi pago no título | OPERACIONAL | — |
| DTPAGTO | DATE | Data de pagamento do título (data)\tData de pagamento do título (data) | OPERACIONAL | — |
| LOCALIZACAO | VARCHAR2(200) | Descricao coluna LOCALIZACAO | OPERACIONAL | — |
| NUMNOTADEV | NUMBER(10,0) | Número da nota de devolução | OPERACIONAL | — |
| VALORDEV | NUMBER(12,2) | Valor de devolução da nota do título\tValor de devolução da nota do título | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | [PCFILIAL](../core/PCFILIAL.md) (lógica) |
| INDICE | VARCHAR2(1) | Indice de risco do título. | OPERACIONAL | — |
| PRORROG | NUMBER(4,0) | Se foi prorrogado | OPERACIONAL | — |
| NUMCHEQUE | VARCHAR2(20) | Número do cheque | OPERACIONAL | — |
| NUMBORDERO | NUMBER(6,0) | Número de borderô do título\tNúmero de borderô do título | OPERACIONAL | — |
| DTBORDER | DATE | Data do borderô | OPERACIONAL | — |
| VPAGOBORDERO | NUMBER(14,2) | Valor pago no borderô\tValor pago no borderô | OPERACIONAL | — |
| NUMSEQBORDERO | NUMBER(6,0) | Sequência Dentro do Borderô | OPERACIONAL | — |
| NUMCHEQUE2 | NUMBER(8,0) | Cópia do campo da PCLANC. | OPERACIONAL | — |
| NUMBANCO | NUMBER(4,0) | Número do banco | OPERACIONAL | — |
| DESCONTOFIN | NUMBER(14,2) | Valor de desconto aplicado ao título\tValor de desconto aplicado ao título | OPERACIONAL | — |
| TXPERM | NUMBER(14,2) | Valor da taxa de juros do título\tValor da taxa de juros do título | OPERACIONAL | — |
| TIPOLANC | VARCHAR2(1) | Tipo de lançamento | OPERACIONAL | — |
| DTEMISSAO | DATE | Data de emissão | OPERACIONAL | — |
| DTCHEQ | DATE | Data da Inclusão em Cheque | OPERACIONAL | — |
| NUMVIA | NUMBER(2,0) | Número da via | OPERACIONAL | — |
| TIPOPARCEIRO | VARCHAR2(1) | Tipo do parceiro vinculado ao título\tTipo do parceiro vinculado ao título | OPERACIONAL | — |
| NOMEFUNC | VARCHAR2(40) | Nome do funcionário | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(40) | Código MD-5 | OPERACIONAL | — |
| DTASSINATURA | DATE | Data da Assinatura | OPERACIONAL | — |
| TIPOPAGTO | VARCHAR2(3) | Tipo de pagamento | OPERACIONAL | — |
| NUMBCODESTDOC | NUMBER(4,0) | Número do banco de destino do documento | OPERACIONAL | — |
| NUMAGDESTDOC | NUMBER(6,0) | Número da agência de destino do documento | OPERACIONAL | — |
| NUMCCDESTDOC | NUMBER(12,0) | Número da conta corrente destino do documento | OPERACIONAL | — |
| NUMDVDESTDOC | VARCHAR2(2) | Número do digito verificador de destino do documento | OPERACIONAL | — |
| NUMCODBARRA | VARCHAR2(44) | Número do código de barras | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Transação de entrada | OPERACIONAL | [PCNFENT](../compras/PCNFENT.md) (lógica) |
| NUMTAB | NUMBER(8,0) | Número da tabela | OPERACIONAL | — |
| CODFORNECPRINC | NUMBER(9,0) | Descricao coluna CODFORNECPRINC | OPERACIONAL | [PCFORNEC](../core/PCFORNEC.md) (lógica) |
| HISTORICO2 | VARCHAR2(200) | Histórico 2 | OPERACIONAL | — |
| MOEDA | VARCHAR2(4) | Descricao coluna MOEDA | OPERACIONAL | — |
| DTMOEDA | VARCHAR2(1) | Data da moeda | OPERACIONAL | — |
| VLIRRF | NUMBER(8,2) | Grava o valor do IRRF | OPERACIONAL | — |
| VLSESTSENAT | NUMBER(18,6) | Grava o valor do SEST/SENAT. | OPERACIONAL | — |
| NUMTRANSADIANTFOR | NUMBER(10,0) | Número de transação de adiantamento de fornecedor | OPERACIONAL | — |
| CODFUNCBAIXA | NUMBER(8,0) | Código do Funcionário que Executou a Baixa | OPERACIONAL | — |
| NUMAGDESTDOC2 | NUMBER(6,0) | Número da agência de destino do documento 2 | OPERACIONAL | — |
| NUMVIASFICHACP | NUMBER(4,0) | Número de vias da ficha | OPERACIONAL | — |
| DVAG | VARCHAR2(2) | DvAg | OPERACIONAL | — |
| CODFUNCAUTOR | NUMBER(8,0) | Código do funcionário | OPERACIONAL | — |
| DTAUTOR | DATE | Data do autor | OPERACIONAL | — |
| CODROTINABAIXA | NUMBER(6,0) | Código da rotina que efetuou a baixa do lançamento | OPERACIONAL | — |
| NUMTRANS | NUMBER(10,0) | Número da Transação | OPERACIONAL | — |
| PORTADORCHEQUE | VARCHAR2(40) | Portador do Cheque | OPERACIONAL | — |
| CODFUNCRECLASSIFIC | NUMBER(8,0) | Código do funcionário que fez a reclassificação | OPERACIONAL | — |
| DTRECLASSIFIC | DATE | Data da reclassificação | OPERACIONAL | — |
| CODFUNCESTORNOBAIXA | NUMBER(8,0) | Código do Funcionário que Executou o Estorno da Baixa | OPERACIONAL | — |
| DTESTORNOBAIXA | DATE | Data de estorno de baixa de lançamento | OPERACIONAL | — |
| DTPRORROG | DATE | Data da prorrogação | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Comprador do produto. Na rotina de 1301 - Entrada de Mercadoria será pesquisado o código comprador do pedido de compra e gravar nesse campo. | OPERACIONAL | — |
| MOEDAESTRANGEIRA | NUMBER(6,0) | Código da moeda estrangeira | OPERACIONAL | — |
| COTACAO | NUMBER(18,6) | Valor da contação | OPERACIONAL | — |
| RECNUMPRINC | NUMBER(8,0) | Armazena em cada lançamento de rateio, o número do primeiro lançamento gerado. Agrupara lançamentos gerados que foram rateados em diversas contas diferentes. | OPERACIONAL | — |
| COTACAOBAIXA | NUMBER(18,6) | Valor da baixa da cotação | OPERACIONAL | — |
| FROTA_QTLITROS | NUMBER(20,6) | Dados de Frota: quantidade de litros que foi abastecido (rotinas 631/749). | OPERACIONAL | — |
| FROTA_CODPRACA | NUMBER(4,0) | Dados de Frota: praça que foi feito o abastecimento, conserto, troca de pneu, travessia de balsa, etc. (rotinas 631/749). | OPERACIONAL | — |
| FROTA_NUMCAR | NUMBER(8,0) | Dados de Frota: carregamento (viagem) em que as despesas foram feitas (rotina 749). | OPERACIONAL | — |
| FROTA_CODVEICULO | NUMBER(4,0) | Dados de Frota: código do veículo. Necessário para infomar despesas que não são feitas em viagem, como pintura de baú (rotina 749). | OPERACIONAL | — |
| FROTA_COMISSAO | NUMBER(14,2) | Dados de Frota: valor da comissão paga ao motorista (rotina 1206). | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda | OPERACIONAL | [PCNFSAID](../vendas/PCNFSAID.md) (lógica) |
| NUMDIIMPORTACAO | VARCHAR2(40) | Campo utilizado para armazenar o número do documento de importação | OPERACIONAL | — |
| ADIANTAMENTO | VARCHAR2(1) | Campo para identificar se o lançamento de contas a pagar é proveniente de um adiantamento - (Rotina 745). | OPERACIONAL | — |
| FROTA_DTABASTECE | DATE | Dados de Frota: data e horário do abastecimento. | OPERACIONAL | — |
| FROTA_KMABASTECE | NUMBER(12,2) | Dados de Frota: quilometragem do abastecimento. | OPERACIONAL | — |
| FROTA_PESO | NUMBER(5,0) | Dados de Frota: quantidade de peso do frete. | OPERACIONAL | — |
| DTCOTACAO | DATE | Campo para armazenar a data da cotação do pedido de compra. | OPERACIONAL | — |
| VALORMOEDAESTRANGEIRA | NUMBER(18,6) | Campo para armazenar o valor do lançamento em moeda estrangeira. | OPERACIONAL | — |
| PERCDESCFINREAL | NUMBER(14,2) | Indica o percentual de desconto financeiro. | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Ligação com PCPREST.PREST. | OPERACIONAL | — |
| NUMNEGOCIACAO | NUMBER(12,0) | Numero da negociação de importação. | OPERACIONAL | — |
| NFSERVICO | VARCHAR2(1) | Campo para indicar se o título gerado é referente a uma nota fiscal de serviço. | OPERACIONAL | — |
| DTPAGADIANTFOR | DATE | Data que o lancto. adiant. fornecedor foi pago (conciliado) pela 746. | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração do lançamento pela rotina 750. | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código do funcionário da última alteração do lançamento pela rotina 750. | OPERACIONAL | [PCEMPR](../core/PCEMPR.md) (lógica) |
| DTDESD | DATE | Indica a data de desdobramento dos títulos gerados. | OPERACIONAL | — |
| PAGTONOMEDOCLIENTE | VARCHAR2(1) | Indica se o responsável pela pagamento da GNRE é o cliente. | OPERACIONAL | — |
| DTCOMPETENCIA | DATE | Indica a data da competencia. | OPERACIONAL | — |
| BOLETO | VARCHAR2(1) | . | OPERACIONAL | — |
| CODPROJETO | NUMBER(6,0) | Código de Projeto. Cadastrado na 607 e informado na 749 e 631. | OPERACIONAL | — |
| VLISS | NUMBER(18,6) | Grava o valor do ISS da NF de serviço. | OPERACIONAL | — |
| VLINSS | NUMBER(18,6) | Grava o valor do INSS da NF de serviço. | OPERACIONAL | — |
| VLCSRF | NUMBER(18,6) | Grava o valor do CSRF da NF de serviço. | OPERACIONAL | — |
| FUNCBLOQ | NUMBER(10,0) | Funcionário que realizou o bloqueio. | OPERACIONAL | — |
| DTBLOQ | DATE | Data do bloqueio. | OPERACIONAL | — |
| OBSBLOQ | VARCHAR2(200) | Observação de bloqueio. | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Valor do imposto PIS. | OPERACIONAL | — |
| VLCOFINS | NUMBER(18,6) | Valor do imposto COFINS. | OPERACIONAL | — |
| NUMCONTRATOCAMBIO | VARCHAR2(20) | Número do contrato de câmbio. | OPERACIONAL | — |
| VLVARIACAOCAMBIAL | NUMBER(18,6) | Valor da variação cambial. | OPERACIONAL | — |
| VLOUTRAS | NUMBER(12,0) | Outros valores. | OPERACIONAL | — |
| IDCONTROLEEMBARQUE | VARCHAR2(20) | Identificação do controle de embarque. | OPERACIONAL | — |
| NUMTRANSENTNF | NUMBER(10,0) | Número de transação da NF de entrada | OPERACIONAL | — |
| AGENDAMENTO | VARCHAR2(1) | Indica se o lançamento foi enviado para agendamento S ou N. | OPERACIONAL | — |
| DTAGENDAMENTO | DATE | Data do agendamento. | OPERACIONAL | — |
| CODROTINACAD | VARCHAR2(40) | Rotina de cadastro do contas a pagar | OPERACIONAL | — |
| CODROTINAALT | VARCHAR2(40) | Rotina de alteração do contas a pagar | OPERACIONAL | — |
| FORMAPGTO | VARCHAR2(4) | Forma de pagamento | OPERACIONAL | — |
| VRECEITABRUTA | NUMBER(18,2) | Valor da Receita bruta utilizado no darf simples | OPERACIONAL | — |
| PERCRECEITABRUTA | NUMBER(4,2) | Percentual da receita bruta utilizado no darf simples | OPERACIONAL | — |
| CODRECEITA | NUMBER(4,0) | Código da Receita para Lançamentos de Tributos | OPERACIONAL | — |
| NUMPARCELAMENTO | NUMBER(6,0) | Número chave do parcelamento | OPERACIONAL | — |
| NUMSEQPARCELAMENTO | NUMBER(10,0) | Número sequencial de parcelamento utilizado para ordenação | OPERACIONAL | — |
| PARCELA | VARCHAR2(6) | Número de prestação | OPERACIONAL | — |
| DTCANCEL | DATE | Data cancelamento contas a pagar de entrada de NF. | OPERACIONAL | — |
| DTIMPRESSAO | DATE | Data de impressão do Cheque/Boleto. | OPERACIONAL | — |
| FORNECEDOR | VARCHAR2(60) | Parceiro do lançamento. | OPERACIONAL | — |
| VLRPARIDADEMOEDA | NUMBER(14,2) | Valor da Paridade da Moeda. | OPERACIONAL | — |
| MOEDAPARIDADE | NUMBER(6,0) | Moeda da Paridade. | OPERACIONAL | — |
| NUMSEQCONTRATOEMPRESTIMO | NUMBER(10,0) | Número sequencial do contrato. | OPERACIONAL | — |
| CODLANCAMENTORM | VARCHAR2(30) | Código de lançamento RM | OPERACIONAL | — |
| RECNUMBAIXA | NUMBER(8,0) | RecNum do lançamento principal da baixa. | OPERACIONAL | — |
| TIPOAUTORIZACAO | VARCHAR2(2) | Tipo de autorização do pagamento do borderô. | OPERACIONAL | — |
| VLRUTILIZADOADIANTFORNEC | NUMBER(12,2) | Valor que já foi utilizado pelo adiantamento a Fornecedor | OPERACIONAL | — |
| NUMBANCOCONTRATO | NUMBER(10,0) | Número do banco do contrato de cambio | OPERACIONAL | — |
| LACREDIGCONECSOCIAL | NUMBER(11,0) | Lacre + Digito de Conectividade Social | OPERACIONAL | — |
| OBSRETORNO | VARCHAR2(200) | Observação do processamento do arquivo retorno. | OPERACIONAL | — |
| VLDESPFIN | NUMBER(18,6) | Valor Desp. financ. (Vendor) | OPERACIONAL | — |
| VLINSSTOMADOR | NUMBER(18,6) | Grava o valor do INSS do tomador de serviço. | OPERACIONAL | — |
| DTPROCESSAMENTO | DATE | Data de processamento do arquivo retorno. | OPERACIONAL | — |
| DTREMESSA | DATE | Data de geração da remessa de pagamento. | OPERACIONAL | — |
| CODSERVICOSPEDEFD | NUMBER(8,0) | Código do serviço da NF de serviço. | OPERACIONAL | — |
| SERIE | VARCHAR2(5) | Serie | OPERACIONAL | — |
| CHAPA_RM | VARCHAR2(16) | Chapa de identificação da RM | OPERACIONAL | — |
| GNRE | VARCHAR2(1) | Informar se o titulo foi gerado pela GNRE | OPERACIONAL | — |
| IDENTIFICADORFGTS | VARCHAR2(16) | Identificador do FGTS | OPERACIONAL | — |
| CODROTINAVERSAOCAD | VARCHAR2(100) | Código e versão da rotina de cadastro | OPERACIONAL | — |
| CODROTINAVERSAOALT | VARCHAR2(100) | Código e versão da rotina de alteração | OPERACIONAL | — |
| CODROTINAVERSAOBAIXA | VARCHAR2(100) | Código e versão da rotina de baixa | OPERACIONAL | — |
| CODROTINAVERSAODESD | VARCHAR2(100) | Código e versão da rotina de desdobramento | OPERACIONAL | — |
| DTVENCORIGEM | DATE | Data de vencimento origem | OPERACIONAL | — |
| TIPOSERVICO | VARCHAR2(2) | Tipo de Serviço (20 - Pag. Fornecedor, 30 - Pag. Salários, 22 - Pag. Tributos, 99 - Outros Pag.) | OPERACIONAL | — |
| DTENVIOFLUIG | DATE | Campo indicador de envio de documento para o Fluig | OPERACIONAL | — |
| NUMSOLICITACAOFLUIG | NUMBER(10,0) | Campo com numero de solicitacao gerado pelo Fluig para indicacao de recebimento do documento pelo mesmo. | OPERACIONAL | — |
| QTDENVIOSFLUIG | NUMBER(4,0) | Campo com a quantidade de vezes de envio do documento ao Fluig. | OPERACIONAL | — |
| OPCAOPAGAMENTOIPVA | NUMBER(1,0) | Campo referente a opção de pagamento de IPVA | OPERACIONAL | — |
| CODCOBSEFAZ | VARCHAR2(4) | Código de cobrança da SEFAZ | OPERACIONAL | — |
| BANDEIRACARTAO | NUMBER(3,0) | Bandeira do Cartão de Credito ou Debito | OPERACIONAL | — |
| CNPJCREDENCCARTAO | VARCHAR2(18) | CNPJ da Credenciadora do Cartão | OPERACIONAL | — |
| RAZAOCREDENCCARTAO | VARCHAR2(60) | Razão Social da Credenciadora do Cartão | OPERACIONAL | — |
| NSUTEF | VARCHAR2(15) | Número de autorização do Cartão | OPERACIONAL | — |
| CODFUNCAUTSUPLORC | NUMBER(8,0) | CODIGO FUNCIONARIO AUTORIZACAO SUPLEMENTACAO ORCAMENTARIA | OPERACIONAL | — |
| DATAAUTSUPLORC | DATE | DATA AUTORIZACAO SUPLEMENTACAO ORCAMENTARIA | OPERACIONAL | — |
| CODMOEDABAIXA | VARCHAR2(4) | Código da moeda de baixa de movimentação bancária | OPERACIONAL | — |
| DTREJEICAOSUPLORC | DATE | Data da rejeição da suplementação orçamentária | OPERACIONAL | — |
| CODFUNCREJEICAOSUPLORC | NUMBER(8,0) | Funcionário que rejeitou a suplementqação orçamentária | OPERACIONAL | — |
| HISTORICOREJEICAOSUPLORC | VARCHAR2(200) | Histórico da rejeição da suplementação orçamentária | OPERACIONAL | — |
| DTAUTOR2 | DATE | Data da segunda autorização | OPERACIONAL | — |
| CODFUNCAUTOR2 | NUMBER(8,0) | Código do segundo funcionário que atutorização | OPERACIONAL | — |
| DATACONSOLIDACAOPREFAT | DATE | Data consolidação Pré-Faturamento | OPERACIONAL | — |
| UTILIZOURATEIOCONTA | VARCHAR2(1) | Definte se o lançamento usou o rateio de conta | OPERACIONAL | — |
| PRCRATEIOUTILIZADO | NUMBER(18,6) | Percentual do rateio que foi utilizado da conta gerencial | OPERACIONAL | — |
| DTAUTOR1 | DATE | Data da primeira autorização | OPERACIONAL | — |
| CODFUNCAUTOR1 | NUMBER(8,0) | Código do primeiro funcionário que atutorização | OPERACIONAL | — |
| AUTENTICACAO | VARCHAR2(64) | Autenticação bancária Segmento Z | OPERACIONAL | — |
| NUMPRESTACAOCONTA | NUMBER(10,0) | Número da prestação de contas da rot. 782 | OPERACIONAL | — |
| NUMADIANTAMENTO | NUMBER(10,0) | Número do adiantamento da rot. 782 | OPERACIONAL | — |
| DTCOTACAOBAIXA | DATE | Data de cotação na quitação do título negociado em moeda estrangeira. | OPERACIONAL | — |
| CODSERVICOSPEDIRPF | NUMBER(10,0) | Código do serviço de rendimento de pessoa física | OPERACIONAL | — |
| CODSERVICOSPEDIRPJ | NUMBER(10,0) | Código do serviço de rendimento de pessoa jurídica | OPERACIONAL | — |
| REINFEVENTOR4040 | VARCHAR2(1) | Definir se o lançamento se refere ao REINF Evento 4040 | OPERACIONAL | — |
| CODSERVICOSPEDBNI | NUMBER(10,0) | Código do serviço de rendimento de beneficiário não identificado | OPERACIONAL | — |
| DTCOMPETENCIAIRRETIDO | DATE | Informar o mês competência do IRRF para EFD-REINF | OPERACIONAL | — |
| CHAVEPIX | VARCHAR2(100) | Chave pix para transferência | OPERACIONAL | — |
| TIPOCHAVEPIX | VARCHAR2(20) | Descrição do tipo da chave pix | OPERACIONAL | — |
| CODTIPOCHAVEPIX | VARCHAR2(2) | Código do tipo da chave pix | OPERACIONAL | — |
| QRCODEPIX | VARCHAR2(500) | Qr-code para pagamento com pix | OPERACIONAL | — |
| VLBASEIR | NUMBER(18,6) | Valor Base IR | OPERACIONAL | — |
| VLBASEPCC | NUMBER(18,6) | Valor Base PIS COFINS CSRF | OPERACIONAL | — |
| RESCISAO | VARCHAR2(1) | Campo utilizado para informar se é contas a pagar de rescisão de contrato de RCA | OPERACIONAL | — |
| CODAGRUPAMENTO | NUMBER(10,0) | Código do agrupamento - Vínculo com PCLANCAGRUPADO | OPERACIONAL | — |
| DTAGRUPAMENTO | DATE | Data de agrupamento | OPERACIONAL | — |
| DTCANCELAGRUPAMENTO | DATE | Data do cancelamento do agrupamento | OPERACIONAL | — |
| CODFUNCAGRUPAMENTO | NUMBER(8,0) | Código funcionário que agrupou o título | OPERACIONAL | — |
| CODFUNCCANCELAGRUPAMENTO | NUMBER(8,0) | Código do funcionário que cancelou o agrupamento | OPERACIONAL | — |
| AGRUPADO | VARCHAR2(1) | Título agrupado | OPERACIONAL | — |
| PROVPARCEMP | VARCHAR2(1) | Parcelamento proveniente de empréstimo de contrato FINIMP | OPERACIONAL | — |
| LANCEXCLUIDO | VARCHAR2(1) | Campo utilizado pelo módulo contábil para identificar lançamentos que foram desdobrados e cancelados posteriormente | OPERACIONAL | — |
| LOGENVIOCP | VARCHAR2(200) | LOG DE ENVIO DE CONTAS A PAGAR | OPERACIONAL | — |
| DTENVIOCP | DATE | Data de envio do contas a pagar | OPERACIONAL | — |
| STATUSENVIOCP | VARCHAR2(30) | Status do envio de contas a pagar | OPERACIONAL | — |
| LOGRETORNOCP | VARCHAR2(200) | Log de retorno de contas a pagar | OPERACIONAL | — |
| STATUSRETORNOCP | VARCHAR2(30) | Status do retorno do contas a pagar | OPERACIONAL | — |
| DTRETORNOCP | DATE | Data de retorno do contas a pagar | OPERACIONAL | — |
| JSONENVIOCP | CLOB | Json de envio do contas a pagar | OPERACIONAL | — |
| JSONRETORNOCP | CLOB | Json de retorno do contas a pagar | OPERACIONAL | — |
| MOTIVONAOEFETIVACAOCP | VARCHAR2(200) | Descrição do motivo da não efetivação de pagamento do contas a pagar | OPERACIONAL | — |
| DTGERACAOTXTCP | DATE | Data de geração do arquivo remessa do contas a pagar | OPERACIONAL | — |
| NUMNOTASERVICO | VARCHAR2(60) | Número de Nota de Serviço | OPERACIONAL | — |
| BORDEROESCRITURAL | VARCHAR2(1) | Determina se o borderô é do tipo escritural | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Relacionamentos principais:**
  - Conta gerencial: `INNER JOIN PCCONTA C ON L.CODCONTA = C.CODCONTA`
  - Fornecedor: `INNER JOIN PCFORNEC F ON L.CODFORNEC = F.CODFORNEC`
- **Títulos em aberto vs. pagos:**
  - Em aberto: `L.DTPAGTO IS NULL AND L.VALOR > NVL(L.VPAGO, 0)`
  - Pagos / baixados: `L.DTPAGTO IS NOT NULL AND NVL(L.VPAGO, 0) > 0` (valor pago em `NVL(L.VPAGO, L.VALOR)`).
- **Datas:** `DTLANC` (lançamento), `DTEMISSAO` (emissão), `DTVENC` (vencimento) e `DTPAGTO` (pagamento). Use `NVL(NULLIF(L.NUMNOTA, 0), L.RECNUM)` como identificador de documento.

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
