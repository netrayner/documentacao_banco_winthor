# 📊 Tabela: PCLOGPKG_ESTOQUE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTGERACAO | DATE | Data e hora da criação do registro de LOG | OPERACIONAL | — |
| IDENTIFICADOR | VARCHAR2(15) | Número identificador do registro que originou a alteração no estoque | OPERACIONAL | — |
| INFORMACOES | VARCHAR2(2000) | Campo destindo a informações da função. Exemplo: O nome da função, parâmetro que não tenham campo específico, etc. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| TIPO_MOVIMENTACAO | VARCHAR2(15) | Identifica se a movimentação é referente ao processo de filial retira, virtual ou retira e virtual juntas | OPERACIONAL | — |
| MOVESTGERENCIAL | VARCHAR2(1) | É para movimentar estoque gerencial | OPERACIONAL | — |
| MOVESTCONTABIL | VARCHAR2(1) | É para movimentar estoque contábil | OPERACIONAL | — |
| POSICAO_ANTERIOR | VARCHAR2(2) | Posição do pedido anteriormente a chamada da função. | OPERACIONAL | — |
| QTDE_ANTERIOR | NUMBER(20,6) | Quantidade do item anteriormente a chamada da função. | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(80) | Nome do prorama que chamou a função | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número de sequencia de inserção do item | OPERACIONAL | — |
| TIPO_OPERACAO | VARCHAR2(4) | Tipo da operação que o programa está tentando fazer através da função. Mais utilizado nas funções de reserva de estoque | OPERACIONAL | — |
| APENAS_QTEST_QTESTGER | VARCHAR2(2) | Identifica se na chamada da função foi solicitado para alterar apenas os estoques gerenciais e contábeis | OPERACIONAL | — |
| CANCELAMENTO | VARCHAR2(2) | Identifica se na chamada da função foi informado que a operação é de cancelamento. | OPERACIONAL | — |
| MSG_RETORNO | VARCHAR2(4000) | Mensagem de retorno da função. | OPERACIONAL | — |
| QTESTGERANT | NUMBER(22,8) | QUANTIDADE GERENCIAL ANTERIOR | OPERACIONAL | — |
| QTESTGER | NUMBER(22,8) | QUANTIDADE GERENCIAL | OPERACIONAL | — |
| QTESTANT | NUMBER(22,8) | QUANTIDADE CONTABIL ANTERIOR | OPERACIONAL | — |
| QTEST | NUMBER(22,8) | QUANTIDADE CONTABIL | OPERACIONAL | — |
| QTRESERVANT | NUMBER(22,8) | QUANTIDADE RESERVADA ANTERIOR | OPERACIONAL | — |
| QTRESERV | NUMBER(22,8) | QUANTIDADE RESERVADA | OPERACIONAL | — |
| QTBLOQUEADAANT | NUMBER(22,8) | QUANTIDADE BLOQUEADA ANTERIOR | OPERACIONAL | — |
| QTBLOQUEADA | NUMBER(22,8) | QUANTIDADE BLOQUEADA | OPERACIONAL | — |
| QTINDENIZANT | NUMBER(22,8) | QUANTIDADE INDENIZADA ANTERIOR | OPERACIONAL | — |
| QTINDENIZ | NUMBER(22,8) | QUANTIDADE INDENIZADA | OPERACIONAL | — |
| QTPENDENTEANT | NUMBER(22,8) | QUANTIDADE PENDENTE ANTERIOR | OPERACIONAL | — |
| QTPENDENTE | NUMBER(22,8) | QUANTIDADE PENDENTE | OPERACIONAL | — |
| QTFRENTELOJAANT | NUMBER(22,8) | QUANTIDADE FRENTE LOJA ANTERIOR | OPERACIONAL | — |
| QTFRENTELOJA | NUMBER(22,6) | QUANTIDADE FRENTE LOJA | OPERACIONAL | — |
| QTTRANSITO | NUMBER(22,8) | QUANTIDADE EM TRANSITO | OPERACIONAL | — |
| QTTRANSITOANT | NUMBER(22,8) | QUANTIDADE EM TRANSITO ANTERIOR | OPERACIONAL | — |
| QTTRANSITOTV13 | NUMBER(22,8) | QUANTIDADE TV13 | OPERACIONAL | — |
| QTTRANSITOTV13ANT | NUMBER(22,8) | QUANTIDADE TV13 ANTERIOR | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote utilizado como parâmetro | OPERACIONAL | — |
| SEQUENCIA_INSERCAO | NUMBER(20,0) | Sequência de inserção dos registros na tabela de log. Criado para ordenar os dados. | OPERACIONAL | — |
| QTPARAMETROENTRADA | NUMBER(30,6) | Quantidade recebida pela função através de um parâmetro de entrada destinado a quantiade bloqueada, reservada, etc. | OPERACIONAL | — |
| QTPARAMETROENTRADA_AVARIA | NUMBER(30,6) | Quantidade recebida pela função através de um parâmetro de entrada para a quantidade avariada. | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código do depósito movimentado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
