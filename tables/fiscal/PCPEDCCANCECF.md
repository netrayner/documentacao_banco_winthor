# 📊 Tabela: PCPEDCCANCECF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| EXPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCCX | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| DTCANCELECF | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCCANCELECF | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMCUPOM | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| SERIEECF | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| PERCVENDA | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| CODEMITENTE | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PRAZO1 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO2 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO3 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO4 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO5 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO6 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO7 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO8 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO9 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO10 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO11 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZO12 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PRAZOMEDIO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DTENTREGA | DATE | Sem descrição | OPERACIONAL | — |
| VLATEND | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| VLTABELA | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| VLTOTAL | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| VLDESCONTO | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREP | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| VLCUSTOCONT | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| TOTPESO | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| TOTVOLUME | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| NUMITENS | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| HORA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| NUMVIASMAPASEP | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DTFAT | DATE | Sem descrição | OPERACIONAL | — |
| HORAFAT | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOFAT | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| POSICAORETORNO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTCANCEL | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Sem descrição | OPERACIONAL | — |
| POSICAOPEDIDO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMECF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Sem descrição | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Sem descrição | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CUPOMFECHADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TIPOCANCEL | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMCCF | NUMBER(8,0) | Número do CCF. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(255) | Gravar as observações de cancelamento de cupom fiscal | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | ROTINA QUE GRAVOU A INFORMACAO | OPERACIONAL | — |
| DOCEMISSAO | VARCHAR2(2) | Tipo de documento de emissão da venda. | OPERACIONAL | — |
| NUMFECHAMENTOMOVCX | NUMBER(10,0) | Numero de fechamento | OPERACIONAL | — |
| DTMOVIMENTOCX | DATE | Data de fechamento | OPERACIONAL | — |
| CHAVESAT | VARCHAR2(400) | Chave de acesso do cancelamento | OPERACIONAL | — |
| QRCODESAT | VARCHAR2(4000) | Código Consulta do cancelamento | OPERACIONAL | — |
| MOTIVOCANCELAMENTO | VARCHAR2(150) | Motivo do cancelamento | OPERACIONAL | — |
| NOTADUPLIQUESVC | VARCHAR2(1) | Identificação de nota em duplicação SVC. | OPERACIONAL | — |
| VLACRESRODAPE | NUMBER(18,6) | Valor de acrescimo no rodape do cupom | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| OFERTATERCEIROSPROCESSADA | VARCHAR2(1) | Indica se a oferta foi processada ou não pelo motor | OPERACIONAL | — |
| NUMEXTCANC | NUMBER(10,0) | Observação adicionada a pagamento de ficha/mesa | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(256) | Sem descrição | OPERACIONAL | — |
| CARTAOCRM | VARCHAR2(19) | Sem descrição | OPERACIONAL | — |
| AMBIENTENFCE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
