# 📊 Tabela: PCPEDICANCECF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| EXPORTADO | VARCHAR2(1) | Flag se a exportação ocorreu. | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCCX | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Sem descrição | OPERACIONAL | — |
| DTCANCELECF | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCCANCELECF | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| QT | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| ST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCOM | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERDESC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOCONT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTFALTA | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(16,0) | Sem descrição | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PORIGINAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCBASEREDSTFONTE | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCIPI | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCBASEREDST | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERFRETECMV | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| POSICAORETORNO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTCANCEL | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| PERCBASERED | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERCICM | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Sem descrição | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Sem descrição | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Totalizador ato cotepe | OPERACIONAL | — |
| TOTALIZADOR | VARCHAR2(7) | Sem descrição | OPERACIONAL | — |
| NUMCUPOM | NUMBER(10,0) | NUMERO DO CUPOM FISCAL | OPERACIONAL | — |
| NUMCCF | NUMBER(10,0) | NUMERO CONTADOR CUPOM FISCAL | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | ROTINA QUE GRAVOU A INFORMACAO | OPERACIONAL | — |
| CUPOMFECHADO | VARCHAR2(1) | Cancelamento de cupom fechado | OPERACIONAL | — |
| MOTIVOCANCELAMENTO | VARCHAR2(150) | Motivo do cancelamento | OPERACIONAL | — |
| DESCRICAOPAF | VARCHAR2(200) | Descrição do produto que apareceu na tela | OPERACIONAL | — |
| CANCMANUAL | VARCHAR2(1) | Indicador de cancelamento manual. | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | codigo ceste produto | OPERACIONAL | — |
| OFERTATERCEIROSPROCESSADA | VARCHAR2(1) | Indica se a oferta foi processada ou não pelo motor | OPERACIONAL | — |
| TIPOCANCEL | VARCHAR2(1) | Define se o cancelamento do item foi parcial ou total | OPERACIONAL | — |
| INDDEDUZDESONERACAO | NUMBER(1,0) | Identifica se houve ou não desoneração ( 0 -sem desoneração / 1 - com desoneração). | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
