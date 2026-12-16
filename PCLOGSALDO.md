# 📊 Tabela: PCLOGSALDO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSALDO | NUMBER(20,0) | Chave tabela | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código filial | OPERACIONAL | — |
| CODPLANOCONTA | NUMBER(5,0) | Código plano conta | OPERACIONAL | — |
| MES | NUMBER(2,0) | Mês | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano | OPERACIONAL | — |
| CODREDUZIDO_PC | VARCHAR2(12) | Código reduzido da conta | OPERACIONAL | — |
| VALORDEBITO | NUMBER(22,2) | Valor debito | OPERACIONAL | — |
| VALORCREDITO | NUMBER(22,2) | Valor crédito | OPERACIONAL | — |
| VLRDEBENCERRAMENTO | NUMBER(22,2) | Valor debito encerramento | OPERACIONAL | — |
| VLRCREENCERRAMENTO | NUMBER(22,2) | Valor crédito encerramento | OPERACIONAL | — |
| LOTEIMPORTACAO | NUMBER(10,0) | Lote importação | OPERACIONAL | — |
| VLRDEBCONCIL | NUMBER(22,2) | Valor debito conciliação | OPERACIONAL | — |
| VLRCRECONCIL | NUMBER(22,2) | Valor credito conciliação | OPERACIONAL | — |
| VLRDEBCONCILENCERRAMENTO | NUMBER(22,2) | Valor debito conciliação encerramento | OPERACIONAL | — |
| VLRCRECONCILENCERRAMENTO | NUMBER(22,2) | Valor credito conciliação encerramento | OPERACIONAL | — |
| CODCONFEXERCICIO | NUMBER(8,0) | Código configuração exercício | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(100) | Programa alteração | OPERACIONAL | — |
| EQUIPAMENTO | VARCHAR2(100) | Equipamento alteração | OPERACIONAL | — |
| USUARIO | VARCHAR2(100) | Usuario alteração | OPERACIONAL | — |
| DATALOG | DATE | Data alteração | OPERACIONAL | — |
| TIPO_OPERACAO | VARCHAR2(5) | Tipo operação | OPERACIONAL | — |
| USUARIOWINTHOR | VARCHAR2(100) | Usuario alteração Winthor | OPERACIONAL | — |
| CODFILIAL_NOVO | VARCHAR2(2) | Novo código de filial | OPERACIONAL | — |
| CODPLANOCONTA_NOVO | NUMBER(5,0) | Novo plano de conta | OPERACIONAL | — |
| MES_NOVO | NUMBER(2,0) | Novo mês | OPERACIONAL | — |
| ANO_NOVO | NUMBER(4,0) | Novo ano | OPERACIONAL | — |
| CODREDUZIDO_PC_NOVO | VARCHAR2(12) | Novo código reduzido | OPERACIONAL | — |
| VALORDEBITO_NOVO | NUMBER(22,2) | Novo valor de débito | OPERACIONAL | — |
| VALORCREDITO_NOVO | NUMBER(22,2) | Novo valor de credito | OPERACIONAL | — |
| VLRDEBENCERRAMENTO_NOVO | NUMBER(22,2) | Novo valor de débito do encerramento | OPERACIONAL | — |
| VLRCREENCERRAMENTO_NOVO | NUMBER(22,2) | Novo valor de credito do encerramento | OPERACIONAL | — |
| LOTEIMPORTACAO_NOVO | NUMBER(10,0) | Novo lote de importação | OPERACIONAL | — |
| VLRDEBCONCIL_NOVO | NUMBER(22,2) | Novo valor de débito conciliado | OPERACIONAL | — |
| VLRCRECONCIL_NOVO | NUMBER(22,2) | Novo valor de credito conciliado | OPERACIONAL | — |
| VLRDEBCONCILENCERRAMENTO_NOVO | NUMBER(22,2) | Novo valor de débito conciliado do encerramento. | OPERACIONAL | — |
| VLRCRECONCILENCERRAMENTO_NOVO | NUMBER(22,2) | Novo valor de crédito conciliado do encerramento | OPERACIONAL | — |
| CODCONFEXERCICIO_NOVO | NUMBER(8,0) | Novo código de conferência do exercício | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
