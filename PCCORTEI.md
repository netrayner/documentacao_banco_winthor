# 📊 Tabela: PCCORTEI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QTSEPARADA | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| QTCORTADA | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFUNC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PVENDA | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| CODFUNCCONF | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCSEP | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| QTORIG | NUMBER(20,6) | Descricao coluna QTORIG | CHAVE PRIMÁRIA (PK) | — |
| QTFALTA | NUMBER(8,2) | Sem descrição | OPERACIONAL | — |
| MOTIVO | VARCHAR2(80) | Indica o motivo do corte. | OPERACIONAL | — |
| DTFINALCHECKOUT | DATE | Sem descrição | OPERACIONAL | — |
| HORA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Cliente do pedido onde foi lançado corte. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | RCA do pedido onde foi lançado corte. | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Indica a rotina que efetuou o processo de corte. | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Indica a condição de venda. | OPERACIONAL | — |
| CODEMITENTEPED | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | numero do lote | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número sequência | CHAVE PRIMÁRIA (PK) | — |
| TIPOCORTE | VARCHAR2(1) | Gravar o itpo do corte: "C" - Corte ou "D" - Depuração | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
