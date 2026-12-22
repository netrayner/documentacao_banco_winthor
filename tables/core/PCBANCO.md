# 📊 Tabela: PCBANCO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBANCO | NUMBER(4,0) | Código Banco — O código da filial passa a ser obrigatório. Caso, o caixa/banco, for utilizado por todas as filiais deverá informar o código 99 | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(30) | Nome Banco — Nome do banco | OPERACIONAL | — |
| NUMBANCO | NUMBER(4,0) | Número Banco — Informar o Número do Banco | OPERACIONAL | — |
| AGENCIA | VARCHAR2(6) | Agência / DV | OPERACIONAL | — |
| CONTA | VARCHAR2(15) | Descricao coluna CONTA | OPERACIONAL | — |
| PROXNUMCH | NUMBER(6,0) | Próximo Nº cheque | OPERACIONAL | — |
| CODCONTABIL | NUMBER(12,0) | Descricao coluna CODCONTABIL | OPERACIONAL | — |
| PROXNUMREMESSA | NUMBER(7,0) | Próx.Núm.Remessa — Ajuda para o campo | OPERACIONAL | — |
| TIPOCXBCO | VARCHAR2(1) | Tipo Banco — Informar o Tipo do Banco/Caixa | OPERACIONAL | — |
| PROXNOSSONUMBCO | NUMBER(15,0) | Próx.Nosso Núm.BCO — Ajuda para o campo | OPERACIONAL | — |
| NUMCARTEIRA | VARCHAR2(2) | Núm.Carteira — Ajuda para o campo | OPERACIONAL | — |
| NUMCONVENIO | NUMBER(10,0) | Núm.Convênio — Ajuda para o campo | OPERACIONAL | — |
| FLUXOCX | VARCHAR2(1) | Exibir no fluxo de caixa | OPERACIONAL | — |
| CONTAPAGMAGNETICO | VARCHAR2(10) | Conta Pagamento Mag. — Ajuda para o campo | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código Filial — O código da filial passa a ser obrigatório. Caso, o caixa/banco, for utilizado por todas as filiais deverá informar o código 99 | OPERACIONAL | — |
| NUMCARTEIRA3 | VARCHAR2(3) | Núm.Carteira 3 — Ajuda para o campo | OPERACIONAL | — |
| PROXNUMCUSTODIA | NUMBER(6,0) | Próx.Núm.Custódia — Ajuda para o campo | OPERACIONAL | — |
| FAIXAINI | NUMBER(15,0) | Faixa Inicial — Ajuda para o campo | OPERACIONAL | — |
| FAIXAFIM | NUMBER(15,0) | Faixa Final — Ajuda para o campo | OPERACIONAL | — |
| TIPOCOB | VARCHAR2(2) | Tipo Cobrança — Ajuda para o campo | OPERACIONAL | — |
| VARIACAO | NUMBER(3,0) | Variação — Ajuda para o campo | OPERACIONAL | — |
| NOMERTM | VARCHAR2(4) | Nome RTM — Ajuda para o campo | OPERACIONAL | — |
| AGENCIAENTREGA | VARCHAR2(6) | Agencia Entrega — Ajuda para o campo | OPERACIONAL | — |
| NUMCONVENIOCUSTODIA | NUMBER(10,0) | Núm.Convênio Custódia — Ajuda para o campo | OPERACIONAL | — |
| PROXNUMPAGTO | NUMBER(10,0) | Próx.Núm.Pagto. — Ajuda para o campo | OPERACIONAL | — |
| NUMSEQCUSTODIA | NUMBER(5,0) | Núm.Seq.Custódia — Ajuda para o campo | OPERACIONAL | — |
| CODCLIENTENOBANCO | VARCHAR2(20) | Cód.Cliente Banco — Ajuda para o campo | OPERACIONAL | — |
| CODCONTABILDNI | NUMBER(12,0) | Descricao coluna CODCONTABILDNI | OPERACIONAL | — |
| CODCONTABILCOBS | NUMBER(12,0) | Descricao coluna CODCONTABILCOBS | OPERACIONAL | — |
| CODCONTABILCHDV | NUMBER(12,0) | Descricao coluna CODCONTABILCHDV | OPERACIONAL | — |
| GERARBOLETO | VARCHAR2(1) | Gerar Boleto — Ajuda para o campo | OPERACIONAL | — |
| AGENCIACORRESPONDENTE | VARCHAR2(10) | Agencia Correspondente — Ajuda para o campo | OPERACIONAL | — |
| NUMCOLSVENDOR | NUMBER(6,0) | Nº de colunas remessa vendor | OPERACIONAL | — |
| NUMDIASPROTESTO | VARCHAR2(2) | Núm.Dias Protesto — Ajuda para o campo | OPERACIONAL | — |
| NOSSONUMBCOPREIMPR | NUMBER(30,0) | Nosso Núm.BCO Pre-Imp — Ajuda para o campo | OPERACIONAL | — |
| ANOREMESSA | NUMBER(4,0) | Campo para controle do ano de envio de remessa, utilizado. | OPERACIONAL | — |
| BAIXATITULONAOACERTADO | VARCHAR2(1) | Indica se baixará, via cobrança magnética, título ainda não acertado. | OPERACIONAL | — |
| BAIXAJUROSMENORCM | VARCHAR2(1) | Indica que baixará, via cobrança magnética, título pago com juros a menor. | OPERACIONAL | — |
| NAOBAIXAJUROSMENORCM | VARCHAR2(1) | Indica que não baixará, via cobrança magnética, título pago com juros a menor. | OPERACIONAL | — |
| BAIXATITULOSDESCFINCM | VARCHAR2(1) | Indica que baixará, via cobrança magnética, título pago com desconto. | OPERACIONAL | — |
| VLTARIFABANCARIA | NUMBER(8,2) | Valor da tarifa bancária individual do banco. | OPERACIONAL | — |
| USATARIFABANCARIAPORBANCO | VARCHAR2(1) | [S] = Indica que o valor da tarifa bancária é individual para cada banco, parametrizado na rotina 524. [N] = Indica que o valor da tarifa bancário é único, parametrizado na rotina 132. | OPERACIONAL | — |
| CODCEDENTE | VARCHAR2(20) | Código do Cedente na emissão do Boleto Bancário. \|Campo do tipo caracter, de tamanho 20. | OPERACIONAL | — |
| NUMCODLAYOUTCUSTODIA | NUMBER(5,0) | Indica o código do layout da custódia usado pelo banco. | OPERACIONAL | — |
| CGCREMESSA | VARCHAR2(14) | Indica o CGC do cliente usado na remessa ao banco. | OPERACIONAL | — |
| PROXNOSSONUMBCOECF | NUMBER(10,0) | Numerador de nosso número de banco usado para as vendas ECF (PCAUX2075) na emissão de boleto bancário se usado servidor intermediário. | OPERACIONAL | — |
| INCDUPJUROSDESD | VARCHAR2(1) | Parâmetro utilizada para o processo de não geração de títulos para o valor do juros pagos pelo cliente a menor. | OPERACIONAL | — |
| VALORGERAJUROS | NUMBER(6,2) | Determinar o valor máximo do juros que não será cobrado do cliente, quando o parâmetro INCDUPJUROSDESD ="S". | OPERACIONAL | — |
| NOMEPREFREMESSA | VARCHAR2(10) | Prefixo do arquivo remessa. | OPERACIONAL | — |
| GERARCRECEBERCARTORIO | VARCHAR2(1) | Indica que gera contas a receber de custas cartório. | OPERACIONAL | — |
| QTHORASMAXFECHACX | NUMBER(6,0) | Indica a quantidade máxima de horas para fechamento de caixa. | OPERACIONAL | — |
| UTILIZAFECHAMENTOCAIXA | VARCHAR2(1) | Indica se utiliza fechamento de caixa. | OPERACIONAL | — |
| PERCMULTA | NUMBER(5,2) | Indica o percentual de multa a ser cobrado para operações de boletos agrupados. | OPERACIONAL | — |
| USABANCOSEC | VARCHAR2(1) | Campo utilizado para informar se a filial utiliza ou não banco secundário. | OPERACIONAL | — |
| CODBANCOSEC | NUMBER(4,0) | Campo utilizado para informar o banco secundário para impressão de boletas. | OPERACIONAL | — |
| ACEITAPGTOMENOR | VARCHAR2(1) | Indica se será aceito pagamento a menor. | OPERACIONAL | — |
| GERARCREDCLIPAGMAIOR | VARCHAR2(1) | Indica se gera credito cliente. | OPERACIONAL | — |
| BAIXARSEMINFORMARFILIAL | VARCHAR2(1) | Indica se para cobrança não registrada será possível baixar sem informar código da filial. | OPERACIONAL | — |
| ACEITADEPOSITOVERBAFORNEC | VARCHAR2(1) | Indica se aceita deposito verba de fornecedor. | OPERACIONAL | — |
| POSICAO | VARCHAR2(2) | Indica banco aberto ou fechado para o caixa. | OPERACIONAL | — |
| VAREJO | VARCHAR2(1) | Indica se este banco é para o varejo ou não. | OPERACIONAL | — |
| CODFUNCCAIXA | NUMBER(6,0) | Indica o código funcionário caixa aberto. | OPERACIONAL | — |
| DTABERTURA | DATE | Indica a data abertura do caixa. | OPERACIONAL | — |
| VALORMINENVIOPROT | NUMBER(6,2) | Indica o valor mínimo do título para envio à protesto. | OPERACIONAL | — |
| NUMCONVENIOCEF | VARCHAR2(20) | Indica o número do convênio para os clientes que utilizam o banco CEF - 240. | OPERACIONAL | — |
| BLOQCREDCLIBAIXA | VARCHAR2(1) | Bloquear os créditos gerados pela rotina 1502. | OPERACIONAL | — |
| CODCONTDESPBC | NUMBER(10,0) | Código de conta para lançamento de despesa bancária. | OPERACIONAL | — |
| CODLAYOUTCM | NUMBER(8,0) | Código layout para utilização na rotina 1521. | OPERACIONAL | — |
| CODBACEN | VARCHAR2(20) | Código da instituição bancária. | OPERACIONAL | — |
| GERARRECEITAPAGMAIOR | VARCHAR2(1) | Código da instituição bancária. | OPERACIONAL | — |
| DESCTARBANC | VARCHAR2(1) | Desconsiderar a tarifa bancária para baixa de títulos pagos até o vencimento | OPERACIONAL | — |
| BAIXATITCOMDIFVALORES | VARCHAR2(1) | Baixa títulos com diferenção de valores entre o arquivo e a PCPREST. | OPERACIONAL | — |
| VLRMAXBAIXATITPAGAR | NUMBER(14,2) | Valor máximo para pagamento de contas a pagar. | OPERACIONAL | — |
| GERADOISDVBANCOSAFRACORRESP | VARCHAR2(1) | Gera 2 DVs para o Banco Safra. | OPERACIONAL | — |
| CODEVENTOINTFOLHADEB | VARCHAR2(6) | Código evento integração folha crédito | OPERACIONAL | — |
| CODEVENTOINTFOLHACRED | VARCHAR2(6) | Código evento integração folha débito | OPERACIONAL | — |
| TIPOVALORPAGOBANRISUL | NUMBER(1,0) | Tipo da composição do valor pago para o Banrisul. | OPERACIONAL | — |
| GERAXMLNFE | VARCHAR2(1) | Gerar xml nfe. | OPERACIONAL | — |
| GERARCNAB444 | VARCHAR2(1) | Gerar aquivo remessa com 444 posições | OPERACIONAL | — |
| UTILIZABAIXACC | VARCHAR2(1) | Se utiliza baixa de cartão ou não. | OPERACIONAL | — |
| PERCDESCONTODIA | NUMBER(6,2) | Percentual de desconto por dia de adiantamento de pagamento. | OPERACIONAL | — |
| NUMCONVENIOPAGTO | VARCHAR2(20) | Núm.Convênio Pgto — Ajuda para o campo | OPERACIONAL | — |
| BANCORETORNO | NUMBER(4,0) | Banco de retorno | OPERACIONAL | — |
| NAOBAIXAAPOSVENCSEMVALORMULTA | VARCHAR2(1) | Não permitir baixa de título após o vencimento sem valor de multa | OPERACIONAL | — |
| CODLAYOUTCPREM | NUMBER | Código layout cobrança remessa | CHAVE ESTRANGEIRA (FK) | [PCLAYOUTCOB](../outros/PCLAYOUTCOB.md) |
| CODLAYOUTCPRET | NUMBER | Código layout cobrança retorno | CHAVE ESTRANGEIRA (FK) | [PCLAYOUTCOB](../outros/PCLAYOUTCOB.md) |
| GERARNOSSONUMEROBASA7DIGITOS | VARCHAR2(1) | Gerar nosso número Banco Basa 7 dígitos | OPERACIONAL | — |
| NUMDIASBAIXATITULO | NUMBER(3,0) | Quantidade de dias para baixa de título (utilizado somente pelo banco 104) | OPERACIONAL | — |
| NOSSONUMBCO17DIGCOBCEFSIGCBREG | VARCHAR2(1) | Nosso numero banco com 17 digitos para cobrança CEF SIGC registrada | OPERACIONAL | — |
| SOMADESPVPAGO | VARCHAR2(1) | Somar despesas de cobrança ao valor pago | OPERACIONAL | — |
| VALIDACODBANCOCM | VARCHAR2(1) | Validar o código do banco na baixa dos títulos na rotina 1502 | OPERACIONAL | — |
| BAIXATITDESCONSIDERANDODESC | VARCHAR2(1) | Desconsiderar desconto quando o título for pago integralmente | OPERACIONAL | — |
| VLRMAXIMODOC | NUMBER(18,6) | Valor Máximo para transação entre bancos | OPERACIONAL | — |
| CODLAYOUTCODBARRA | NUMBER(10,0) | Código do Layout de boleto. | CHAVE ESTRANGEIRA (FK) | [PCLAYOUTBOLETO](../financeiro/PCLAYOUTBOLETO.md) |
| CODLAYOUTRETORNOCR | NUMBER(10,0) | Codigo do layout de geração do Arquivo de Retorno da Rotina 1531 e 1532 | OPERACIONAL | — |
| CONSIDERADESPCOBBANC | VARCHAR2(1) | Considerar despesa de cobrança bancária do arquivo de retorno no valor devido do título | OPERACIONAL | — |
| CODPLANOCONTABIL | VARCHAR2(50) | Código de plano de contas contábeis | OPERACIONAL | — |
| EXTENSAOARQREMESSA | VARCHAR2(10) | Extensão do arquivo de remessa gerado | OPERACIONAL | — |
| CODCOBCESSAOACEITA | VARCHAR2(4) | Código da cobrança cessão de crédito a terceiros | OPERACIONAL | — |
| TXANOCESSAO | NUMBER(20,8) | Taxa por ano cessão de crédito | OPERACIONAL | — |
| CODLAYOUT600REM | NUMBER(4,0) | Código layout cobrança remessa CNAB 600 | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| USATARIFABANCARIABANCOBOLEPIX | VARCHAR2(1) | Define se a tarifa do boleto híbrido será específica por banco (S) ou geral (N). | OPERACIONAL | — |
| VLTARIFABANCARIABOLEPIX | NUMBER(8,2) | Valor da tarifa para todos os bancos, se não for por banco. | OPERACIONAL | — |
| BAIXAMULTAMENORCM | VARCHAR2(1) | Indica que baixará, via cobrança magnética, título pago com multa a menor. | OPERACIONAL | — |
| TRUNCACASACALCJURODIA | VARCHAR2(1) | Trunca em duas casas o cálculo dos juros diário | OPERACIONAL | — |
| NUMOPERACAO | NUMBER(7,0) | Número da operação, usado no código de barras do banco ASA. | OPERACIONAL | — |
| CODCREDENCIAL | NUMBER(4,0) | Código da credencial de acesso a API do banco | CHAVE ESTRANGEIRA (FK) | [PCCREDENCIAL](../financeiro/PCCREDENCIAL.md) |
| CAMINHOARQUIVOREMESSA | VARCHAR2(1000) | Caminho para gravação do arquivo txt de pagamentos que não são integrados por API | OPERACIONAL | — |
| BAIXACARTORIOSEMJUROSOUMULTA | VARCHAR2(1) | Permite baixa no cartório sem juros ou multa | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
