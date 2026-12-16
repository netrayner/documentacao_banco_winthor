# 📊 Tabela: PCNFBASEPREENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ALIQUOTA | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| VLBASE | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| VLICMS | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODCONT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| VLBASENF | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLISENTAS | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| TIPOPREENT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Indica a data da exportação para o servidor intermediario. | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Indica a data de importação pelo servidor principal. | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Indica se foi exportado pelo servidor intermediario. | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Indica se foi importado pelo servidor principal. | OPERACIONAL | — |
| VLMEXIVA | NUMBER(12,2) | Valor de IVA informado para NFs de consumo/imobilizado (quando a NF não tem itens). | OPERACIONAL | — |
| GERAICMSLIVROFISCAL | VARCHAR2(1) | GERA ICMS NO LIVRO FISCAL | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
