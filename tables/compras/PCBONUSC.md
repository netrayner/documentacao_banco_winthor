# 📊 Tabela: PCBONUSC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMBONUS | NUMBER(10,0) | Descricao coluna NUMBONUS | CHAVE PRIMÁRIA (PK) | — |
| DATABONUS | DATE | Sem descrição | OPERACIONAL | — |
| QTNFS | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| VALORTOTAL | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| PESOTOTAL | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| DATARM | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCRM | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(240) | Sem descrição | OPERACIONAL | — |
| DTFECHAMENTO | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCBONUS | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCFECHA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| PLACA | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| TIPOSENHA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| HORA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| SENHA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| TIPOCARGA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PESO | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| CODFORNECTRANSP | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| OBS1 | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| OBS2 | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| TIPODESCARGA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLDESCARGA | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| DTDESCARGA | DATE | Sem descrição | OPERACIONAL | — |
| NUMVIASRECIBO | NUMBER(2,0) | Indica a quantidade de vias impressa. | OPERACIONAL | — |
| CALCDESCARGA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLDESCARGAP | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLDESCARGAV | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| TOTPESODESCARGA | NUMBER(14,4) | Sem descrição | OPERACIONAL | — |
| TOTVOLUMEDESCARGA | NUMBER(14,4) | Sem descrição | OPERACIONAL | — |
| DTCANCEL | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| MOTIVOCANCEL | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| OBS3 | VARCHAR2(150) | Sem descrição | OPERACIONAL | — |
| OBS4 | VARCHAR2(150) | Sem descrição | OPERACIONAL | — |
| OBS5 | VARCHAR2(150) | Sem descrição | OPERACIONAL | — |
| VLINFORMADO | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| BOX | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NOMEMOTORISTA | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| QTBLOQUEADALIBERADA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| EMITIDO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| MINUTOMONTAGEM | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| HORAMONTAGEM | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| PESOBALANCA1 | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| PESOBALANCA2 | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLADICIONAL | NUMBER(20,2) | Sem descrição | OPERACIONAL | — |
| CODBANCORECDESCARGA | NUMBER(4,0) | Indica o banco do calculo de descarga. | OPERACIONAL | — |
| VLDESCONTO | NUMBER(20,2) | Valor do desconto no recibo de descarga. | OPERACIONAL | — |
| NUMVIASBONUS | NUMBER(3,0) | Indica a quantidade de cópias emitidas do bonus. | OPERACIONAL | — |
| CODBANCORECREMONTE | NUMBER(4,0) | Indica o código do banco. | OPERACIONAL | — |
| NUMVIASRECIBOREMONTE | NUMBER(2,0) | Indica o número de vias de impressão. | OPERACIONAL | — |
| QTPALETESREMONTE | NUMBER(6,0) | Indica a quantidade de paletes. | OPERACIONAL | — |
| VLREMONTE | NUMBER(20,2) | Indica o valor do remonte. | OPERACIONAL | — |
| DATAFECHACOMPLETA | DATE | Indica a data fechamento. | OPERACIONAL | — |
| DTMONTAGEM | DATE | Indica a data de montagem do bônus. | OPERACIONAL | — |
| DTFECHAMENTOTOTAL | DATE | Indica a Data e hora de fechamento bonus. | OPERACIONAL | — |
| NUMTRANSENTLOTE | NUMBER(10,0) | NUMERO TRANSAÇÃO ENTRADA DE LOTE | OPERACIONAL | — |
| NUMTRANSVENDALOTE | NUMBER(10,0) | NUMERO TRANSAÇÃO DE VENDA DE LOTE | OPERACIONAL | — |
| TIPODOCMOTORISTA | VARCHAR2(3) | Tipo do documento do motorista | OPERACIONAL | — |
| NUMDOCMOTORISTA | VARCHAR2(15) | Numero do documento do motorista | OPERACIONAL | — |
| DTCHEGADAMOTORISTA | DATE | Data e hora de chegada do motorista | OPERACIONAL | — |
| ENDERECAMENTOPORPALETE | CHAR(1) | Informa se o bônus será endereçado palete a palete | OPERACIONAL | — |
| UTILIZOUPREENT | VARCHAR2(1) | Verifica se o bônus vai ser utilizando a pré-entrada ou nota fiscal normal | OPERACIONAL | — |
| DATACONF | DATE | Indica o início da conferência do recebimento | OPERACIONAL | — |
| USARF | VARCHAR2(1) | Validar se a conferência bonus e por RF. | OPERACIONAL | — |
| ESTBONIFIC | VARCHAR2(1) | Estoque bonificado | OPERACIONAL | — |
| LIBERAESTENTMERC | VARCHAR2(1) | Libera estoque na entrada de mercadoria | OPERACIONAL | — |
| LIBERAESTFECHBONUS | VARCHAR2(1) | Libera estoque bloq. no fechamento bônus. | OPERACIONAL | — |
| CODFUNCMONT6 | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTLANCRECEB | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCMONT5 | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCMONT4 | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCMONT3 | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCMONT2 | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCMONT1 | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTINTEGRACAO | DATE | Data de integração do bônus | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
