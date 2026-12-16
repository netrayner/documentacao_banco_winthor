# 📊 Tabela: PCREQUISICAODEPOSITO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODREQUISICAO | NUMBER(10,0) | Código agrupador dos itens de uma requisição entre depósitos(DEFSEQ_CODREQUISICAO) | OPERACIONAL | — |
| DATA | DATE | Data da efetiva transação | OPERACIONAL | — |
| POSICAO | VARCHAR2(2) | Posição da requisição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CODDEPOSITOORIG | NUMBER(10,0) | Código do depósito de origem da transação | OPERACIONAL | — |
| CODAUXILIARORIG | NUMBER(20,0) | Código de barras da embalagem de origem da transação | OPERACIONAL | — |
| NUMLOTEORIG | VARCHAR2(15) | Nr. Do lote de origem do item da transação | OPERACIONAL | — |
| CODDEPOSITODEST | NUMBER(10,0) | Código do depósito de destino da transação | OPERACIONAL | — |
| CODAUXILIARDEST | NUMBER(20,0) | Código de barras da embalagem de destino da transação | OPERACIONAL | — |
| NUMLOTEDEST | VARCHAR2(15) | Nr. Do lote de destino do item da transação | OPERACIONAL | — |
| QT | NUMBER(22,8) | Quantidade da movimentação do item | OPERACIONAL | — |
| QTSEPARADA | NUMBER(22,8) | A quantidade informada ao finalizar uma requisição de transferência entre depósitos | OPERACIONAL | — |
| NUMVIASMAPA | NUMBER(3,0) | Quantidade de vias do mapa emitidas. | OPERACIONAL | — |
| IDENTIFICADOR | NUMBER(10,0) | Identificador do registro na tabela de origem. Exemplo: Se o campo 'Nome_Tabela' esta igual a 'PCPEDI' então o valor do identificador é o número do pedido. | OPERACIONAL | — |
| NOME_TABELA | VARCHAR2(80) | Nome da tabela que deu origem aos dados da requisição. Caso o mesmo esteja como 'AVULSA' seguinifica que os dados foram digitados na rotina 1108. | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número de sequencia de inserção do item na tabela de origem dos dados. | OPERACIONAL | — |
| CODUSUARIOREQUISICAO | NUMBER(8,0) | Usuário que finalizou a requisição. | OPERACIONAL | — |
| DTCONFERENCIA | DATE | Data da finalização da requisição. | OPERACIONAL | — |
| IMPRESSORAREQ | VARCHAR2(150) | Impressora para o produto da requisição | OPERACIONAL | — |
| CODUSUARIOCRIOUREQUISICAO | NUMBER(14,0) | Código do usário que criou a requisição | OPERACIONAL | — |
| OBSINSERIRREQUISICAO | VARCHAR2(200) | Observação ao inserir a requisição | OPERACIONAL | — |
| OBSFINALIZARREQUISICAO | VARCHAR2(200) | Observação ao finalizar a requisição | OPERACIONAL | — |
| TIPOEMBDEPOSITO | VARCHAR2(1) | Tipo de embalagem de requisição do depósito | OPERACIONAL | — |
| DT_CANCEL | DATE | DATA DE CANCELAMENTO DE REQUISIÇÃO | OPERACIONAL | — |
| CODFUNC_CANCEL | NUMBER(10,0) | CODIGO DO FUNCIONARIO DE CANCELAMENTO | OPERACIONAL | — |
| MOTIVO_CANCELAMENTO | VARCHAR2(50) | MOTIVO DE CANCELAMENTO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
