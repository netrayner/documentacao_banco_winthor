# 📊 Tabela: PCCUPOMFISCALZ

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTEMISSAO | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMECF | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMSERIE | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| MODELO | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| NUMCUPOMINICIO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NUMCUPOMFIM | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NUMREDUCAOZ | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| GTINICIO | NUMBER(16,2) | Sem descrição | OPERACIONAL | — |
| GTFINAL | NUMBER(16,2) | Sem descrição | OPERACIONAL | — |
| NUMREINICIO | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| VLCONTABIL | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| NUMMAPA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Sem descrição | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Sem descrição | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Sem descrição | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| SITUACAONFP | VARCHAR2(10) | Indica a situação da NFP. | OPERACIONAL | — |
| PROTOCOLONFP | VARCHAR2(20) | Indica o numero do protocolo NFP. | OPERACIONAL | — |
| DTHORANFP | DATE | Indica a data e hora recebimento arquivo NFP. | OPERACIONAL | — |
| ARQUIVONFP | VARCHAR2(20) | Indica o nome do arquivo NFP. | OPERACIONAL | — |
| MODOENVIONFP | VARCHAR2(1) | Indica o modo de envio da redução para o SEFAZ - [P]Produção [V]Validação. | OPERACIONAL | — |
| NUMGNF | NUMBER(8,0) | Contador geral de operação não fiscal. | OPERACIONAL | — |
| NUMGRG | NUMBER(8,0) | Contador geral de relatório gerencial. | OPERACIONAL | — |
| NUMCDC | NUMBER(8,0) | Contador de comprovante de crédito ou débito. | OPERACIONAL | — |
| DTHORAEMISSAO | DATE | Data e hora da emissão. | OPERACIONAL | — |
| REENVIARNFP | VARCHAR2(1) | Reenviar NFP. | OPERACIONAL | — |
| OBSNFP | VARCHAR2(800) | OBS NFP. | OPERACIONAL | — |
| VLNFP | NUMBER(18,6) | Indica o valor do NFP | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(255) | Código Md-5 | OPERACIONAL | — |
| NUMCOO | NUMBER(8,0) | Número do COO | OPERACIONAL | — |
| VENDABRUTA | NUMBER(18,2) | VENDA BRUTA | OPERACIONAL | — |
| DIRETORIOGERACAO | VARCHAR2(400) | Diretório onde foi gerado o Arquivo | OPERACIONAL | — |
| NOMEARQUIVO | VARCHAR2(20) | Nome do arquivo gerado | OPERACIONAL | — |
| COORZ | NUMBER(10,0) | NUMERO DE COO DA REDUCAO Z | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | ROTINA QUE GRAVOU A INFORMACAO | OPERACIONAL | — |
| CONFERIDO | VARCHAR2(1) | Informar se a redução Z foi coferida ou não | OPERACIONAL | — |
| DESCISSQN | CHAR(1) | Indicador de desconto ISSQN PAF | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| HORAEMISSAO | VARCHAR2(20) | Hora de emissao redução Z | OPERACIONAL | — |
| NUMUSUARIOECF | NUMBER(4,0) | Numero de ordem do usuario do ecf | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do caixa | OPERACIONAL | — |
| NUMEROORDEMOPERACAO | NUMBER(8,0) | Número contador de operações da ecf | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
