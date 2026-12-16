# 📊 Tabela: PCGARANTIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMGARANTIA | NUMBER(10,0) | Número da garantia | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSITEM | NUMBER(10,0) | Chave estrangeira NUMTRANSITEM da PCMOV. | OPERACIONAL | — |
| DATALANC | DATE | Data de lançamento do registro. | OPERACIONAL | — |
| DATAENCERRAMENTO | DATE | Data de encerramento da garantia. | OPERACIONAL | — |
| CODCLI | NUMBER(10,0) | Cliente envolvido na garantia. | OPERACIONAL | — |
| CODPROD | NUMBER(10,0) | Produto envolvido na garantia. | OPERACIONAL | — |
| ACEITAGARANTIA | VARCHAR2(1) | Aceita Garantia | OPERACIONAL | — |
| STATUSANTERIOR | VARCHAR2(3) | Status Anterior | OPERACIONAL | — |
| STATUS | VARCHAR2(3) | Status | OPERACIONAL | — |
| AGUARDALAUDO | VARCHAR2(1) | Aguarda Laudo | OPERACIONAL | — |
| REPOSICAOIMEDIATA | VARCHAR2(1) | Reposição Imediata | OPERACIONAL | — |
| RESULTADOLAUDO | VARCHAR2(1) | Resultado Laudo | OPERACIONAL | — |
| PAGOUCLIENTE | VARCHAR2(1) | Status. S/N | OPERACIONAL | — |
| NUMREMESSA | NUMBER(10,0) | Número de remessa. | OPERACIONAL | — |
| NUMTRANSVENDAAOCLIENTE | NUMBER(10,0) | Número de transação de Venda ao cliente | OPERACIONAL | — |
| NUMTRANSENTDOCLIENTE | NUMBER(10,0) | Número de transação de entrada p/Garantia do cliente | OPERACIONAL | — |
| NUMTRANSVENDAFORNEC | NUMBER(10,0) | Número de transação de saída ao Fornecedor | OPERACIONAL | — |
| NUMTRANSENTDOFORNEC | NUMBER(10,0) | Número de transação de entrada ao Fornecedor | OPERACIONAL | — |
| NUMTRANSVENDAPAGGARANTIA | NUMBER(10,0) | Número de transação de saída para atender garantia ao cliente (1322 - Saída Simples remessa) | OPERACIONAL | — |
| NUMTRANSVENDAPRODDEFEITUOSO | NUMBER(10,0) | Número de transação de saída para devolver produto velho ou defeituoso ( 1322 - saída simples remessa) | OPERACIONAL | — |
| NUMSERIE | VARCHAR2(30) | Número de serie que identifica cada peça | OPERACIONAL | — |
| OBS | VARCHAR2(300) | Observações. | OPERACIONAL | — |
| CODFILIALDEV | VARCHAR2(2) | Código de Filial de Devolução | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor do Produto que Entrou no Processo de Garantia | OPERACIONAL | — |
| NUMBONUS | NUMBER(10,0) | Número do Bônus | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão da garantia. | OPERACIONAL | — |
| NUMCREDITO | NUMBER(10,0) | Número de crédito gerado pela peça nova | OPERACIONAL | — |
| RESULTADOLAUDOALTMANUAL | VARCHAR2(1) | Identifica se o Resultado do Laudo foi alterado manualmente | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código do Funcionário que fez a última edição no registro | OPERACIONAL | — |
| FORMAPGTO | VARCHAR2(1) | Forma de pagamento | OPERACIONAL | — |
| ROTINAPGTO | VARCHAR2(15) | Rotina que efetuou o pagamento | OPERACIONAL | — |
| ENVIARFORNEC | VARCHAR2(1) | Define se o item de garantia será enviado ou não ao fornecedor. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
