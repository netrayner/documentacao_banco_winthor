# 📊 Tabela: PCPRESTECF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| EXPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PRESTECF | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCCHECKOUT | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMCHECKOUT | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DUPLIC | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| VALOR | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| DTVENC | DATE | Sem descrição | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| DTEMISSAO | DATE | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DTVENCORIG | DATE | Sem descrição | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| BOLETO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMBANCO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMAGENCIA | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| NUMCHEQUE | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODBARRA | VARCHAR2(44) | Sem descrição | OPERACIONAL | — |
| VALORORIG | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| CODCOBORIG | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| VLTXBOLETO | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMCONTACORRENTE | NUMBER(11,0) | Sem descrição | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NSUTEF | VARCHAR2(128) | Sem descrição | OPERACIONAL | — |
| NUMECF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODADMCARTAO | VARCHAR2(6) | Código da administradora que efetuou a transação. | OPERACIONAL | — |
| PRESTTEF | NUMBER(2,0) | Número da parcela original. | OPERACIONAL | — |
| PARCELAMENTOTEF | VARCHAR2(1) | Indica se os títulos foram gravados de acordo com o parcelamento da transação TEF. | OPERACIONAL | — |
| CODAUTORIZACAOTEF | NUMBER(20,0) | Campo para armazenar o código de autorização da venda TEF. | OPERACIONAL | — |
| TIPOOPERACAOTEF | VARCHAR2(4) | Tipo de Operação de Cartão Tef. | OPERACIONAL | — |
| CODBANDEIRATEF | VARCHAR2(5) | Código da Bandeira do Cartão Tef. | OPERACIONAL | — |
| DTBAIXA | DATE | Indica a data da baixa do titulo. | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data em que a exportação do BD local ocorreu. | OPERACIONAL | — |
| NUMCCF | NUMBER(8,0) | Indica o número do CCF. | OPERACIONAL | — |
| LINHADIG | VARCHAR2(65) | Tarja magnética do cheque. | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(255) | Código MD-5 | OPERACIONAL | — |
| NUMGNF | NUMBER(10,0) | Geral de operação não fiscal | OPERACIONAL | — |
| CARTAOCRM | VARCHAR2(19) | Número cartão CRM | OPERACIONAL | — |
| CODPAGTONFCE | NUMBER(2,0) | Código da Forma de Pagamento. | OPERACIONAL | — |
| COMPENSACAOBCO | NUMBER(3,0) | Cod. Compensação do banco | OPERACIONAL | — |
| CGCCPFCH | VARCHAR2(18) | CGC ou CPF do cheque | OPERACIONAL | — |
| DVAGENCIA | NUMBER(1,0) | Digito Verificador Agencia | OPERACIONAL | — |
| DVCHEQUE | NUMBER(1,0) | Digito Verificador Cheque | OPERACIONAL | — |
| DVCONTA | NUMBER(1,0) | Digito Verificador Conta | OPERACIONAL | — |
| CODCRED | NUMBER(10,0) | Código do Crédito utilizado no pagamento | OPERACIONAL | — |
| NUMCARTAOCRM | VARCHAR2(19) | Número do cartão CRM | OPERACIONAL | — |
| NSUHOST | VARCHAR2(15) | Número do NSUHOST transação de cartão | OPERACIONAL | — |
| NUMFECHAMENTOMOVCX | NUMBER(10,0) | Numero do fechamento da movimentacao | OPERACIONAL | — |
| DTMOVIMENTOCX | DATE | Data da movimentacao do caixa. | OPERACIONAL | — |
| CODAUTORICREDTEF | VARCHAR2(15) | Código de autorização TEF | OPERACIONAL | — |
| NUMSERIESAT | VARCHAR2(13) | Número de série equipamento SAT | OPERACIONAL | — |
| CORRESPONDENTE | VARCHAR2(2) | Identifica de que forma fei realizada a transação de cartão TEF ou POS | OPERACIONAL | — |
| CNPJCREDENCCARTAO | VARCHAR2(18) | CNPJ da operadora de cartão | OPERACIONAL | — |
| VALORCONTRAVALE | NUMBER(10,2) | Valor contra-vale. | OPERACIONAL | — |
| CODIGOCONTRAVALE | NUMBER(10,0) | Código do crédito gerado como contra-vale | OPERACIONAL | — |
| NUMPROTOCOLOCHQ | VARCHAR2(50) | Numero protocolo da consulta Cheque | OPERACIONAL | — |
| IDRESPFISCAL | NUMBER(10,0) | Código do ID da resposta fiscal gerada | OPERACIONAL | — |
| BANDEIRACARTAO | NUMBER(3,0) | Bandeira cartão de crédito | OPERACIONAL | — |
| CODCOBSEFAZ | VARCHAR2(4) | Código da cobrança SEFAZ | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| TIPODOC | VARCHAR2(1) | Tipo de documento fiscal | OPERACIONAL | — |
| VALORCOMTROCO | NUMBER(10,2) | Valor referente ao total da venda somado ao valor do troco. | OPERACIONAL | — |
| TIPOCORBAN | VARCHAR2(4) | Layout correspondente bancário | OPERACIONAL | — |
| SOMATXBOLETO | VARCHAR2(1) | Indica se irá cobrar taxa pela emissão do boleto | OPERACIONAL | — |
| CODUSUR2 | NUMBER(4,0) | Codigo do usuário | OPERACIONAL | — |
| NUMGIFTCARD | NUMBER(25,0) | Número do cartão giftcard. | OPERACIONAL | — |
| PROCESSADORTRANSPAGDIGITAL | VARCHAR2(50) | ID de processamento da transação | OPERACIONAL | — |
| NUMTRANSPAGDIGITAL | VARCHAR2(50) | Número identificador da transação | OPERACIONAL | — |
| NSUPAGDIGITAL | VARCHAR2(50) | NSU transação | OPERACIONAL | — |
| CARTEIRADIGITAL | VARCHAR2(1) | Carteira Digital | OPERACIONAL | — |
| NOMECARTEIRADIGITAL | VARCHAR2(50) | Nome da Carteira Digital | OPERACIONAL | — |
| HUBNUMCAIXAPADRAO | NUMBER(4,0) | Caixa padrão para Pagamento Digital | OPERACIONAL | — |
| CODAUTTEF | VARCHAR2(15) | Código de autorização TEF | OPERACIONAL | — |
| CODINSTDOACAOTEF | NUMBER(6,0) | Código da Instituição de Caridade, rotina 2070, para doação de troco via TEF | OPERACIONAL | — |
| VLDOACAOINSTAJUDATEF | NUMBER(16,3) | Valor da doação troco TEF para a Instituição de Ajuda | OPERACIONAL | — |
| CNPJPAG | VARCHAR2(14) | CNPJ Pagador | OPERACIONAL | — |
| UFPAG | VARCHAR2(2) | UF Pagador\t | OPERACIONAL | — |
| CNPJRECEB | VARCHAR2(14) | CNPJ Recebedor | OPERACIONAL | — |
| IDTERMPAG | VARCHAR2(40) | ID terminal de pagamento | OPERACIONAL | — |
| CODAUTORIZACAOTEF1 | VARCHAR2(20) | Mesmo conteúdo da CODAUTORIZACAOTEF, só que do tipo VARCHAR, para guardar retornos de cód. autorização alfanumérica | OPERACIONAL | — |
| DTPAG | DATE | Data de pagamento do titulo | OPERACIONAL | — |
| VPAGO | NUMBER(10,2) | Valor de pagamento do titulo | OPERACIONAL | — |
| DTEMISSAOORIG | DATE | Sem descrição | OPERACIONAL | — |
| DTCXMOT | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
