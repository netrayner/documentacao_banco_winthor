# 📊 Tabela: PCMOVENDPENDLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data da geração do log | OPERACIONAL | — |
| NUMTRANSWMS | NUMBER(10,0) | Número de transação do WMS | OPERACIONAL | — |
| NUMOS | NUMBER(10,0) | Número da OS | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CODENDERECOORIG | NUMBER(10,0) | Endereço de origem da movimentação | OPERACIONAL | — |
| CODENDERECO | NUMBER(10,0) | Endereço da movimentação | OPERACIONAL | — |
| QTORIG_ANT | NUMBER(20,8) | Quantidade original anterior | OPERACIONAL | — |
| QTORIG | NUMBER(20,8) | Quantidade original da movimentação | OPERACIONAL | — |
| QT_ANT | NUMBER(20,8) | Quantidade anterior da movimentação | OPERACIONAL | — |
| QT | NUMBER(20,8) | Quantidade da movimentação | OPERACIONAL | — |
| QTSEPARADA_ANT | NUMBER(20,8) | Quantidade separada anterior | OPERACIONAL | — |
| QTSEPARADA | NUMBER(20,8) | Quantidade separada | OPERACIONAL | — |
| QTCONFERIDA_ANT | NUMBER(20,8) | Quantidade conferida anterior | OPERACIONAL | — |
| QTCONFERIDA | NUMBER(20,8) | Quantidade conferida | OPERACIONAL | — |
| QTPECASORIG_ANT | NUMBER(14,6) | Quantidade anterior de peças originais | OPERACIONAL | — |
| QTPECASORIG | NUMBER(14,6) | Quantidade de peças originais | OPERACIONAL | — |
| QTPECAS_ANT | NUMBER(20,8) | Quantidade de peças anterior | OPERACIONAL | — |
| QTPECAS | NUMBER(20,8) | Quantidade de peças | OPERACIONAL | — |
| QTCXORIG_ANT | NUMBER(14,6) | Quantidade anterior de caixas original | OPERACIONAL | — |
| QTCXORIG | NUMBER(14,6) | Quantidade de caixas originais | OPERACIONAL | — |
| QTCX_ANT | NUMBER(14,6) | Quantidade de caixas anterior | OPERACIONAL | — |
| QTCX | NUMBER(14,6) | Quantidade de caixas | OPERACIONAL | — |
| QTCANCEL_ANT | NUMBER(16,6) | Quantidade cancelada anterior | OPERACIONAL | — |
| QTCANCEL | NUMBER(16,6) | Quantidade cancelada | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade | OPERACIONAL | — |
| DTESTORNO | DATE | Data de estorno | OPERACIONAL | — |
| CODFUNCESTORNO | NUMBER(8,0) | Usuário que estornou a movimentação | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote | OPERACIONAL | — |
| POSICAO | VARCHAR2(1) | Posição da OS | OPERACIONAL | — |
| CODFUNCCONF | NUMBER(8,0) | Usuário que conferiu a OS | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Filial da movimentação | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Transação de venda da movimentação | OPERACIONAL | — |
| CODFUNCOS | NUMBER(8,0) | Usuário de execução da OS | OPERACIONAL | — |
| NUMSEQENTREGA | NUMBER(20,0) | Sequência de entrega da carga | OPERACIONAL | — |
| NUMSEQMONTAGEM | NUMBER(4,0) | Sequência de montagem da carga | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Transação de entrada da movimentação | OPERACIONAL | — |
| CODDISTRIBUICAO | CHAR(4) | Modelo de distribuição | OPERACIONAL | — |
| ACAO | CHAR(1) | Ação executada | OPERACIONAL | — |
| MAQUINA | VARCHAR2(80) | Máquina da ação | OPERACIONAL | — |
| USUARIO | VARCHAR2(80) | Usuário de rede | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(80) | Programa da alteração | OPERACIONAL | — |
| VERSAO | VARCHAR2(80) | Versão do aplicativo | OPERACIONAL | — |
| TIPO | VARCHAR2(2) | Tipo do documento | OPERACIONAL | — |
| NUMVIAS | NUMBER(2,0) | Número de vias de impressão | OPERACIONAL | — |
| DATAAUTORI | DATE | Data e hora de autorização | OPERACIONAL | — |
| CODFUNCAUTORI | NUMBER(8,0) | Código do funcionario que autorizou | OPERACIONAL | — |
| NUMVIASETIQUETA | NUMBER(2,0) | Número de vias de impressão | OPERACIONAL | — |
| CODENDERECO_ANT | NUMBER(8,0) | Código do endereço antes de ser alterado | OPERACIONAL | — |
| UMA | NUMBER(14,0) | Código UMA da OS | OPERACIONAL | — |
| DTVALIDADE_ANT | DATE | Data de Validade | OPERACIONAL | — |
| POSICAO_ANT | VARCHAR2(1) | Posição da OS | OPERACIONAL | — |
| NUMOS_ANT | NUMBER(10,0) | Numero da OS | OPERACIONAL | — |
| NUMVOL | NUMBER(4,0) | Volume da OS | OPERACIONAL | — |
| NUMVOL_ANT | NUMBER(4,0) | Volume da OS | OPERACIONAL | — |
| DTFIMSEPARACAO | DATE | Final da Separação | OPERACIONAL | — |
| DTFIMSEPARACAO_ANT | DATE | Final da Separação | OPERACIONAL | — |
| DTFIMCONFERENCIA | DATE | Final da Conferencia | OPERACIONAL | — |
| DTFIMCONFERENCIA_ANT | DATE | Final da separação | OPERACIONAL | — |
| CODFUNCOS_ANT | NUMBER(8,0) | Codigo do Funcionario | OPERACIONAL | — |
| DTESTORNO_ANT | DATE | Data de Estorno | OPERACIONAL | — |
| CODIGOUMA | NUMBER(14,0) | Unidade de Armazenagem | OPERACIONAL | — |
| CODIGOUMA_ANT | NUMBER(14,0) | Unidade de Armazenagem | OPERACIONAL | — |
| CODENDERECOORIG_ANT | NUMBER(8,0) | Endereço de origem | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Carregamento | OPERACIONAL | — |
| NUMCAR_ANT | NUMBER(8,0) | Carregamento | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Numero do pedido | OPERACIONAL | — |
| NUMPED_ANT | NUMBER(10,0) | Numero do Pedido | OPERACIONAL | — |
| NUMBONUS | NUMBER(10,0) | Numero do Bônus | OPERACIONAL | — |
| NUMBONUS_ANT | NUMBER(6,0) | Numero do bônus | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
