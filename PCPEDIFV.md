# 📊 Tabela: PCPEDIFV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDRCA | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CGCCLI | VARCHAR2(18) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DTABERTURAPEDPALM | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Descricao coluna PVENDA | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Sem descrição | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIALRETIRA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| QT_FATURADA | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de Inclusão no registro | OPERACIONAL | — |
| UNIDADE_FRIOS | VARCHAR2(2) | Determina o tipo de unidade para frios. | OPERACIONAL | — |
| BONIFIC | VARCHAR2(1) | Serve para o palm enviar para a package a informação se o item é bonificado | OPERACIONAL | — |
| CODCOMBO | NUMBER(10,0) | Informar código do combo | OPERACIONAL | — |
| POLITICAPRIORITARIA | VARCHAR2(1) | Informar se item utiliza politica de desconto prioritaria | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de Alteração no registro | OPERACIONAL | — |
| PERCDESCEDI | NUMBER(18,6) | Percentual de Desconto enviado pelo EDI | OPERACIONAL | — |
| CODMOTIVONAOATEND | NUMBER(3,0) | Código do Motivo de Não Atendimento | OPERACIONAL | — |
| PERDESCBOLETO | NUMBER(12,4) | Percentual de Desconto do Boleto | OPERACIONAL | — |
| CODPRODOL | VARCHAR2(20) | Código do Produto no OL | OPERACIONAL | — |
| CORTE | VARCHAR2(1) | Informa se teve corte ou não no item do pedido | OPERACIONAL | — |
| SUGESTAO | VARCHAR2(1) | Informa se o item foi sugestão de venda | OPERACIONAL | — |
| TIPOENTREGA | VARCHAR2(2) | Tipo de entrega do item para venda 7 | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido no winthor | OPERACIONAL | — |
| RESTRICAOTRANSP | VARCHAR2(1) | Indica o tipo de restrição de transporte. | OPERACIONAL | — |
| TIPOTV11 | VARCHAR2(1) | Define se o produto será a enviar(E) ou recolher(R) nos pedidos TV11 | OPERACIONAL | — |
| VERSAOPKG | VARCHAR2(20) | Versão da Package que Processou o Pedido | OPERACIONAL | — |
| VLBASEPARTDEST | NUMBER(18,6) | Valor da base de calculo na Uf de destino | OPERACIONAL | — |
| ALIQFCP | NUMBER(18,6) | Aliquota de FCP (fundo de combate a pobreza) | OPERACIONAL | — |
| ALIQINTERNADEST | NUMBER(18,6) | Aliquota de ICMS interna na UF de destino | OPERACIONAL | — |
| VLFCPPART | NUMBER(18,6) | Valor do FUNCEP | OPERACIONAL | — |
| VLICMSPARTDEST | NUMBER(18,6) | Valor do ICMS Interestadual para a UF Destino | OPERACIONAL | — |
| VLICMSPART | NUMBER(18,6) | Valor de ICMS de partilha (valor que deverá ser utilizado para acrescer o valor do produto) | OPERACIONAL | — |
| PERCPROVPART | NUMBER(5,2) | Percentual provisório de partilha de ICMS | OPERACIONAL | — |
| VLICMSDIFALIQPART | NUMBER(22,6) | Valor de ICMS do diferencial de aliquota da partilha de ICMS | OPERACIONAL | — |
| PERCBASEREDPART | NUMBER(5,2) | Redução aplicada na base de Partilha | OPERACIONAL | — |
| VLICMSPARTREM | NUMBER(18,6) | Valor do ICMS de partilha para UF remetente | OPERACIONAL | — |
| ALIQINTERORIGPART | NUMBER(18,6) | Aliquota de  ICMS da UF de origem | OPERACIONAL | — |
| USAUNIDADEMASTER | VARCHAR2(1) | Indica se a quantidade do produto deve ser múltipla da quantidade master | OPERACIONAL | — |
| CODDESCONTOSIMULADOR | NUMBER(8,0) | Código de simulador do desconto | OPERACIONAL | — |
| DEVOLUCAOCARCACA | VARCHAR2(1) | Define se o produto irá ser com devolução de carcaça ou não | OPERACIONAL | — |
| VLDESCCARCACA | NUMBER(18,6) | Contém o valor do desconto de carcaça | OPERACIONAL | — |
| TIPOCOMBO | VARCHAR2(1) | Identifica se o compo 'A - Ativando campanha ' ou 'C - Combo Contínuo' | OPERACIONAL | — |
| MOVIMENTACONTACORRENTERCA | VARCHAR2(1) | Identifica se irá movimentar conta corrente RCA ou não | OPERACIONAL | — |
| VLBASEFCPICMS | NUMBER(18,6) | Valor da base de calculo do Fundo de Combate a Pobreza | OPERACIONAL | — |
| VLBASEFCPST | NUMBER(18,6) | Valor de base de calculo do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLBCFCPSTRET | NUMBER(18,6) | Valor da base de calculo do FCP retido anteriormente por ST | OPERACIONAL | — |
| PERFCPSTRET | NUMBER(12,4) | Percentual do FCP retido anteriormente por Substituição Tributaria | OPERACIONAL | — |
| VLFCPSTRET | NUMBER(18,6) | Valor do FCP retido por Substituição Tributária | OPERACIONAL | — |
| PERFCPSN | NUMBER(12,4) | Aliquota aplicável de cálculo do crédito(SIMPLES NACIONAL) | OPERACIONAL | — |
| VLCREDFCPICMSSN | NUMBER(18,6) | Valor crédito do ICMS que pode ser aproveitado nos termos do art. 23 da LC 123 (SIMPLES NACIONAL) | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor Fecp. | OPERACIONAL | — |
| VLACRESCIMOFUNCEP | NUMBER(18,6) | Valor Acrescimo FUNCEP | OPERACIONAL | — |
| PERACRESCIMOFUNCEP | NUMBER(12,4) | Percentual Acrescimo FUNCEP | OPERACIONAL | — |
| ALIQICMSFECP | NUMBER(12,4) | Alíquota de ICMS Fecp. | OPERACIONAL | — |
| PERREDCOMISS | NUMBER(18,6) | Aplicar Redução de Comissão | OPERACIONAL | — |
| NUMPEDCLI | NUMBER(10,0) | Indica o número do pedido original de comprar do item | OPERACIONAL | — |
| NUMITEMPED | NUMBER(8,0) | NÚMERO DO ITEM NO XML DA NOTA | OPERACIONAL | — |
| CODDESCONTO | NUMBER(8,0) | Código da politica prioritária que será usada | OPERACIONAL | — |
| CODDESCONTOMED | NUMBER(8,0) | Código do desconto selecionado no pedido de venda farma | OPERACIONAL | — |
| DTENTREGA | DATE | Data de entrega | OPERACIONAL | — |
| RESPQUESTFRETE | VARCHAR2(1) | Resposta do Questionamento do rateio frete. | OPERACIONAL | — |
| USACASHBACK | VARCHAR2(1) | Indica que o % informado PERDESCBOLETO é relacionado a CASHBACK. | OPERACIONAL | — |
| IDFV | VARCHAR2(60) | Campo que identifica o pedido do força de vendas\t | OPERACIONAL | — |
| CODRESTRICAOAGENDADOR | NUMBER(10,0) | Código da restrição processado pelo agendador | OPERACIONAL | — |
| DTINIPROCESSAMENTOAGENDADOR | DATE | Data de inicio do processamento no agendador | OPERACIONAL | — |
| DTFIMPROCESSAMENTOAGENDADOR | DATE | Data fim do processamento no agendador | OPERACIONAL | — |
| CPFRESPTECNICOAGRICOLA | VARCHAR2(11) | CPF Responsável Técnico Agrícola | OPERACIONAL | — |
| NUMRECEITUARIOAGRICOLA | VARCHAR2(40) | Número Receituário Agrícola | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
