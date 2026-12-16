# 📊 Tabela: PCMOVCR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANS | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| VALOR | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| HISTORICO | VARCHAR2(200) | Sem descrição | OPERACIONAL | — |
| NUMCARR | NUMBER(12,0) | Sem descrição | OPERACIONAL | — |
| VLSALDO | NUMBER(16,2) | Sem descrição | OPERACIONAL | — |
| HORA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTCONCIL | DATE | Sem descrição | OPERACIONAL | — |
| CONCILIACAO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODCONTADEB | NUMBER(12,0) | Descricao coluna CODCONTADEB | OPERACIONAL | — |
| CODCONTACRED | NUMBER(12,0) | Descricao coluna CODCONTACRED | OPERACIONAL | — |
| INDICE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTESTORNO | DATE | Sem descrição | OPERACIONAL | — |
| NUMTRANSEST | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| VLSALDOCONCIL | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| DTVENCTICKT | DATE | Sem descrição | OPERACIONAL | — |
| HISTORICO2 | VARCHAR2(200) | Sem descrição | OPERACIONAL | — |
| SALDOTMP | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| OPERACAO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| NUMCHEQUE | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| CODROTINALANC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| ESTORNO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODFUNCCONCIL | NUMBER(8,0) | Matrícula do funcionario que registrou a conciliacao do numerário. | OPERACIONAL | — |
| CODFUNCESTORNOCONCIL | NUMBER(8,0) | Matricula do funcionário que estornou a conciliação. | OPERACIONAL | — |
| NUMLANC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMCARREG | NUMBER(8,0) | Número do Carregamento, conforme informado na [631 - Lançamento de Depesas/Receitas]. | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Sem descrição | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMTRANSECF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Sem descrição | OPERACIONAL | — |
| NUMVALEECF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMCX | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DUPLICBAIXA | NUMBER(10,0) | Número da duplicata utilizada na baixa do lançamento. | OPERACIONAL | — |
| PRESTBAIXA | VARCHAR2(2) | Número da prestação da duplicata utilizada na baixa do lançamento. | OPERACIONAL | — |
| DTCOMPENSACAO | DATE | Data de compensação do lançamento, informada pelo usuário. Gravado na rotina 604. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |
| CODCRECLI | NUMBER(6,0) | Indica o crédito de cliente. | OPERACIONAL | — |
| VALORCAIXA | NUMBER(18,6) | Valor movimentação financeira títulos acertados rotina 403 onde a cobrança não seja baixa automática. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente associado ao DNI. | OPERACIONAL | — |
| CODFUNCDNICLI | NUMBER(8,0) | Código do funcionário responsável por associar o cliente ao deposito DNI. | OPERACIONAL | — |
| DTASSOCIADNICLI | DATE | Data em que foi realizada a associação entre o DNI e Cliente. | OPERACIONAL | — |
| NUMDOC | VARCHAR2(20) | Número de identificação DNI | OPERACIONAL | — |
| NUMSEQ | NUMBER(10,0) | Número sequencial de inserção na tabela PCMOVCR. | OPERACIONAL | — |
| DATACOMPLETA | DATE | Grava a data completa da movimentação. | OPERACIONAL | — |
| DTESTORNOLANC | DATE | Data de exclusão de movimentação de DNI | OPERACIONAL | — |
| NUMASSOCDNI | NUMBER(10,0) | Número de associação de DNI com titulos | OPERACIONAL | — |
| ROTINALANCAMENTO | VARCHAR2(100) | Rotina de lançamento do registro (alimentada por trigger) | OPERACIONAL | — |
| ROTINACONCILIACAO | VARCHAR2(100) | Rotina que fez a conciliação do registro (alimentada por trigger) | OPERACIONAL | — |
| ROTINACOMPENSACAO | VARCHAR2(100) | Rotina que fez a compensação do registro (alimentada por trigger) | OPERACIONAL | — |
| DTCOMPENSACAOANT | DATE | Data de compensação anterior do lançamento. | OPERACIONAL | — |
| COMPENSACAO | VARCHAR2(2) | Indicador do numerario quanto a estar ou não compensado. | OPERACIONAL | — |
| VLSALDOCOMP | NUMBER(14,2) | Valor do saldo compensado. | OPERACIONAL | — |
| CODFUNCCOMP | NUMBER(8,0) | Matrícula do funcionario que registrou a compensação do numerário. | OPERACIONAL | — |
| CODFUNCALTCOMP | NUMBER(8,0) | Matricula do funcionário que alterou a data de compensacao. | OPERACIONAL | — |
| CODPLANOCONTABIL | VARCHAR2(50) | Código do plano contábil: Código utilizado na rotina 632 para registrar a mesma informação na rotina 524. | OPERACIONAL | — |
| IDEXTRATOBANCARIO | NUMBER(20,0) | Relação com a Extrato Bancário(IDLANCAMENTO) | OPERACIONAL | — |
| CODFUNCCHECKOUT | NUMBER(8,0) | Código do funcionário do Caixa | OPERACIONAL | — |
| NUMCHECKOUT | NUMBER(8,0) | Número do Caixa | OPERACIONAL | — |
| DTEMISSAO | DATE | Data Emissao do Caixa | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
