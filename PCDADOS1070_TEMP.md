# 📊 Tabela: PCDADOS1070_TEMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| SEQMOV | NUMBER(18,0) | Sem descrição | OPERACIONAL | — |
| BASECUSTOCONT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOCONT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOULTENT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREALSEMST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VALORULTENT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| ESPECIE | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| CODCONT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| HORALANC | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| QTCONT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTENTRADA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTSAIDA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTSAIDA_DENTRO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTSAIDA_FORA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| HISTORICO | VARCHAR2(22) | Sem descrição | OPERACIONAL | — |
| PUNITCONT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VALORITEMNOTA_ENT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VALORITEMNOTA_SAID | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| ST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| STGUIA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| DTCANCEL | DATE | Sem descrição | OPERACIONAL | — |
| TIPODESCARGA | VARCHAR2(1) | Campo gravará TIPODESCARGA da PCNFENT. | OPERACIONAL | — |
| SITUACAOTRIBUTARIA | VARCHAR2(3) | Campo gravará SITTRIBUT da PCMOV. | OPERACIONAL | — |
| MINUTOLANC | VARCHAR2(2) | Campo gravará o minuto do lançamento do registro. Utilizado pela função Controle de produção | OPERACIONAL | — |
| CUSTOCONTANT | NUMBER(18,6) | Custo contábil anterior | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(50) | Rotina que gerou o lançamento na PCMOV | OPERACIONAL | — |
| DTMOVLOG | DATE | Data de gravação do registro no banco de dados | OPERACIONAL | — |
| ID | NUMBER | Sem descrição | OPERACIONAL | — |
| QTESTANT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| QTEST_HIST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOCONT_HIST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOFISCAL | NUMBER(18,6) | CUSTO FISCAL | OPERACIONAL | — |
| CUSTOULTENTCONT | NUMBER(18,6) | Custo da última entrada contábil | OPERACIONAL | — |
| CUSTOULTENTFISCAL | NUMBER(18,6) | CUSTO ULTIMA ENTRADA FISCAL | OPERACIONAL | — |
| NUMTRANSITEM | NUMBER(18,0) | Número do item relacionado a tabela PCMOV | OPERACIONAL | — |
| STATUS | VARCHAR2(2) | Status da movimentacao | OPERACIONAL | — |
| CUSTOULTENTFIN | NUMBER(18,6) | Custo Ultima Entrada Financeiro | OPERACIONAL | — |
| CUSTOULTENTSEMST | NUMBER(18,6) | Custo Ultima Entrada sem ST | OPERACIONAL | — |
| CUSTOULTENTFINSEMST | NUMBER(18,6) | Custo Ultima Entrada Financeiro sem ST | OPERACIONAL | — |
| CUSTOULTENTLIQ | NUMBER(18,6) | Custo Ultima Entrada Liquido | OPERACIONAL | — |
| CUSTOFINSEMST | NUMBER(18,6) | Custo Financeiro sem ST | OPERACIONAL | — |
| CUSTOREALLIQ | NUMBER(18,6) | Custo Real Liquido | OPERACIONAL | — |
| VLFRETEFOB_LIQ | NUMBER(18,6) | Valor frete fob liquido | OPERACIONAL | — |
| CUSTO_SEM_IPI_PIS_COFINS | NUMBER(18,6) | Custo sem ipi-pis-cofins | OPERACIONAL | — |
| ID_PCMOV | VARCHAR2(18) | Rowid pcmov | OPERACIONAL | — |
| ID_PCMOVCOMPLE | VARCHAR2(18) | Rowid pcmovcomple | OPERACIONAL | — |
| NUMTRANSORIGEM | NUMBER(10,0) | Numero transacao origem | OPERACIONAL | — |
| VLR_CRED_ICMS | NUMBER(18,6) | Valor credito icms | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Numero sequencia de itens | OPERACIONAL | — |
| VLR_ICMS_REAL | NUMBER(18,6) | Valor icms real | OPERACIONAL | — |
| VLR_CRED_COFINS | NUMBER(18,6) | Valor credito cofins | OPERACIONAL | — |
| VLR_CRED_PIS | NUMBER(18,6) | Valor credito pis | OPERACIONAL | — |
| NCM | VARCHAR2(15) | Nbm cadastro produto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
