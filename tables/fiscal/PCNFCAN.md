# 📊 Tabela: PCNFCAN

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCEMITE | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DATAEMISSAO | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCCANC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DATACANC | DATE | Sem descrição | OPERACIONAL | — |
| VLTOTAL | NUMBER(18,3) | Indica a condição de venda. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| MOTIVO | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| NUMPEDCOMPRA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(120) | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMPEDRCA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Indica a condição de venda. | OPERACIONAL | — |
| TOTPESO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| TOTVOLUME | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| NUMORCAFILIAL | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMORCA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| EXPORTADOSERVINT | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTEXPORTACAOSERVINT | DATE | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDAECF | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| IMPORTADOSERVPRINC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTIMPORTACAOSERVPRINC | DATE | Sem descrição | OPERACIONAL | — |
| HORACANC | DATE | Indica a hora do cancelamento. | OPERACIONAL | — |
| NUMPEDCLI | VARCHAR2(15) | Indica o número pedido de importação. | OPERACIONAL | — |
| INTEGRACAOWMS | VARCHAR2(1) | Identificação de cancelamento de pedido de venda | OPERACIONAL | — |
| DTEXPORTACAOWMS | DATE | Data  e hora de exportação | OPERACIONAL | — |
| NUMPEDAGRUP | NUMBER(10,0) | Número do Pedido Agrupado | OPERACIONAL | — |
| DTDENEGADA | DATE | Data denegada | OPERACIONAL | — |
| HORADENEGADA | DATE | Data e Hora denegada | OPERACIONAL | — |
| POSICAOANTCANCEL | VARCHAR2(2) | Posição do pedido antes do cancelamento | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Indica o código do SUPERVISOR | OPERACIONAL | — |
| DTABERTURAPEDPALM | DATE | Indica a Data de Abertura do Pedido no Palm | OPERACIONAL | — |
| EMAILENVIADO | VARCHAR2(1) | EMAIL ENVIADO | OPERACIONAL | — |
| TIPOFV | VARCHAR2(2) | Tipo de Força de Vendas | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Código da Promoção Medicamento | OPERACIONAL | — |
| SERVICO_WTA | VARCHAR2(48) | Indica a versão do serviço do WTA que inseriu aquele registro | OPERACIONAL | — |
| ORIGEMINTEGRACAO | VARCHAR2(50) | Campo destinado a informar a origem da integração, em caso de pedidos oriundos de integrações feitas com o WinThor. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
