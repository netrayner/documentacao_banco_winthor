# 📊 Tabela: PCRETCONCILIACAOMAISNEG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CONCILIACAOID | NUMBER(10,0) | Identificação da Conciliação | CHAVE PRIMÁRIA (PK) | — |
| DTPROCESSAMENTO | TIMESTAMP(6) | Data e hora de processamento da Conciliação | OPERACIONAL | — |
| LANCAMENTOID | VARCHAR2(200) | Identificador do lançamento | OPERACIONAL | — |
| TIPO | VARCHAR2(10) | Tipo de Lançamento | OPERACIONAL | — |
| TIPOEVENTO | VARCHAR2(10) | Tipo de evento | OPERACIONAL | — |
| DTLANCAMENTO | TIMESTAMP(6) | Data da transação | OPERACIONAL | — |
| VLLANCAMENTO | NUMBER(12,2) | Valor líquido da transação | OPERACIONAL | — |
| DTEVENTO | TIMESTAMP(6) | Data da nota | OPERACIONAL | — |
| CNPJCLIENTE | VARCHAR2(20) | CNPJ do cliente | OPERACIONAL | — |
| CNPJPARCEIRO | VARCHAR2(20) | CNPJ do Parceiro | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota\t | OPERACIONAL | — |
| CODIGOTRANSACAOAPROVACAONF | VARCHAR2(20) | Código de transação gerado na aprovação NF pela Supplier | OPERACIONAL | — |
| VLTOTALTRANSACAO | NUMBER(12,2) | Valor Total da Nota | OPERACIONAL | — |
| NUMTOTPARCELAS | VARCHAR2(2) | Número total da parcela | OPERACIONAL | — |
| PRESTAPI | VARCHAR2(2) | Número da parcela do API | OPERACIONAL | — |
| VLTOTPARCELA | NUMBER(12,2) | Valor total da parcela | OPERACIONAL | — |
| DTVENCORIG | TIMESTAMP(6) | Vencimento original da parcela | OPERACIONAL | — |
| VLTAXA | NUMBER(10,2) | Valor da taxa / deduções | OPERACIONAL | — |
| VLTRANSACAO | NUMBER(12,2) | Valor Bruto da Transação | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numtransvenda | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Informa se o titulo da conciliação consta baixado ou não | OPERACIONAL | — |
| MOTIVO | CLOB | Descrição do motivo da não conciliação | OPERACIONAL | — |
| TENTATIVAPROCESSAMENTO | NUMBER(6,0) | Quantidade de tentativas para processar a conciliação do título | OPERACIONAL | — |
| DTULTALTER | TIMESTAMP(6) | Data e hora da atualização | OPERACIONAL | — |
| VLPROVISAO | NUMBER(12,2) | Valor bruto provisão | OPERACIONAL | — |
| VLTAXAPROVISAO | NUMBER(10,2) | Valor Taxa provisão | OPERACIONAL | — |
| VLPROVISAOLIQ | NUMBER(12,2) | Valor Liquido Provisão | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
