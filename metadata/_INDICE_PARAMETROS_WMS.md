# 📦 Parâmetros WMS (`PCPARAMETROWMS` — sem valores)

- **Total de parâmetros WMS documentados:** **230**
- *Segurança:* contém apenas metadados/descrições; nenhum valor configurado é exportado.

| Parâmetro | Título | Processo | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| `ABASTECERLOJACAPACFRACIONADA` | — | — | — | Permite realizar abastecimento preventivo para endereços de loja com capacidades fracionadas, assim permitirá que os endereços do tipo aéreo fiquem com saldo fracionado, (Válido somente para endereço de loja. Para Picking venda sempre será abastecido em múl... |
| `ABASTECERLOJAPKVENDA` | — | — | — | Ao realizar abastecimento preventivo pela loja será realizado o abastecimento retirando do endereço de picking, caso não tenha saldo será considerado do endereço aéreo. |
| `ABASTECERPICKVENDAAOABSTLOJA` | — | — | — | Quando realizado abastecimento preventivo na rotina 1723 dos endereços de loja, será realizado também abastecimento do endereço do picking à venda quando estiver abaixo do  ponto de reposição |
| `ACEITEAUTOMATICOOSCONVOCACAOATIVA` | — | — | — | Ao atribuir uma OS a um usuário, a rotina 3799 deve realizar o aceite automático da Ordem de serviço, eliminando a necessidade de aceite manual e impossibilitando a recusa da OS. |
| `AGRUPACARGAPORCARREGAMENTO` | — | — | — | Consiste em definir se o usuário poderá ou não informardiversos volumes restringindo a um carregamento específico |
| `AGRUPARCARREGAMENTORF` | — | — | — | Se marcado S, irá permitir agrupar vários carregamentos na rotina 3721, quando tipo de agrupamento for C - Carregamento |
| `AGRUPARTODOSVOLUMES` | — | — | — | Permitirá sejam informados todos os volumes de um pedido de venda. Deve-se informá-los um a um para garantir uma maior segurança na operação |
| `AGRUPARTRANSACOESQUEBRA` | — | — | — | Com este parâmetro marcado a rotina 1750 irá realizar a quebra das ordens de serviço considerando todas as transações marcadas como se fossem uma mesma transação . |
| `AJUSTARFALTASOMENTEWMS` | — | — | — | Com este parâmetro marcado, deve-se permitir escolher o tipo de ajuste na rotina 1764 para endereços com FALTA. |
| `ALTERARVOLUMEPORPEDIDO` | — | — | — | Esse parâmentro permitirá que o usuário altere os volumes das OS de flowrack na rotina 1762 |
| `APURARESTOQUEFALTA` | — | — | — | Permitirá que o bônus de devolução de cliente seja fechado com divergência e seja possível saída por perda da falta pela rotina 1721, caso a falta seja apurada pela gestão do depósito. |
| `ATRIBUIRNOVA` | — | — | — | Define se será permitida a atribuição de uma nova caixa durante o processo de conferência, para continuidade do vínculo dos itens restantes da OS. Ao informar o parâmetro, o sistema solicitará uma nova caixa quando necessário e associará os itens pendentes ... |
| `ATUALIZAQTAVARIANFDEVCLI` | — | — | — | O sistema possibilita atualizar a quantidade da avaria na nota fiscal de devolução de cliente, automaticamente, se toda a quantidade recebida for avariada ao finalizar a conferência cega de entrada |
| `AUDITARVOLUMECONFERIDO` | — | — | — | Habilitando esse opção após solicitar 'NOVA CAIXA' o conferente irá informar quantidade de itens do volume anterior, caso seja diferente será reiniciada a conferência. |
| `BAIXARDAAVARIA` | — | — | — | Quando parâmetro estiver marcado e informada quantidade avariada na nota de "outras saídas" ou no "pedido de venda medicamentos", a rotina 1722  utilizará o endereço de avaria para baixa de estoque. |
| `BAIXAROUTRASAIDAAVARIA` | — | — | — | Quando parâmetro estiver marcado e informada quantidadeavariada na nota, na separação de outras saídas, rotina 1722o endereço a ser retirado será o de avaria enão de picking. |
| `BLOQESTGERCORTE` | — | — | — | O parâmetro possibilitará que o estoque gerencial da quantidade cortada do produto seja bloqueado comercialmente ao realizar o corte. |
| `BLOQUEIAPRODUTONAARMAZENAGEM` | — | — | — | Quando habilitado as rotinas de endereçamento de entradas irão bloquear a quantidade da entrada nos endereços utilizados na armazenagem. |
| `CODENDERECOAVARIA` | — | — | — | Código do endereço dos produtos avariados |
| `CODENDERECODIVLOTE` | — | — | — | Código do endereço dos produtos divergentes no controle de lote |
| `CODENDERECOPICKVAL` | — | — | — | Campo para armazenar código de endereço de picking por validade, que será o endereço virtual utilizado para efetuar a separação dos produtos verificados pela tolerância do cliente |
| `CONSIDERARPENDENTRADAABAST` | — | — | — | Caso o parâmetro esteja desmarcado será desconsiderado a quantidade pendente de entrada para calcular a quantidade disponível do picking no abastecimento preventivo. |
| `CONSIDERARPENDSAIDAABAST` | — | — | — | Caso o parâmetro esteja desmarcado será desconsiderado a quantidade pendente de saída para calcular a quantidade disponível do picking no abastecimento preventivo. |
| `CONSIDESTOQUELOJAABASTEC` | — | — | — | Os endereços onde o 'Tipo de endereço' esteja parametrizado como 'Endereço Loja' serão considerados para abastecer o picking |
| `CONTROLEPESOVARIAVELPORFILIAL` | — | — | — | Se marcado N o controle de produtos Peso Vari¿l ser¿eral / Se marcado S o controle de produtos Peso Vari¿l ser¿eito por filial. |
| `CORTEFLOWRACK` | — | — | — | Codigo de barra utilizado para efetuar corte no flow rack. Normalmente é impresso o codigo de barra com esse codigo,para que possa ser utilizado na rotina (1789) |
| `CORTEINTEGRACAOVOCOLLECT` | — | — | — | Ao integrar o retorno da ordem de serviço o sistema irá realizar o corte de forma automática, e usará o motivo cadastrado. |
| `DATAVIRADAWMS` | — | — | — | Data do início das atividades do módulo de WMS |
| `DEPOSITOAUTOSERVICO` | — | — | — | Permite parametrizar o depósito que será considerado para o autoserviço. |
| `DEPOSITOVIRTUAL` | — | — | — | Depósito virtual |
| `DESBLOQUEARPRODFIMOS` | — | — | — | Desbloquear produto ao finalizar OS |
| `DESBLOQUEIAPRODUTONAARMAZENAGEM` | — | — | — | Se marcado, o sistema irá realizar desbloqueio logístico dos produtos e endereços da ordem de serviço finalizada.Caso contrário, manterá os bloqueios lançados para os produtos. Este desbloqueio será realizado somente no estoque endereçado. |
| `DESCONSIDERARTIPOOSCONFERENCIA` | — | — | — | Será utilizado para desconsiderar tipo os 13(pedido), 20 (caixa fechada), 22 (flow-rack) e 18 (cross-docking) na conferência por carregamento na rotina 3711. |
| `ELEVADORDECARGA` | — | — | — | Codigo de barra utilizado para o elevador de carga |
| `EMAILVALIDACAOWINTHOR` | — | — | — | Quando as rotinas do Sistema WinThor gerarem relatórios de produtos sem cadastros, o sistema irá enviar mensagem |
| `ENDERECACOMBONUSABERTO` | — | — | — | Expedir produtos com bônus em aberto |
| `ENDERECARAPONTPROD` | — | — | — | Se S - Sem apontamento, a 3703 irá apenas endereçar o bônus no estoque WMS. Se I - Com apontamento Módulo Indústria, permitirá que a 3703 realize o endereçamentoe o apontamento de produção validando os dados do Módulo 16 - Indústria. Se O - Com apontamento ... |
| `ENDERECOUNIDADEFRACIONADA` | — | — | — | Campo utilizado no armazenamento WMS para indicar se a quantidade fracionada na entrada irá para o depósito virtual ou picking. |
| `EQUIPAMENTOTRANSITAVEL` | — | — | — | Quantidade de volumes máximo suportado pelo equipamento transitável,utilizado em separação por cubagem de volumes com equipamento transitável. |
| `ESTORNACAIXAFLOWRACK` | — | — | — | Codigo de barra utilizado para estornar uma caixa que ainda não foi iniciada no flow rack.Esse código de barras é impresso pela rotina 1784 e utilizado nos processos de flow rack com as rotinas 1789 e 3723. |
| `EXPEDEPALETEFECHADODIRETOBOX` | — | — | — | Expedir palete fechado direto para o box |
| `EXPORTARVOLUMEESTACAOCSV` | — | — | — | Exporta o número do volume e da estação na geração do arquivo CSV para CLP. |
| `FALTAFLOWRACK` | — | — | — | Codigo de barra utilizado para efetuar falta no flow rackNormalmente é impresso o codigo de barra com esse codigo,para que possa ser utilizado na rotina (1789) |
| `FILIALESTOQUE` | — | — | — | Essa é a filial responsável pela administração do estoque, onde toda estrutura e controle do WMS estará amarrada a essa filial.Uma mesma 'Filial de estoque' poderá ser responsável pela administração do estoque de várias filiais distintas. |
| `FINALIZAROSDENTROFLOWRACK` | — | — | — | Parâmetro utilizado no flowrack (1789)para finalizar as ordens de serviços dentro da estação. |
| `FINALIZAROSINTEGRACAOVOCOLLECT` | — | — | — | Ao integrar o retorno da ordem de serviço a mesma será concluída com o parâmetro marcado. Caso contrário, será necessário a finalização por alguma rotina de conferência ou de finalização. |
| `FINALIZAROSTIPO17NACONF` | — | — | — | Finalizar OS de Pulmão Box somente se não houver pendência de OS do tipo 22 no pedido. |
| `GERARCLP` | — | — | — | Gerar arquivo no formato csv para CLP.Se 'N',Não gera arquivo CLP.;Se 'A',Gera arquivo CLP pela impressão da etiqueta (Rotina 1706).;se 'B',Gera arquivo CPP pela inicialização da sepração do flow rack (1789 e 3723) |
| `GERARCLPPORCARGACOMFUSION` | — | — | — | Gerar CLP por carga com Fusion. |
| `GERAROSARMVIRTUALCONF` | — | — | — | Parâmetro utilizado na armazenagem (1704)para finalizar as ordens de serviços dos endereços do deposito virtual. S-SIM, N-NAO |
| `GERAROSCAIXAFECHADASEPARACAO` | — | — | — | Parâmetro que determina se será gerado número de Ordem deServiço para separação de  caixa fechada (Tipo OS 20)  narotina de separação (PCSIS1722). |
| `GERAROSPORTIPOPROD` | — | — | — | No modelo de separação carga/paletizado em caso o parâmetroesteja igual 'S' será gerado uma OS para cada tipo deproduto (TIPOOS 9-Grandeza, 10-Miudeza, 11-Leveza) |
| `GERARRETORNOMOVVERTICAL` | — | — | — | O parâmetro permite gerar uma terceira os de retorno para o aéreo |
| `GERARWMSAUTOMATICODEVFORNEC` | — | — | — | Parâmetro para gerar WMS de devolução a fornecedor - falta |
| `GERARWMSAUTOMATICOPARAAUTOSERVICO` | — | — | — | Quando marcado, irá gerar wms automático através da trigger, caso não esteja só irá dar baixa quando o serviço chamar |
| `GERAWMSAUTOMATICODEVCLI` | — | — | — | Gerar WMS automático na Entrada de Devolução de Cliente |
| `GERAWMSAUTOMATICOENTNORMAL` | — | — | — | Gerar WMS automático na Entrada Normal |
| `GERAWMSAUTOMATICOMOVIMENTOPRODUCAO` | — | — | — | Quando faturado um pedido nas rotinas 2030 ou 2075, contendo produto cesta básica/kit ou tintométrico, será gerado o WMS automático da movimentação da produção. |
| `GERAWMSAUTOMATICOSAIDAS` | — | — | — | Gerar WMS automático nas Saídas |
| `GERAWMSAUTOMATICOSEPCAR` | — | — | — | Gerar WMS automático na Separação por Carregamento |
| `GERAWMSAUTOMATICOSEPPED` | — | — | — | Gerar WMS automático na Separação por Pedido |
| `GERAWMSAUTOMATICOVENDABALCAO` | — | — | — | Gerar WMS automático para pedidos Venda Balcão. |
| `GERAWMSAUTOMATICOVENDABALCAORESERVA` | — | — | — | Gerar WMS automático na Venda Balcão e Balcão Reserva |
| `GERAWMSSAIDAPROD` | — | — | — | Se marcado S, irá gerar saída de produção no início da produção, rotina 1757 |
| `IGNORARGERACAOWMS` | — | — | — | Permitirá que registros de movimentação deentrada e saída sejam ignorados para que nãosejam importados para as operações no Sistema WMS |
| `IMPRIMIRMAPAPEDIDOPORET` | — | — | — | Parâmetro utilizado para definir se será emitido o mapa do pedido quando a conferência for por ET |
| `IMPRIMIRVOLUMECONFERENCIA` | — | — | — | Quando marcado, a rotina 3735 passa avalidar o código 'NOVA CAIXA' e 'ESTORNA CAIXA'. NOVA CAIXA: Gera um packlist com os produtos que foram conferidos e embalados;ESTORNA CAIXA: volta para caixa anterior que estava em conferência, desde que não tenha sido ... |
| `INFORMADADOSEMBALAGEM` | — | — | — | Permitirá que o usuário informe o peso do estrado do palete, o peso da embalagem e a quantidade de embalagens do produto de peso variável |
| `INFORMARMOTIVOCORTE` | — | — | — | Permitirá que se informe obrigatoriamente o motivo ao realizar corte de produto na ordem de serviço |
| `INFORMAVOLUMESEPARACAOCAIXAFECHADA` | — | — | — | Exigirá que o separador informe o número da caixa(o.s. e volume) no ato da separação caixa fechada. |
| `INTEGRABONUSFECHADO` | — | — | — | Permite a integração com o ERP mesmo que existam Ordens de Serviço (OS) pendentes, desde que o bônus de conferência esteja fechado. Ideal para garantir a continuidade da integração de estoque parcial |
| `INTEGRACAOWMS` | — | — | — | Esse parâmetro habilita o módulo a integrar com outro ERPs. |
| `LANCAMENTODELOTE` | — | — | — | O sistema permite que lançamento do lote na expedição possa serrealizado no processo de separação (S) ou na conferência (C) |
| `LANCAMENTONUMSERIE` | — | — | — | O sistema permite que lançamento do número de série na expedição possa serrealizado no processo de separação (S) ou na conferência (C) |
| `LANCEMBALAGENSPESOVAR` | — | — | — | ¿(D) Desconsiderar embalagens¿, o sistema irá registrar somente o valor em quilos do produto.¿(S) Considerar 01 peça/leitura¿, o sistema irá incrementar 1 (uma) quantidade a mais no total de peças conferidas do produto logo que o usuário confirme a quantida... |
| `LEITURACODBARRAS3724` | — | — | — | A opção 'P - Padrão' usará os códigos atuais, e 'B - Etiqueta Balança' para utilizar os códigos de barras das etiquetas impressos pela balança. |
| `LERCODIGOUMACONTINVENTARIO` | — | — | — | Leitura de código UMA nas contagens do inventário (Rotina 3717). |
| `LEREAN128CONTINVENTARIO` | — | — | — | Leitura de código de barras EAN 128 nas contagens do inventário (Rotina 3717). |
| `LIBERACARGAAPOSCXSEMBARCADAS` | — | — | — | Liberar faturamento após conferência de caixas embarcadas |
| `LIBERACARGAEMBARQUECONF` | — | — | — | Conferência de embarque realizada pela rotina 3720 |
| `LIBERARCARGAVOLAGRUPADOS` | — | — | — | Liberar carga para faturar somente com todos volumes agrupados (tipoos 13, 17, 18, 20 e 22) |
| `LOCALARQUIVOCLP` | — | — | — | Parâmetro para informar em qual pasta no Diretor Winthor (pcconsum.DIRWINTHOR) que será gravado o arquivo CLP |
| `MANTERMENORVALIDADE1754` | — | — | — | Mantem menor validade entre endereço de picking e endereço de origem de Ordens de abastecimento e de transferência interna. |
| `MOTIVOCORTEINTEGRACAOVOCOLLECT` | — | — | — | — |
| `NIVELPISOPADRAO` | — | — | — | Nível de piso padrão para movimentação horizontal/vertical |
| `NOVACAIXAFLOWRACK` | — | — | — | Codigo de barra utilizado para adcionar nova caixa flow rackNormalmente é impresso o codigo de barra com esse codigo,para que possa ser utilizado na rotina (1789) |
| `NUMITENSOS` | — | — | — | Separação por pedido, Numero de itens por O.S |
| `PADRAOLEITURACODBARRAS` | — | — | — | Esse parâmetro define de quais as tabelas o módulo irá utilizar para o controle de códigos de barras. |
| `PALETIZAROSINICIADAS` | — | — | — | Realizar paletização com ordens de serviços já iniciadas na carga (1739). |
| `PCKABASTECIDO` | — | — | — | No abastecimento Corretivo manter Picking abastecido |
| `PCKMASTERABASTECPCKVENDA` | — | — | — | Parâmetro  utilizado  no  abastecimento  corretivo ( 1722 )para  abastecer o  picking da  unidade de venda utilizandoo picking master desde que este último supra a necessidadetotal do abastecimento. |
| `PERCTOLAUDITACX` | — | — | — | Representa o percentual de tolerância aceito para auditar uma caixade separação na rotina 1791 - Auditar Caixa |
| `PERCTOLENTPESOVAR` | — | — | — | Representa o percentual de tolerância aceito na entrada de mercadoriaque pode exceder à quantidade requisitada ao fornecedor.Parâmetro utilizado somente para produto de peso variável. |
| `PERCTOLERANCIAVOLUMEPESOVARIAVEL` | — | — | — | Representa o percentual de tolerância aceito para o mesmo volume para produtos peso variável. |
| `PERCTOLSAIDAPESOVARIAVEL` | — | — | — | % Tolerância saída Peso Variável acima |
| `PERCTOLSAIDPESOVAR` | — | — | — | Representa o percentual de tolerância aceito na saida de mercadoriapara identificar se o produto esta ou não divergente.Parâmetro utilizado somente para produto de peso variável. |
| `PESOSUPPALETE` | — | — | — | Peso suportado pelo palete na paletização da carga |
| `PRODFORALINHASEMVALIDACAOLOG` | — | — | — | Quando marcado, as validações logisticas, 1757, 1722, 1710. Irão ignorar os produtos fora de linha da validação. |
| `QTDDIASCONVOCACAOATIVA` | — | — | — | Quantidade de dias considerados na consulta da convocação ativa. |
| `QTDECARACTERPARALOTE` | — | — | — | Determina a quantidade de caracteres do lote que será permitido informar na conferência de entrada, por meio da rotina 3703 |
| `QTDEDIASEXCLUIREMB` | — | — | — | Representa a quantidade de dias que a rotina irá validar se existem pedidos de venda para que não se permita excluir o código de barras auxiliar. Deve-se informar valor numérico |
| `QTDE_DIAS_PROCESS_AUTO_WMS` | — | — | — | Qtde de dia(s) para filtrar a(s) movimentação(ões) que não foram processados no (WMS) |
| `QTDIASVERIFICACAOINVENT` | — | — | — | Quantidade em dias para verificação das movimentações nos inventários |
| `QUANTIDADECONVOCACAOATIVA` | — | — | — | Quantidade de Ordens de serviço que podem ser atribuídas a um usuário na convocação ativa. |
| `QUEBRAOSABASTECIMENTO` | — | — | — | Possibilita determinar o critério de quebra da ordem de serviço de abastecimento.Se 'O', irá gerar uma ordem de serviço para cada rua dos endereços de origem;se 'D', irá gerar uma ordem de serviço para cada rua dos endereços de destino;se 'T', irá gerar uma... |
| `QUEBRAOSARMAZPORDEPOSITO` | — | — | — | Ao gerar a armazenagem dos produtos, rotinas 1704 e 1708,para cada depósito será gerada uma nova Ordem de Serviço |
| `QUEBRAOSPESOVOLUME` | — | — | — | Permitir que a ordem de serviço por carregamento seja subdividida por peso ou volume cadastrados na 1795 |
| `QUEBRAOSPORTIPOENDER` | — | — | — | Quando flag esta marcado como sim é feita quebra na OSde armazenagam(1704) por endereço aereo, apanhe e virtual. |
| `QUEBRAROSARMAZENAGEMPORENDERECO` | — | — | — | Ao marcar este parâmetro, o sistema irá gerar uma ordem de serviço de armazenagem para cada endereço do produto. |
| `RATEARSALDOFILIALGESTAO` | — | — | — | Ratear saldo entre filiais que compartilham a mesma filial de estoque no WMS quando não houver saldo na filial gestão para realizar a baixa de estoque na atualização do inventário (1737). |
| `REALIZACONFCEGASAIDA` | — | — | — | Determina se o conferente irá visualizar ou não a quantidade do produto durante a conferência. Além disso, não impedirá que informe quantidade superior ao da ordem de serviço. |
| `REALIZACONFEMBARQUESEMAGRUPAR` | — | — | — | Realiza conferencia de embarque sem obrigar o agrupamento dos volumes pela rotina 3721. |
| `REGISTRAOCORRENCIA` | — | — | — | Efetua registro de ocorrências na tabela pcocorrenciarf. |
| `RETORNAESTOQUEFILIALVIRTUAL` | — | — | — | Será validado se o parâmetro 3808 - Voltar estoque para filial virtual (rotina 132) está marcado e caso esteja marcado como SIM as notas de devolução devenda com processo de filial virtual serão gerados na filial de venda e não na filial retira. |
| `ROCODIGOINEXISTENTE` | — | — | — | Ocorrência código de barras não existe. (ROCORRENCIA) |
| `ROQTINFERIOR` | — | — | — | Ocorrência com quantidade inferior. (ROCORRENCIA) |
| `ROQTSUPERIOR` | — | — | — | Ocorrência com quantidade superior. (ROCORRENCIA) |
| `SEPARARDIRETOPULMAO` | — | — | — | Gerar separação caixa fechada direto do pulmão. |
| `SOLICITARENDERECOS3724` | — | — | — | Exigirá que o conferente confirme o endereço. |
| `SOLICITARENDERECOS3774` | — | — | — | Com este parâmetro marcado, será solicitado o código do endereço na conferência da 3774. |
| `SOMAPRODUTNOPEDIDO` | — | — | — | Permite importar da tabela de pedidos para a tabela WMS,pedidos  onde o  produto é  repetido, o  que é feito na rotina 1757 é a soma dos itens, logo se em um pedido setem um item com 2 und. e outro item com o mesmo  codigoproduto com 3, é importado 5.O mesm... |
| `SOMAQTDEAVARIARECEB` | — | — | — | Este parâmetro servirá para atualizar as quantidades informada do produto do bônus no banco de dados.   Se NÃO,  a rotina  não deve  somar a  quantidade da avaria  com a quantidade normal  do produto. ex:  NF=100, NORMAL=100 e  AVARIA=10 (TOTAL=100).   Se  ... |
| `SOMAVOLUMESNAENTRADA` | — | — | — | Com este parâmetro marcado, as quantidades informadas nas rotinas 3712/1771 serão agrupados por produto, tipo, lote e data de validade(PCBONUSIVOLUME) |
| `TEMPMENFLOW` | — | — | — | Tempo de mensagem do Flow - rack |
| `TEMPOMAXIMOESTORNO` | — | — | — | As rotinas 1726 e 1705 irão considerar este parâmetro como o prazo máximo para estorno das transações finalizadas. |
| `TEMPOMINIMOCONVATIVA` | — | — | — | Definição do tempo mínimo para envio de O.S. Convocação Ativa |
| `TEMPOMINIMOINICIARFINALIZAROPERACAO` | — | — | — | Definiçao do tempo mínimo permitido entre o momentoda abertura da O.S. e o término da separação. |
| `TEMPOPORAPANHA` | — | — | — | Tempo sugerido por cada apanha |
| `TEMPOPROCESSAMENTOAUTOMATICOWMS` | — | — | — | Tempo em minutos para informar o tempo de processamento (WMS) dos processos configurados |
| `TIPOABASPREV` | — | — | — | Tipo de abastecimento preventivo |
| `TIPOABASTECIMENTO` | — | — | — | Representa a ordem de retirada das mercadorias nos endereços de pulmão.Se FEFO (First End First Out), a sequência de retirada será para os produtos com a data de validade mais próxima do vencimento;se FIFO (First In First Out), a sequência passa a ser pela ... |
| `TIPOAGRUPAMENTOCARREGAMENTO` | — | — | — | Possibilita determinar o critério de agrupamento dos carregamentos. Se 'N', irá manter o processo padrão; Se 'C', irá agrupar por carregamento.; Se 'R', irá agrupar por rota.; Se 'V', irá agrupar por volume.; Se 'E', irá agrupar por estação.; Se 'U', irá ag... |
| `TIPOCALCDESCARGAPAL` | — | — | — | Tipo de calculo de descarga Paletizada |
| `TIPOCALCMULTIPLOUNIDMASTER` | — | — | — | Parâmetro utilizado no calculo de  multiplo  daunidade master. Parâmetro seja igual a "A" seráadicionado  mais  1 unidade  no resultado  caso seja econtrado fração.  Parâmetro igual a "T" ocalculo será truncado. Exemplo: unidade master=24, quantidade = 30 \... |
| `TIPOCONFERENCIA3724` | — | — | — | cada item conferido de uma determinada O.S. deve-se emitir etiqueta do produto e pular para o mesmo item da próxima O.S |
| `TIPOINPUTSEPARACAO` | — | — | — | Tipo Input para Separação - (V)enda, (M)aster, (C)heckout. |
| `TIPOOSAGRUPFIN13` | — | — | — | Tipo de O.S. para agrupamento quando finalizada - Tipo OS 13 - Separação por pedido |
| `TIPOOSAGRUPFIN17` | — | — | — | Tipo de O.S. para agrupamento quando finalizada - Tipo OS 17 - Separação Pulmão box |
| `TIPOOSAGRUPFIN18` | — | — | — | Tipo de O.S. para agrupamento quando finalizada - Tipo OS 18 - Separação Crossdocking/Estoque reservado |
| `TIPOOSAGRUPFIN20` | — | — | — | Tipo de O.S. para agrupamento quando finalizada - Tipo OS 20 - Separação Caixa fechada |
| `TIPOOSAGRUPFIN22` | — | — | — | Tipo de O.S. para agrupamento quando finalizada - Tipo OS 22 - Separação Flow Rack |
| `TIPOOSCONFEMB10` | — | — | — | Tipo de O.S. para Conferência para Embarque - Tipo OS 10 - Paletizado Miudeza |
| `TIPOOSCONFEMB11` | — | — | — | Tipo de O.S. para Conferência para Embarque - Tipo OS 11 - Paletizado Leveza |
| `TIPOOSCONFEMB12` | — | — | — | Tipo de O.S. para Conferência para Embarque - Tipo OS 12 - Paletizado Perigoso |
| `TIPOOSCONFEMB13` | — | — | — | Tipo de O.S. para Conferência para Embarque - Tipo OS 13 - Separação por pedido |
| `TIPOOSCONFEMB14` | — | — | — | Tipo de O.S. para Conferência para Embarque - Tipo OS 14 - Separação por cidade |
| `TIPOOSCONFEMB15` | — | — | — | Tipo de O.S. para Conferência para Embarque - Tipo OS 15 - Paletizado Fracionado |
| `TIPOOSCONFEMB16` | — | — | — | Tipo de O.S. para Conferência para Embarque - Tipo OS 16 - Separacao por Rua |
| `TIPOOSCONFEMB17` | — | — | — | Tipo de O.S. para Conferência para Embarque - Tipo OS 17 - Separação Pulmão box |
| `TIPOOSCONFEMB18` | — | — | — | Tipo de O.S. para Conferência para Embarque - Tipo OS 18 - Separação Crossdocking/Estoque reservado |
| `TIPOOSCONFEMB19` | — | — | — | Tipo de O.S. para Conferência para Embarque - Tipo OS 19 - Separeção por Praça |
| `TIPOOSCONFEMB20` | — | — | — | Tipo de O.S. para Conferência para Embarque - Tipo OS 20 - Separação Caixa fechada |
| `TIPOOSCONFEMB22` | — | — | — | Tipo de O.S. para Conferência para Embarque - Tipo OS 22 - Separação Flow Rack |
| `TIPOOSCONFEMB9` | — | — | — | Tipo de O.S. para Conferência para Embarque - Tipo OS 9 - Paletizado Grandeza |
| `TIPOOSVINCULOCX10` | — | — | — | Tipo de O.S. para controle de caixas retornáveis - Tipo OS 10 - Paletizado Miudeza |
| `TIPOOSVINCULOCX11` | — | — | — | Tipo de O.S. para controle de caixas retornáveis - Tipo OS 11 - Paletizado Leveza |
| `TIPOOSVINCULOCX12` | — | — | — | Tipo de O.S. para controle de caixas retornáveis - Tipo OS 12 - Paletizado Perigoso |
| `TIPOOSVINCULOCX13` | — | — | — | Tipo de O.S. para controle de caixas retornáveis - Tipo OS 13 - Separação por pedido |
| `TIPOOSVINCULOCX14` | — | — | — | Tipo de O.S. para controle de caixas retornáveis - Tipo OS 14 - Separação por cidade |
| `TIPOOSVINCULOCX15` | — | — | — | Tipo de O.S. para controle de caixas retornáveis - Tipo OS 15 - Paletizado Fracionado |
| `TIPOOSVINCULOCX16` | — | — | — | Tipo de O.S. para controle de caixas retornáveis - Tipo OS 16 - Separacao por Rua |
| `TIPOOSVINCULOCX17` | — | — | — | Tipo de O.S. para controle de caixas retornáveis - Tipo OS 17 - Separação Pulmão box |
| `TIPOOSVINCULOCX18` | — | — | — | Tipo de O.S. para controle de caixas retornáveis - Tipo OS 18 - Separação Crossdocking/Estoque reservado |
| `TIPOOSVINCULOCX19` | — | — | — | Tipo de O.S. para controle de caixas retornáveis - Tipo OS 19 - Separeção por Praça |
| `TIPOOSVINCULOCX20` | — | — | — | Tipo de O.S. para controle de caixas retornáveis - Tipo OS 20 - Separação Caixa fechada |
| `TIPOOSVINCULOCX21` | — | — | — | Tipo de O.S. para controle de caixas retornáveis - Tipo OS 21 - Separação por formulação Kit |
| `TIPOOSVINCULOCX22` | — | — | — | Tipo de O.S. para controle de caixas retornáveis - Tipo OS 22 - Separação Flow Rack |
| `TIPOOSVINCULOCX9` | — | — | — | Tipo de O.S. para controle de caixas retornáveis - Tipo OS 9 - Paletizado Grandeza |
| `TIPOQUEBRAOSCROSSDOCKING` | — | — | — | Permitirá que se possa gerar uma ordem de serviçopor endereço (E) ou por pedido (P) |
| `TIPOQUEBRAPALETE` | — | — | — | Determina a forma como será efetuada aquebra dos paletes por peso, volume ouambos.O ajuste é para evitar que a quantidadede paletes do  mapa  de separação  sejasuperior ao do cadastro de veículo parao carregamento. A-AMBOS, P-PESO, V-VOLUME |
| `TIPOSEPARACAO3774` | — | — | — | Cada item conferido de uma determinada O.S. deve-se emitir a etiqueta do produto e pular para o próximo item da O.S. |
| `TIPOSEPARACAOFLOWRACK` | — | — | — | Parâmetro que determina o tipo de separação do Flowrack.Este parâmetro poderá conter dois valores "L" separaçãopor linha, este modelo o usuario deverá digitar o númeroda ordem de serviço ou "G" separação por grupo de estação,OS vira automatica |
| `TIPOSEPARACAOPULMAOBOX` | — | — | — | Tipo de quebra de numero de ordem de serviço para expedição pulmão box.E - Gera uma ordem de serviço para cada endereco da transação.R - Gera uma ordem de serviço para cada rua da transação. |
| `TIPOVOLUMEPEDIDOVENDA` | — | — | — | Tipo de volume do pedido de venda. |
| `TRANSFERENCIATROCAPICKINGOSPENDENTE` | — | — | — | Realizar transferência/troca de picking com O.S. pendente |
| `USACONTROLEBOX` | — | — | — | Se não, o sistema permitirá que o usuário informe qualquer valornumérico para identificar o box. Se sim, o sistema passará a utilizar o cadastro de box e realizará seu controle. |
| `USAPCKVENDAPERCVALIDADE` | — | — | — | Usar pck venda quando utilizado processo de percentual de cliente |
| `USAPONTOREPOSABASTCORRETIVO` | — | — | — | Parâmetro utilizado no processo de abastecimento corretivo quando o parâmetro "Manter Picking Abastecido" estiver habilitado. Quando o parâmetro "Utiliza Ponto Reposição abastecimento corretivo" estiver habilitado o sistema irá fazer o abastecimento correti... |
| `USARMOVIMENTAHORIZONTAL` | — | — | — | Gerar orden de serviço horizontal e vertical na armazenagem. |
| `USARMOVIMENTAHORIZONTALABASTECIMENTO` | — | — | — | Gerar orden de serviço horizontal e vertical no abastecimento e na transferência. |
| `USARNUMOSNONOMEDOARQUIVOCLP` | — | — | — | Usar o nº da OS no nome do arquivo CLP. |
| `USASTAGE` | — | — | — | Permitirá que seja gerado o mapa de separaçãopelo endereço de stage cadastrado no sistema |
| `USAVOCOLLECT` | — | — | — | Habilita botão na rotina 1781 para liberação de OS para integração com Vocollect. |
| `USAVOLSEPPEDIDO` | — | — | — | Usa volume na separação do pedido. |
| `USUARIOSRECEBEMENSAGEMWINTHOR` | — | — | — | Usuários que receberam mensagens de ocorrências do WMS no Winthor |
| `UTILIZAEMBMASTEREAN13` | — | — | — | Quando habilitado a rotina 1799, processo de recebimento de Bônus de entrada normal,ira receber a informação  somente em  caixas independente  do códigoser EAN13 ou DUN14.Quando não habilitado ou o bônus for de devolução de cliente, a informação de quantida... |
| `UTILIZAENDERECOEXCLUSIVO` | — | — | — | A utilização de endereço exclusiva por produto |
| `UTILIZAFORNECEXCLUSIVO` | — | — | — | Consiste em restringir na montagem do bônus quesomente um fornecedor seja associado a uma conferência. |
| `UTILIZAPULMAOAVANCADO` | — | — | — | Habilita a utilização de pulmão avançado para o abastecimento preventivo. |
| `UTILIZARFATORCONVERSAOCODBARRAS` | — | — | — | Utilizar fator de conversão do código de barras |
| `UTILIZARRFID` | — | — | — | Permitirá a filial utilizar a tecnologia RFID. |
| `VALIDACAIXABIPE3774` | — | — | — | Define se a validação dos itens será pela quantidade de caixas(volumes) ou se será pelo peso |
| `VALIDADADOSPRODUTONAVENDA` | — | — | — | Parâmetro utilizado na venda e/ou processos de retirada de mercadorias do estoque.Se Sim, o processo da rotina do WinThor é impedido devido a falta de cadastro dos produtos selecionados.Se Não, o processo segue normalmente. |
| `VALIDAENDERBAIXAESTOQUEAUTOSERV` | — | — | — | Parâmetro valida o tipo de endereço para baixa de estoque no Autosserviço. |
| `VALIDAESTDEPURAPESO` | — | — | — | Possibilitará que o sistema valide o saldo de estoque gerencial ao realizar a depuração de peso na conferência de produtos de peso variável |
| `VALIDAESTOQUEMAPASEP` | — | — | — | Valida estoque no mapa de Separação |
| `VALIDARCLISEFAZ` | — | — | — | Indicar se o cadastro do cliente será validado on line na sefaz antes de gerar o mapa de separação. |
| `VALIDARENTPENDNFDEVFORNEC` | — | — | — | Validar entradas pendentes para gerar NF de Dev. a Fornecedor. |
| `VALIDARESTOQUELOTE` | — | — | — | Será utilizado para validação de controle de lote. |
| `VALIDARQTUNITEAN` | — | — | — | Com este parâmetro marcado, o fator de conversão retornado ao informar o EAN será o QTUNIT do produto, caso contrário será considerado 1. |
| `VALIDARTOLERANCIAPESOVARIAVEL` | — | — | — | Com o parâmetro marcado, as rotinas 1760 e 3724 adotarão o percentual da rotina 1795, se desmarcado, adotarão o percentual por produto na 1701 |
| `VALORPORAPANHA` | — | — | — | Valor sugerido por cada apanha |
| `VERIFICAPICKINGARM` | — | — | — | Verificar picking no armazenamento |
| `VLPALETEDESCARG` | — | — | — | Valor por tonelada paletizada |
| `VLPALETEDESCARG_PALETE` | — | — | — | Valor por palete (remonte) |
| `VLPESODESCARGA` | — | — | — | Valor por tonelada - Carga estivada |
| `VLPORPALETE` | — | — | — | Valor cobrado por palete descarregado. |
| `VLVOLDESCARGA` | — | — | — | Valor por volume - Unidade (Descarga por volume) |
| `VOCOLLECTTIPOOS10` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 10 - Paletizado Miudeza |
| `VOCOLLECTTIPOOS11` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 11 - Paletizado Leveza |
| `VOCOLLECTTIPOOS12` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 12 - Paletizado Perigoso |
| `VOCOLLECTTIPOOS13` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 13 - Separação por pedido |
| `VOCOLLECTTIPOOS14` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 14 - Separação por cidade |
| `VOCOLLECTTIPOOS15` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 15 - Paletizado Fracionado |
| `VOCOLLECTTIPOOS16` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 16 - Separação por Rua |
| `VOCOLLECTTIPOOS17` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 17 - Separação Pulmão box |
| `VOCOLLECTTIPOOS18` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 18 - Separação Crossdocking/Estoque reservado |
| `VOCOLLECTTIPOOS19` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 19 - Separação por Praça |
| `VOCOLLECTTIPOOS20` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 20 - Separação Caixa fechada |
| `VOCOLLECTTIPOOS22` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 22 - Separação Flow Rack |
| `VOCOLLECTTIPOOS41` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 41 - Outras Saídas |
| `VOCOLLECTTIPOOS51` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 51 - Ordem de Armazenagem Automática. |
| `VOCOLLECTTIPOOS52` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 52 - Ordem de Armazenagem Manual. |
| `VOCOLLECTTIPOOS61` | — | — | — | Com parâmetro habilitado a rotina 1742 - Integração WinThor WMS irá integrar as ordens de serviço de abastecimento corretivo e preventivo |
| `VOCOLLECTTIPOOS9` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 9 - Paletizado Grandeza |
| `VOCOLLECTTIPOOS97` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 97 - Ordem de Armazenagem Automática Horizontal. |
| `VOCOLLECTTIPOOS98` | — | — | — | Tipo de O.S. para integração com VoCollect - Tipo OS 98 - Ordem de Armazenagem Automática Vertical. |
| `VOLUMEET` | — | — | — | Parâmetro utilizado para separação por cubagem de volumes com equipamento transitável,é informado nesse parâmetro qual a cubagem suportada por cada volume. |
| `VOLUMEFLOWRACK` | — | — | — | Codigo de barra utilizado para efetuar falta no flow rackNormalmente é impresso o codigo de barra com esse codigo,para que possa ser utilizado na rotina (1789) |
| `VOLUMEPALETE` | — | — | — | Volume maximo na Paletização da carga |
