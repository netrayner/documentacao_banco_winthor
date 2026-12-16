# 📊 Tabela: PCLOGRCA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| DTBLOQUEIO | DATE | Sem descrição | OPERACIONAL | — |
| DTBLOQCOMIS | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODUSUR | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| ROTINA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| VLCORRENTE | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| VLLIMCRED | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| VLCORRENTEANT | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| VLLIMCREDANT | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| HISTORICO | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| POSICAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número Transentrada | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Indica o produto vendido. | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número de seqüência do item na venda. | OPERACIONAL | — |
| HISTORICO2 | VARCHAR2(300) | Indica o historico do motivo da alteração do saldo do RCA. | OPERACIONAL | — |
| VLDIFERENCA | NUMBER(14,6) | Percentual restante do RCA. | OPERACIONAL | — |
| VLRESERVA | NUMBER(18,6) | Valor da reserva. | OPERACIONAL | — |
| PERCSALDORESERVA | NUMBER(5,2) | Percentual saldo reserva. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| HISTORICOTRANSF | VARCHAR2(200) | Histórico da transferência, RCA que esta movimentando | OPERACIONAL | — |
| SEQLOGRCA | NUMBER(18,0) | Campo utlizado para gravar a ordem da inserção na tabela | OPERACIONAL | — |
| CODMXSMOV | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| NOMEMXSMOV | VARCHAR2(500) | Sem descrição | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Preço de Venda | OPERACIONAL | — |
| ST | NUMBER(18,6) | Valor da Substituição Tributária | OPERACIONAL | — |
| PBASERCA | NUMBER(18,6) | Preço da Base do RCA | OPERACIONAL | — |
| STPBASERCA | NUMBER(18,6) | ST do Preço da Base do RCA | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Preço de Tabela | OPERACIONAL | — |
| STPTABELA | NUMBER(18,6) | St do Preço de Tabela | OPERACIONAL | — |
| BONIFIC | VARCHAR2(1) | Bonificação | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade | OPERACIONAL | — |
| USADEBCREDRCABRIND | VARCHAR2(1) | Usa Débito Crédito RCA Brinde | OPERACIONAL | — |
| MOVIMENTACONTACORRENTERCA | VARCHAR2(1) | Movimenta Conta Corrente do RCA | OPERACIONAL | — |
| AUTORIZEDICAOITEMPEDMED | VARCHAR2(1) | Autoriza Ediçaõ do Item do Pedido | OPERACIONAL | — |
| MOTIVOAUTORIZEDICAOITEMPEDMED | VARCHAR2(200) | Motivo Autoriza Edição do Item do Pedido | OPERACIONAL | — |
| CODFUNCAUTORIZEDICAOITEMPEDMED | NUMBER(8,0) | Código do Funcionário que Autorizou a Edição do Item do Pedido | OPERACIONAL | — |
| CODPROMOCAOMED | NUMBER(9,0) | Código da Promoção | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Prestação | OPERACIONAL | — |
| PERCRATEIOLIQUIDEZMED | NUMBER(18,6) | Percentual de Rateio Liquidez | OPERACIONAL | — |
| PERCRATEIOCREDRCASUPERVISOR | NUMBER(12,2) | Percentual de Rateio do Crédito RCA/Supervisor | OPERACIONAL | — |
| NUMREGISTROMED | NUMBER(20,0) | Número de Registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
