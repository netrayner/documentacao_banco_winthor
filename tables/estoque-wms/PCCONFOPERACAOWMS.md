# 📊 Tabela: PCCONFOPERACAOWMS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODOPERACAO | NUMBER(4,0) | Código da operação | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição do modelo de separação | OPERACIONAL | — |
| SELECAODISTRIBUICAO | VARCHAR2(15) | Define o tipo de distribuição | OPERACIONAL | — |
| MODELOSEPARACAO | VARCHAR2(15) | Define o modelo de separação | OPERACIONAL | — |
| SEPARAPALETEFECHADOPULMAONOBOX | VARCHAR2(1) | Define se separa palete fechado para pulmão box | OPERACIONAL | — |
| SEPARAUTILIZANDOENDERECOSTAGE | VARCHAR2(1) | Define se separa utilizando endereço de stage | OPERACIONAL | — |
| SEPARAUTILIZANDOCONTROLEBOX | VARCHAR2(1) | Define se separa utilizando controle de box | OPERACIONAL | — |
| SEPARAPALETIZADOPORTIPOPRODUTO | VARCHAR2(1) | Define se separa paletizado por tipo de produto | OPERACIONAL | — |
| SEPARAORDEMSERVICOCAIXAFECHADA | VARCHAR2(15) | Define a forma de separar o.s. de caixa fechada | OPERACIONAL | — |
| SEPARACAOFRACIONADAPALETIZADO | VARCHAR2(15) | Define forma para separação fracionado paletizado | OPERACIONAL | — |
| SEPARAPEDCARREGEMBALADOFRACION | VARCHAR2(1) | Define se separa por pedido no carregamento para produtos embalado/fracionado | OPERACIONAL | — |
| SEPARAPRODUTOESTOQUEPORLOTE | VARCHAR2(1) | Define se separa produto com estoque por lote | OPERACIONAL | — |
| SEPARAPRODUTOCOMPESOVARIAVEL | VARCHAR2(1) | Define se separa produto com estoque por peso variável | OPERACIONAL | — |
| SEPERACROSSDOCKINGRESERVAESTOQ | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| LIMITEPESOPALETE | NUMBER(5,0) | Define limite de peso do palele | OPERACIONAL | — |
| LIMITEVOLUMEPALETE | NUMBER(8,6) | Define limite de volume do palete | OPERACIONAL | — |
| CRITERIOQUEBRAPALETE | VARCHAR2(15) | Define o criterio de quebra do palete | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(255) | Observação sobre o modelo de separação | OPERACIONAL | — |
| CODCONTROLEACESSO | NUMBER(3,0) | Define o código gerado como permissão de acesso | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Define o status do modelo de sepração | OPERACIONAL | — |
| DTCADASTRO | DATE | Define a data de cadastro do registro | OPERACIONAL | — |
| DTALTERACAO | DATE | Define a data de alteração do registro | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Define a data de inativação do registro | OPERACIONAL | — |
| CODUSUARIOCAD | NUMBER(8,0) | Código do usuário que cadastrou | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |
| CODUSUARIOEXC | NUMBER(8,0) | Código do usuário que inativou | OPERACIONAL | — |
| TIPOQUEBRAOSPALFECHADOPULBOX | VARCHAR2(15) | Define tipo de quebra de o.s. palete fechado para pulmão box | OPERACIONAL | — |
| TIPOQUEBRAOSCROSSDOCKINGRES | VARCHAR2(15) | Define tipo de quebra de o.s. cross docking/reserva de estoque | OPERACIONAL | — |
| VALIDASALDOESTQUENASEPARACAO | VARCHAR2(1) | Define se valida saldo de estoque no mapa de separação | OPERACIONAL | — |
| EQUIPAMENTOTRANSITAVEL | NUMBER(3,0) | Define quantidade máxima por E.T. | OPERACIONAL | — |
| ALTURACUBAGEMDOVOLUMET | NUMBER(6,2) | Define altura para cubagem do E.T. | OPERACIONAL | — |
| LARGURACUBAGEMDOVOLUMET | NUMBER(6,2) | Define largura para cubagem do E.T. | OPERACIONAL | — |
| COMPCUBAGEMDOVOLUMET | NUMBER(6,2) | Define cumprimento para cubagem do E.T. | OPERACIONAL | — |
| CUBAGEMDOVOLUMEQPTRANSITAVEL | NUMBER(8,6) | Guarda cubagem do E.T. | OPERACIONAL | — |
| ALTURACUBAGEMDOVOLUMEFLOWRACK | NUMBER(6,2) | Define altura do flow-rack | OPERACIONAL | — |
| LARGURACUBAGEMDOVOLUMEFLOWRACK | NUMBER(6,2) | Define largura do flow-rack | OPERACIONAL | — |
| COMPCUBAGEMDOVOLUMEFLOWRACK | NUMBER(6,2) | Define cumprimento do flow-rack | OPERACIONAL | — |
| CUBAGEMDOVOLUMEFLOWRACK | NUMBER(8,6) | Guarda cubagem do flow-rack | OPERACIONAL | — |
| GERARMAPASEPARACAOCAIXAFECHADA | VARCHAR2(1) | Define se gera mapa de separação caixa fechada com o.s. | OPERACIONAL | — |
| NUMEROITEMPOROS | NUMBER(4,0) | Definie número de ítens por o.s. | OPERACIONAL | — |
| VALIDARSALDOLOTE | CHAR(1) | Validar Saldo do Lote/Geração do Mapa | OPERACIONAL | — |
| SEPARAPRODUTOPERIGOSO | VARCHAR2(1) | Separação perigoso | OPERACIONAL | — |
| EXPEDIRESTOQUEAVARIADO | VARCHAR2(1) | Estoque variado | OPERACIONAL | — |
| ENDERECOPICKINGVALIDADE | NUMBER(8,0) | Endereço validade | OPERACIONAL | — |
| PERCENTUALTOLERANCIASAIDA | NUMBER(8,6) | Percentual Tolerância Saída | OPERACIONAL | — |
| MENORUNIDADECALCULOET | VARCHAR2(3) | Menor unidade de calculo no ET | OPERACIONAL | — |
| MENORUNIDADECALCULOFLOWRACK | VARCHAR2(3) | Menor unidade de calculo para Flow-Rack | OPERACIONAL | — |
| GERAR_HOR_VERT_PULMAOBOX | CHAR(1) | Gerar Horiz. E Vertical para Pulmão Box | OPERACIONAL | — |
| GERARCAIXAFECHFLOWRACK | VARCHAR2(1) | Determina se irá vai gerar caixa fechada no Flow Rack | OPERACIONAL | — |
| ENDERECOSEP_CASHCARRY | VARCHAR2(15) | Define o endereço utilizado para separação | OPERACIONAL | — |
| INDUZIRLOTE | VARCHAR2(1) | Parâmetro que define em qual processo será induzido o lote. | OPERACIONAL | — |
| REALIZACORTEPICKINGVALIDADE | VARCHAR2(1) | Campo aonde será informado se será realizado o corte no pedido durante a geração do mapa quando não possuir saldo de estoque por picking validade | OPERACIONAL | — |
| VALIDARESTQPICKINGMAPSEPACAO | VARCHAR2(1) | Validar estoque do picking no mapa de separação | OPERACIONAL | — |
| QUEBRARPALETETIPOOS17 | VARCHAR2(1) | Parametro para validar se ao gerar o mapa paletizado ira realizar a quebra dos paletes tipo OS 17 | OPERACIONAL | — |
| QTDIASAVENCERPRODUTO | NUMBER(5,0) | Quantidade de dias a vencer do produto para ordenação de prioridade na escolha da separação | OPERACIONAL | — |
| USAQTDIASVENCERDOCADCLI | VARCHAR2(1) | Obter o número de dias a vencer do cadastro de cliente ou o geral da parametrização do mapa de separação | OPERACIONAL | — |
| GERARQUEBRAOSCXFECHPORLADORUA | VARCHAR2(1) | Determina se as OS tipo 20 de saída do flow rack, serão quebradas por lado da rua. | OPERACIONAL | — |
| REALIZAEXPEDPICKINGVALID | VARCHAR2(1) | Realizar Expedição Picking Validade pelo Picking Venda | OPERACIONAL | — |
| REALIZAREXPEDICAOPICKING | VARCHAR2(1) | Realizar Expedição Picking Validade pelo Picking Venda | OPERACIONAL | — |
| INDUZIRVALIDADEPICKING | VARCHAR2(1) | Caso campo esteja como S será feito a indução da validade do picking quando controla validade no picking | OPERACIONAL | — |
| ATRIBUIRLOTEPEDIDO | VARCHAR2(1) | Validar atribuição de lote no pedido | OPERACIONAL | — |
| GERASEPITEMEMBANTECIPADO | VARCHAR2(1) | Permitir gerar separação antecipada de quantidades múltiplas de caixa para itens do tipo embalado | OPERACIONAL | — |
| AGRUPATIPOOSDEZ | VARCHAR2(1) | Faz agrupamento do tipo os 10 mesmo que os registros sejam de pedidos diferentes | OPERACIONAL | — |
| AGRUPARFRACIONADOPORPED | VARCHAR2(1) | Agrupar Fracionado por Pedido no paletizado | OPERACIONAL | — |
| QUEBRAOSTIPO16 | VARCHAR2(1) | Quebrar OS Tipo 16: Endereço Master e Venda | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
