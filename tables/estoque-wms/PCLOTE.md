# 📊 Tabela: PCLOTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTRESERV | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| DTULTMOVSAI | DATE | Sem descrição | OPERACIONAL | — |
| DTULTMOVENT | DATE | Sem descrição | OPERACIONAL | — |
| DTVALIDADE | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCRM | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DATAFABRICACAO | DATE | Sem descrição | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QTBLOQUEADA | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| NUMLOTEFAB | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| NUMLOTEFORNEC | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| FABRICANTE | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| OBS1 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| OBS2 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| UMIDADE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| IMPUREZA | VARCHAR2(1) | Pesquisa de Impurezas | OPERACIONAL | — |
| LAUDO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| IDENTIFICACAO | VARCHAR2(1) | Identificação da Análise | OPERACIONAL | — |
| LAUDOFAB | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ANALISE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMCERTIFICADO | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| DTLIBERACAO | DATE | Sem descrição | OPERACIONAL | — |
| OBSANALISE | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| CODFUNCCQ | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENTDEVCLI | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| OBSBLOQUEIOMANUAL | VARCHAR2(150) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| OBSBLOQUEIO | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| DTBLOQUEIO1 | DATE | Sem descrição | OPERACIONAL | — |
| DTBLOQUEIO2 | DATE | Sem descrição | OPERACIONAL | — |
| PERCTEOR | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| DTINSPVISUAL | DATE | Sem descrição | OPERACIONAL | — |
| QTINDENIZ | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| DTPREVLIB | DATE | Sem descrição | OPERACIONAL | — |
| FATORPUREZA | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| DTAREANALISE | DATE | Sem descrição | OPERACIONAL | — |
| CODBARRA | VARCHAR2(9) | Sem descrição | OPERACIONAL | — |
| NUMNOTAENT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| MOTIVOBLOQESTOQUE | VARCHAR2(80) | Indica o motivo do bloqueio do estoque por lote. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Indica a data de exclusão do lote. | OPERACIONAL | — |
| CODFUNCEXCLUSAO | NUMBER(6,0) | Código do funcionário que excluiu o lote. | OPERACIONAL | — |
| PRECOCOMPRA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| NUMNEGOCIACAO | NUMBER(12,0) | Sem descrição | OPERACIONAL | — |
| TXCONVERSAO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| DATACONCILIACAO | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCCONCILIACAO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| PAGTOANTECIPADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENTORIG | NUMBER(10,0) | Número da transação de entrada original, que será alimentado através da rotina de manutenção de lotes (1183). | OPERACIONAL | — |
| VLCALORICO | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| PROTEINA | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| LIPIDEO | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| UMIDADEANALISE | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| COL95 | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| SALMONELA | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| BOLORESLEVEDURAS | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| ESTFAUREAUS | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| MOFADO | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| TOTDEFEITO | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| PESQPATOGENOS | VARCHAR2(100) | Pesquisa de Patógenos | OPERACIONAL | — |
| ANALISEDESC | VARCHAR2(100) | Descontos de Análise | OPERACIONAL | — |
| VOLPESMED | VARCHAR2(100) | Volume / Peso e Medida | OPERACIONAL | — |
| PH | VARCHAR2(100) | Pesquisa de PH | OPERACIONAL | — |
| DENSIDADE | VARCHAR2(100) | Pesquisa de Densidade | OPERACIONAL | — |
| DOSEAMENTO | VARCHAR2(100) | Pesquisa de Doseamento | OPERACIONAL | — |
| CONTMICROBIANA | VARCHAR2(100) | Contaminação Microbiana | OPERACIONAL | — |
| AN_IDENTIFICACAO | VARCHAR2(100) | Pesquisa de Análise Identificação | OPERACIONAL | — |
| AN_IMPUREZA | VARCHAR2(100) | Pesquisa Análises de Impurezas | OPERACIONAL | — |
| FRIABILIDADE | VARCHAR2(100) | Pesquisa de Friabilidade | OPERACIONAL | — |
| DESINTEGRACAO | VARCHAR2(100) | Pesquisa de Desintegração | OPERACIONAL | — |
| DISSOLUCAO | VARCHAR2(100) | Pesquisa de Dissolução | OPERACIONAL | — |
| UNIFORMIDADE | VARCHAR2(100) | Pesquisa de Uniformidade | OPERACIONAL | — |
| PROXNUMSEQLOTE | NUMBER(4,0) | Indica o próximo número da sequencia de lotes. | OPERACIONAL | — |
| NUMREVISAO | NUMBER(6,4) | Indica o número da revisão. | OPERACIONAL | — |
| DTLAUDO | DATE | Indica a data do laudo de análise do lote. | OPERACIONAL | — |
| QTINDUSTRIA | NUMBER(20,6) | Estoque físico da industria no lote | OPERACIONAL | — |
| CAGREG | VARCHAR2(20) | Chave para rastreio de lote | OPERACIONAL | — |
| CODAGREGACAO | VARCHAR2(20) | Responsavel por armazenar o código de agregação | OPERACIONAL | — |
| IDENTIFICADOR | NUMBER(16,0) | NUMERO DO PEDIDO/ MOVIMENTACAO QUE MOVIMENTOU O LOTE | OPERACIONAL | — |
| QTEST | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTEST_AUX | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTCROSSDOCK | NUMBER(22,8) | Saldo Estoque em Crossdocking | OPERACIONAL | — |
| QTTEMPINDUSTRIA | NUMBER(22,8) | USO EXCLUSIVO DO INDUSTRIA! NÃO USAR | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração do registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
