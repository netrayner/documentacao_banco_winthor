# 📊 Tabela: PCCUPOMFISCALX

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(3,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMECF | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| SITTRIBUT | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| EXPORTADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Sem descrição | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Sem descrição | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Sem descrição | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VALORMOVECF | NUMBER(14,2) | Valor para operações não-fiscais. | OPERACIONAL | — |
| NUMSERIE | VARCHAR2(30) | Indica o número de série do equipamento | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(255) | Código Md-5 | OPERACIONAL | — |
| POSICAO | VARCHAR2(7) | Posição aliquota | OPERACIONAL | — |
| NUMREDUCAOZ | NUMBER(6,0) | Número da redução | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | ROTINA QUE GRAVOU A INFORMACAO | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do caixa | OPERACIONAL | — |
| NUMEROORDEMOPERACAO | NUMBER(8,0) | Número contador de operações da ecf | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
