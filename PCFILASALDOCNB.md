# 📊 Tabela: PCFILASALDOCNB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(20,0) | Chave tabela | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código filial | OPERACIONAL | — |
| CODPLANOCONTA | NUMBER(5,0) | Código plano de conta | OPERACIONAL | — |
| MES | NUMBER(2,0) | Mês do saldo | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano do saldo | OPERACIONAL | — |
| CODREDUZIDO_PC | VARCHAR2(12) | Código reduzido da conta | OPERACIONAL | — |
| CODCONTA_PC | VARCHAR2(40) | Código análitico da conta | OPERACIONAL | — |
| VALORDEBITO | NUMBER(22,2) | Valor debito | OPERACIONAL | — |
| VALORCREDITO | NUMBER(22,2) | Valor credito | OPERACIONAL | — |
| VLRDEBENCERRAMENTO | NUMBER(22,2) | Valor debito de encerramento | OPERACIONAL | — |
| VLRCREENCERRAMENTO | NUMBER(22,2) | Valor credito de encerramento | OPERACIONAL | — |
| VLRDEBCONCIL | NUMBER(22,2) | Valor debito conciliado | OPERACIONAL | — |
| VLRCRECONCIL | NUMBER(22,2) | Valor credito conciliado | OPERACIONAL | — |
| VLRDEBCONCILENCERRAMENTO | NUMBER(22,2) | Valor debito conciliado de encerramento | OPERACIONAL | — |
| VLRCRECONCILENCERRAMENTO | NUMBER(22,2) | Valor credito conciliado de encerramento | OPERACIONAL | — |
| EQUIPAMENTO | VARCHAR2(100) | Equipamento inclusão | OPERACIONAL | — |
| ROTINA | VARCHAR2(100) | Rotina inclusão | OPERACIONAL | — |
| USUARIO | VARCHAR2(100) | Usuario inclusão | OPERACIONAL | — |
| DATAHORA | DATE | Data hora inclusão | OPERACIONAL | — |
| CODPARCEIRO | NUMBER(10,0) | Código do parceiro | OPERACIONAL | — |
| TIPOPARCEIRO | VARCHAR2(1) | Define o tipo do parceiro, se é: fornecedor, RCA, cliente e etc | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
