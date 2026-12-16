# 📊 Tabela: PCMOVCRFOR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSCRFOR | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| TIPOVERBA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VALOR | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| HISTORICO1 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| HISTORICO2 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| HISTORICO3 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| HISTORICO4 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| NUMVERBA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMPEDIDO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| VLSALDO | NUMBER(16,2) | Sem descrição | OPERACIONAL | — |
| HORA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTCONCIL | DATE | Sem descrição | OPERACIONAL | — |
| CONCILIACAO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| DTESTORNO | DATE | Sem descrição | OPERACIONAL | — |
| NUMTRANSEST | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| VLSALDOCONCIL | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| SALDOTMP | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| CODBANCOBAIXA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODMOEDABAIXA | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| NUMLANC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENTDEVFORNEC | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Indica a rotina de lançamento. | OPERACIONAL | — |
| ROTINALANC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCCAN | NUMBER(8,0) | Indica o código do funcionário que cancelou. | OPERACIONAL | — |
| CODTIPOVERBA | NUMBER(10,0) | Indica o código do tipo de verba. | OPERACIONAL | — |
| ORIGEM | VARCHAR2(1) | Indica a origem do lançamento da verba. | OPERACIONAL | — |
| DTCOMPETENCIA | DATE | Data de competência da conciliação de baixa de verbas. | OPERACIONAL | — |
| DTPAGO | DATE | Gravar data de pagamento verba | OPERACIONAL | — |
| LANCAVULSO | VARCHAR2(1) | Lançamento avulso | OPERACIONAL | — |
| CODFORNECPRINC | NUMBER(6,0) | Indica o código principal no fornecedor | OPERACIONAL | — |
| EQUIPLANC | VARCHAR2(64) | Máquina de inclusão do registro | OPERACIONAL | — |
| FUNCLANC | VARCHAR2(30) | Usuário da rede inclusão do resgistro | OPERACIONAL | — |
| ROTINACAD | VARCHAR2(48) | Nome da rotina de inclusão | OPERACIONAL | — |
| NUMTRANSCRFORORIGEM | NUMBER(6,0) | Numero de transação do conta corrente origem | OPERACIONAL | — |
| DESCFINAVULSO | VARCHAR2(1) | Define se o lançamento avulso é de desconto financeiro | OPERACIONAL | — |
| BAIXADNI | VARCHAR2(1) | Identificador de baixa por DNI | OPERACIONAL | — |
| CODCONTAFUNDOMULTIFILIAL | NUMBER(10,0) | Campo para gravar o codigo da conta do fundo multifilial | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Campo para gravaro o código do comprador | OPERACIONAL | — |
| DATALOG | DATE | Campo para gravar data e hora da movimentação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
