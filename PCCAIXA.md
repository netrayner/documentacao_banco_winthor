# 📊 Tabela: PCCAIXA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCAIXA | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| POSICAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODFUNCCX | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTINICIO | DATE | Sem descrição | OPERACIONAL | — |
| DTFIM | DATE | Sem descrição | OPERACIONAL | — |
| TIPOIMPRESSORA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| PORTAIMPRESSORA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| PORTALEITOR | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| VERSAOIMPRESSORA | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| PERMITEABRIRGAVETA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| GAVETAACOPLADA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TIPOTEF | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| PORTALEITORCH | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| VALIDACH | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMOPCX | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| TIPOIMPRESSORACHEQUE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VERSAOIMPRESSORACHEQUE | VARCHAR2(5) | Sem descrição | OPERACIONAL | — |
| PORTAIMPRESSORACHEQUE | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| NUMCUPOMABERTO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMCUPOMFECHADO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DIRATUALIZACAO | VARCHAR2(200) | Sem descrição | OPERACIONAL | — |
| DEGUSTACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TIPOTECLADO | VARCHAR2(5) | Sem descrição | OPERACIONAL | — |
| TIPOBALANCA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| SALTARLINHATEF | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| MSGCUPOMFISCAL | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| ADMISSAO | DATE | Sem descrição | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| MODELO | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| ATUALIZACESTABASICA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ATUALIZAPLANO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ATUALIZAFORMAPG | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ATUALIZAEMPREGADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ATUALIZALAYOUT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ATUALIZASETOR | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ATUALIZATRIBUTACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ATUALIZACLIENTE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ATUALIZACLIENTEDTINI | DATE | Sem descrição | OPERACIONAL | — |
| ATUALIZACLIENTEDTFIM | DATE | Sem descrição | OPERACIONAL | — |
| ATUALIZACFO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ATUALIZAPRODUTO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ATUALIZAPRODUTODTINI | DATE | Sem descrição | OPERACIONAL | — |
| ATUALIZAPRODUTODTFIM | DATE | Sem descrição | OPERACIONAL | — |
| ATUALIZAPRECOEMBALAGEM | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ATUALIZAPRECOEMBALAGEMDTINI | DATE | Sem descrição | OPERACIONAL | — |
| ATUALIZAPRECOEMBALAGEMDTFIM | DATE | Sem descrição | OPERACIONAL | — |
| ATUALIZAPRECOREGIAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ATUALIZAPRECOREGIAODTINI | DATE | Sem descrição | OPERACIONAL | — |
| ATUALIZAPRECOREGIAODTFIM | DATE | Sem descrição | OPERACIONAL | — |
| IPSERVIDORSITEF | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| CODEMPRESASITEF | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| TERMINALSITEF | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| ATUALIZAPCCOMISSAOPLPAG | VARCHAR2(1) | Atualizar comissão progressimo por plano. | OPERACIONAL | — |
| ATUALIZAPCCOMISSAOUSUR | VARCHAR2(1) | Atualizar comissão progressimo por RCA. | OPERACIONAL | — |
| ITENSCARGAGERAL | VARCHAR2(200) | Itens da carga geral para carga dos dados do caixa. | OPERACIONAL | — |
| DTPROXCARGAGERAL | DATE | Indica a data da proxima carga geral dos dados no caixa. | OPERACIONAL | — |
| DTULTCARGAGERAL | DATE | Indica a data da ultima carga geral dos dados no caixa. | OPERACIONAL | — |
| ITENSCARGAPARCIAL | VARCHAR2(200) | Indica os itens da carga parcial para carga dos dados do caixa. | OPERACIONAL | — |
| DTPROXCARGAPARCIAL | DATE | Indica a data da proxima carga parcial dos dados no caixa. | OPERACIONAL | — |
| DATAINIPARC | DATE | Indica a data inicio da carga parcial. | OPERACIONAL | — |
| DTULTCARGAPARCIAL | DATE | Indica a data da ultima carga parcial dos dados no caixa. | OPERACIONAL | — |
| DATAFIMPARC | DATE | Indica a data final da carga parcial. | OPERACIONAL | — |
| CODPRODPARC | NUMBER(6,0) | Indica o código produto parcial. | OPERACIONAL | — |
| CODCLIPARC | NUMBER(6,0) | Indica o código cliente parcial. | OPERACIONAL | — |
| USAINDICEECF | VARCHAR2(1) | Indica se utiliza indice no ECF. | OPERACIONAL | — |
| BITSPORSEGUNDOLEITOR | VARCHAR2(10) | Indica a velocidade do envio. | OPERACIONAL | — |
| BITSDEDADOSLEITOR | VARCHAR2(10) | Indica a velocidade dos dados. | OPERACIONAL | — |
| PARIDADELEITOR | VARCHAR2(10) | Indica a paridade do leitor. | OPERACIONAL | — |
| RESPSITEFTECLADO | VARCHAR2(1) | Indica o retorno da transação TEF. | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Indica o código do banco/caixa checkout. | OPERACIONAL | — |
| USASUFIXOLEITOR | VARCHAR2(1) | Indica se gravação do uso de sufixo. | OPERACIONAL | — |
| ATUALIZAPRECOFIMVENDA | VARCHAR2(1) | Indica se utiliza a carga parcial no fim da venda. | OPERACIONAL | — |
| CONFIRMAR_CARGA | VARCHAR2(1) | Confirmar geração de carga geral. | OPERACIONAL | — |
| NUMUSUARIOECF | NUMBER(4,0) | Indica o número do usuário da ECF. | OPERACIONAL | — |
| VERFIRMWARE | VARCHAR2(15) | Indica a versão do firmware. | OPERACIONAL | — |
| CODNACIONALECF | VARCHAR2(6) | Indica o código nacional do ECF. | OPERACIONAL | — |
| DTSWBASICO | DATE | Indica a data do software básico. | OPERACIONAL | — |
| DTREINICIOOP | DATE | Indica a data de reinício da operação. | OPERACIONAL | — |
| DTSWUSUARIO | DATE | Indica a data de cadastro do usuário. | OPERACIONAL | — |
| MODELOECF | VARCHAR2(40) | Modelo de Impressora para NFP. | OPERACIONAL | — |
| DTPROXATULIZACAO | NUMBER(4,0) | Indica a data da proxima atualização. | OPERACIONAL | — |
| SOLICITARCAVENDA | VARCHAR2(1) | Solicitar RCA Venda | OPERACIONAL | — |
| POSSUIGUILHOTINA | VARCHAR2(1) | Utilização de guilhotina pela impressora | OPERACIONAL | — |
| TIPOCAIXA | VARCHAR2(1) | Tipo de caixa | OPERACIONAL | — |
| TIPODECAIXA | VARCHAR2(15) | Tipo de caixa | OPERACIONAL | — |
| PROXNUMNFCE | NUMBER(10,0) | Numerador do próximo número de NFCe. | OPERACIONAL | — |
| PROXNUMFECHAMENTOMOVCX | NUMBER(10,0) | NUMERO DE MOVIMENTO DO OPERADOR | OPERACIONAL | — |
| PROXNUMNFCEHOMOLOGACAO | NUMBER(10,0) | Próximo número NFCe homologação | OPERACIONAL | — |
| PROXNUMPEDAUX | NUMBER(10,0) | Próx. Número de pedido auxiliar. | OPERACIONAL | — |
| TIPODOCFISCAL | VARCHAR2(20) | Tipo de documento Fiscal | OPERACIONAL | — |
| NUMSAT | NUMBER(4,0) | Número do cadastro de SAT | OPERACIONAL | — |
| TIPOOPERACAO | VARCHAR2(1) | Tipo de uso SAT | OPERACIONAL | — |
| PROXNUMDOCSAT | NUMBER(10,0) | Próximo num. Doc. SAT | OPERACIONAL | — |
| ENDERECOFTP | VARCHAR2(200) | Endereço FTP | OPERACIONAL | — |
| PORTA | VARCHAR2(10) | Porta para equipamento SAT | OPERACIONAL | — |
| ENDERECOUPLOAD | VARCHAR2(200) | Endereço de Upload | OPERACIONAL | — |
| ENDERECODOWNLOAD | VARCHAR2(200) | Endereço de Download | OPERACIONAL | — |
| USUARIOFTP | VARCHAR2(200) | Usuário FTP | OPERACIONAL | — |
| SENHAFTP | VARCHAR2(50) | Senha FTP | OPERACIONAL | — |
| MFADICIONAL | VARCHAR2(1) | MF Adicional do ECF | OPERACIONAL | — |
| NUMEROUSUARIO | VARCHAR2(4) | Número usuário do ECF | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | Última rotina que alterou a tabela | OPERACIONAL | — |
| TIPOECF | VARCHAR2(10) | Tipo do ECF | OPERACIONAL | — |
| NUMSERIEPLACAMAE | VARCHAR2(50) | Numero de serie da placa mão da maquina do caixa | OPERACIONAL | — |
| NOMEMAQUINA | VARCHAR2(50) | Nome Maquina utilizada no caixa | OPERACIONAL | — |
| PROXNUMMOVIMENTOPDV | NUMBER(10,0) | NUMERO DE MOVIMENTO DO DPV | OPERACIONAL | — |
| PROXNUMDOCMFE | NUMBER(10,0) | Numero sequencia documento Mfe | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| PROXIMONUMPEDECF | NUMBER(10,0) | Sequencial de numero do pedido do caixa | OPERACIONAL | — |
| IMPCHEQUEHANDSHAKE | VARCHAR2(15) | Controle fluxo impressora cheque | OPERACIONAL | — |
| IMPCHEQUEVELOCIDADE | NUMBER(10,0) | Velocidade de comunicação impressora cheque | OPERACIONAL | — |
| NUMCAIXAFISCALCONTIGENCIA | NUMBER(4,0) | Valor utilizado para definir o número de série das NFC-e emitidas em contingência | OPERACIONAL | — |
| ENDERECOMAC | VARCHAR2(100) | Endereco MAC da Maquina utilizada no caixa | OPERACIONAL | — |
| MODELO_LEITOR | VARCHAR2(30) | Modelo do leitor | OPERACIONAL | — |
| CODEMPRESAREDE | VARCHAR2(10) | Codigo de Cadastro da Filial com a adiquirente Rede. | OPERACIONAL | — |
| IPSERVIDORGATECASH | VARCHAR2(20) | IP do servidor Gatecash | OPERACIONAL | — |
| NOMEPDV | VARCHAR2(50) | Nome do PDV | OPERACIONAL | — |
| HASHLICENCAPDV | VARCHAR2(250) | Assinatura hash da licença do pdv | OPERACIONAL | — |
| STATUSSEFAZ | VARCHAR2(3) | Status da Sefaz | OPERACIONAL | — |
| ASSINATURACAIXA | VARCHAR2(255) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
