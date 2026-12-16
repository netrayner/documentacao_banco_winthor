# 📊 Tabela: PCRAZAOCLI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSEQ | NUMBER(12,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| HISTORICO | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(12,0) | Sem descrição | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| VALOR | NUMBER(18,2) | Sem descrição | OPERACIONAL | — |
| VLDEBITO | NUMBER(18,2) | Sem descrição | OPERACIONAL | — |
| VLCREDITO | NUMBER(18,2) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| TIPOLANC | VARCHAR2(1) | Tipo de lançamento: Nota Fiscal, Título de Crédito ou Devolução | OPERACIONAL | — |
| NUMTRANSVENDANF | NUMBER(10,0) | Número de Transação de Venda da Nota Fiscal | OPERACIONAL | — |
| VLPISDIF | NUMBER(18,2) | Valor total do PIS referente nota de saída para órgão público. (PROCESSO DIFERIMENTO DE PIS/COFINS) | OPERACIONAL | — |
| VLCOFINSDIF | NUMBER(18,2) | Valor total da COFINS referente nota de saída para órgão público. (PROCESSO DIFERIMENTO DE PIS/COFINS) | OPERACIONAL | — |
| VLCREDPISDIF | NUMBER(18,2) | Valor total do PIS referente nota de entrada vinculada a nota de saída para órgão público pelo PEPS (Rotina 1074). (PROCESSO DIFERIMENTO DE PIS/COFINS) | OPERACIONAL | — |
| VLCREDCOFINSDIF | NUMBER(18,2) | Valor total da COFINS referente nota de entrada vinculada a nota de saída para órgão público pelo PEPS (Rotina 1074). (PROCESSO DIFERIMENTO DE PIS/COFINS) | OPERACIONAL | — |
| FORMAAPURACAO | VARCHAR2(1) | Forma de apuração dos lançamentos (P - Pagamento / B - Baixa / C - Compensação) | OPERACIONAL | — |
| DATAGERACAO | DATE | Data em que os lançamentos foram gerados na tabela | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
