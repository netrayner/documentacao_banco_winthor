# 📊 Tabela: PCMED_TEMP_TRANSF_ATAC_VAR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL_O | VARCHAR2(2) | Código Filia Origem | OPERACIONAL | — |
| CODFILIALRETIRA_O | VARCHAR2(2) | Código da Filial Retira | OPERACIONAL | — |
| CODPROD_O | NUMBER(6,0) | Código Produto Origem | OPERACIONAL | — |
| DESCRICAO_O | VARCHAR2(40) | Descrição Produto Origem | OPERACIONAL | — |
| CODMARCA_O | NUMBER(8,0) | Código Marca Origem | OPERACIONAL | — |
| MARCA_O | VARCHAR2(40) | Marca Origem | OPERACIONAL | — |
| QTUNITCX_O | NUMBER(22,6) | Qtde. Unidades Caixa Origem | OPERACIONAL | — |
| QTD_EST_O | NUMBER(22,8) | Estoque Origem | OPERACIONAL | — |
| QTD_SUGERIDA_O | NUMBER(22,6) | Qtde. Sugerida Origem | OPERACIONAL | — |
| QTD_TRANSFERIR_O | NUMBER(22,6) | Qtde. Transferir Origem | OPERACIONAL | — |
| CODFILIAL_D | VARCHAR2(2) | Código Filial Destino | OPERACIONAL | — |
| PRIORIDADE_D | NUMBER(6,0) | Prioridade de Reposição | OPERACIONAL | — |
| CODPROD_D | NUMBER(6,0) | Código Produto Destino | OPERACIONAL | — |
| DESCRICAO_D | VARCHAR2(40) | Descrição Produto Destino | OPERACIONAL | — |
| TIPOSUGESTAO_D | VARCHAR2(2) | Tipo de Sugestão Destino | OPERACIONAL | — |
| DESCTIPOSUGESTAO_D | VARCHAR2(40) | Descrição Tipo Sug. Destino | OPERACIONAL | — |
| ESTOQUEMIN_D | NUMBER(22,8) | Estoque Minimo Destino | OPERACIONAL | — |
| ESTOQUEMAX_D | NUMBER(22,8) | Estoque Máximo Destino | OPERACIONAL | — |
| QTESTGER_D | NUMBER(22,8) | Estoque Gerencial Destino | OPERACIONAL | — |
| QTPEDIDA_D | NUMBER(22,6) | Qtde. Pendente Destino | OPERACIONAL | — |
| QTD_TRANSITO_D | NUMBER(22,6) | Estoque Trânsito Destino | OPERACIONAL | — |
| QTD_BLOQSEMAVARIA_D | NUMBER(22,6) | Qt. Bloqueda sem Avaria Dest. | OPERACIONAL | — |
| CLASSE_D | VARCHAR2(1) | Classe de Venda Dest. | OPERACIONAL | — |
| PMC_D | NUMBER(22,6) | PMC Destino | OPERACIONAL | — |
| CUSTOULTENT_D | NUMBER(22,6) | Custo Ult. Entrada Dest. | OPERACIONAL | — |
| PVENDA_D | NUMBER(22,6) | Preço Venda Destino | OPERACIONAL | — |
| SUG_FRACIONADA_D | NUMBER(22,6) | Sugestão Fracionada Destino | OPERACIONAL | — |
| QTUNITCX_D | NUMBER(22,6) | Qtde. Unidades Caixa Destino | OPERACIONAL | — |
| PERCARREDONDA_D | NUMBER(10,2) | Percentual Arredondamento Dest. | OPERACIONAL | — |
| QTD_SUGERIDA_D | NUMBER(22,6) | Qtde. Sugerida Destino | OPERACIONAL | — |
| QTD_TRANSFERIR_D | NUMBER(22,6) | Qtde. Transferir Destino | OPERACIONAL | — |
| VLR_TRANSFERIR_D | NUMBER(22,6) | Valor Transferir Destino | OPERACIONAL | — |
| CODEQUIPE | VARCHAR2(4) | Código da Equipe | OPERACIONAL | — |
| CODCATEGORIA | NUMBER(6,0) | Cód. Categoria | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Cód. Seção | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Cód. Depto. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Cód. Fornecedor | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(12) | Embalagem | OPERACIONAL | — |
| UNIDADE | VARCHAR2(2) | Unidade Venda | OPERACIONAL | — |
| TRIBUTACAO | VARCHAR2(1) | Flag Tributação | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Código Tributação | OPERACIONAL | — |
| QTVENDMES_D | NUMBER(16,3) | Qtde. Venda Mês Destino | OPERACIONAL | — |
| QTVENDMES1_D | NUMBER(16,3) | Qtde. Venda Mês 1 Destino | OPERACIONAL | — |
| QTVENDMES2_D | NUMBER(16,3) | Qtde. Venda Mês 2 Destino | OPERACIONAL | — |
| QTVENDMES3_D | NUMBER(16,3) | Qtde. Venda Mês 3 Destino | OPERACIONAL | — |
| QTPENDENTE_D | NUMBER(16,3) | Qtde. Pendente Destino | OPERACIONAL | — |
| CODFAB_O | VARCHAR2(30) | Código Fábrica Origem | OPERACIONAL | — |
| CODFAB_D | VARCHAR2(30) | Código Fábrica Destino | OPERACIONAL | — |
| CODAUXILIAR_O | NUMBER(20,0) | EAN Origem | OPERACIONAL | — |
| CODAUXILIAR_D | NUMBER(20,0) | EAN Destino | OPERACIONAL | — |
| QUEBRA1 | VARCHAR2(20) | Valor da primeira quebra | OPERACIONAL | — |
| QUEBRA2 | VARCHAR2(20) | Valor da segunda quebra | OPERACIONAL | — |
| QUEBRA3 | VARCHAR2(20) | Valor da terceira quebra | OPERACIONAL | — |
| QUEBRA4 | VARCHAR2(20) | Valor da quarta quebra | OPERACIONAL | — |
| NUMPED | NUMBER(11,0) | Pedido Gerado | OPERACIONAL | — |
| QTPED | NUMBER(22,6) | Qtde. Pedido Gerado | OPERACIONAL | — |
| QTFALTAPED | NUMBER(22,6) | Qtde. Falta Pedido | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do Cliente | OPERACIONAL | — |
| NOMEFANTASIACLIENTE | VARCHAR2(40) | Nome Fantasia do Cliente | OPERACIONAL | — |
| QTGIRODIA_D | NUMBER(16,3) | Giro Prod. Destino | OPERACIONAL | — |
| QTDIASREP_D | NUMBER(9,0) | Cobertura Prod. Destino | OPERACIONAL | — |
| DESCCONSIDERAESTPENDSUG_D | VARCHAR2(3) | Flag Desconsiderar Est. Pendente | OPERACIONAL | — |
| PRAZOENTREGA_O | NUMBER(4,0) | Prazo Entrega Origem | OPERACIONAL | — |
| PERCARREDONDA_O | NUMBER(10,2) | Percentual Arredondamento Origem | OPERACIONAL | — |
| CXFORNEC_TRANSFERIR_O | NUMBER(22,6) | Caixas para Transf. Origem | OPERACIONAL | — |
| TIPO_SUG_LOJA_CD | VARCHAR2(1) | Tipo Sugestão Loja ou CD | OPERACIONAL | — |
| TIPO_SUG_COMPRA_TRANSF | VARCHAR2(1) | Tipo Sugestão Compra ou Transf. | OPERACIONAL | — |
| DESC_TIPO_SUG_COMPRA_TRANSF | VARCHAR2(15) | Descrição Tipo Sug. Compra ou Transf. | OPERACIONAL | — |
| CODFORNECPRIORIDADE | NUMBER(6,0) | Cód. Fornecedor Prioridade | OPERACIONAL | — |
| DESC_FORNECPRIORIDADE | VARCHAR2(50) | Descrição Fornec. Prioridade | OPERACIONAL | — |
| CODDESC_FORNECPRIORIDADE | VARCHAR2(60) | Cód. e Descrição Fornec. Prioridade | OPERACIONAL | — |
| NUMSUGESTAO | NUMBER(10,0) | Sugestão de Compra | OPERACIONAL | — |
| QTSUGCOMPRA_D | NUMBER(22,6) | Qtde. Sug. Compra Destino | OPERACIONAL | — |
| QTIMPORT_D | NUMBER(22,6) | Qtde. Importação Destino | OPERACIONAL | — |
| EMB_POR_FORNECEDOR_O | VARCHAR2(1) | Flag Emb. Fornec. Origem | OPERACIONAL | — |
| PRECO_TRANSF_O | NUMBER(22,6) | Preço Transf. Origem | OPERACIONAL | — |
| PRECOPED | NUMBER(22,6) | Preço Pedido | OPERACIONAL | — |
| OBSERVACAOREJEICAO | VARCHAR2(240) | Observação Rejeição | OPERACIONAL | — |
| DTGERACAO | DATE | Data Geração | OPERACIONAL | — |
| CODPROD_TRANSITO_O | NUMBER(6,0) | Cód. Prod. Trânsito Origem | OPERACIONAL | — |
| DESCRICAO_TRANSITO_O | VARCHAR2(40) | Descrição Trânsito Destino | OPERACIONAL | — |
| NUMSUGESTAOREP | NUMBER(12,0) | Sugestão Reposição | OPERACIONAL | — |
| INTEGRADORA | NUMBER(6,0) | Código da Integradora | OPERACIONAL | — |
| NOMEINTEGRADORA | VARCHAR2(60) | Nome da Integradora | OPERACIONAL | — |
| QTOPERLOG_O | NUMBER(22,6) | Qtde. Operador Logístico Destino | OPERACIONAL | — |
| QTOPERLOG_D | NUMBER(22,6) | Qtde. Operador Logístico Origem | OPERACIONAL | — |
| INTEGRADORAESPELHONF | NUMBER(6,0) | Código Integradora Espelho NF | OPERACIONAL | — |
| NOMEINTEGRADORAESPELHONF | VARCHAR2(60) | Nome Integradora Espelho NF | OPERACIONAL | — |
| INFOQUEBRAS | VARCHAR2(100) | Informações das quebras | OPERACIONAL | — |
| ESTMIN_O | NUMBER | Estoque Minimo da PCEST | OPERACIONAL | — |
| ESTOQUEMIN_O | NUMBER | Estoque Minimo da PCPRODFILIAL | OPERACIONAL | — |
| ESTOQUEMINSUG_O | NUMBER | Estoque Minimo Aplicado na Sugestao | OPERACIONAL | — |
| FORMULA | VARCHAR2(1) | Se existe Formuma S/N | OPERACIONAL | — |
| FORMULA_QT_SUGERIDA_D | VARCHAR2(4000) | Formula aplicada | OPERACIONAL | — |
| TIPOCUSTOTRANSF | VARCHAR2(2) | Tipo Custo Transferencia | OPERACIONAL | — |
| QTCANCESTOQUEMINSUG_O | NUMBER | Qtde Cancelada por estoque insuficiente | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Numero do Lote | OPERACIONAL | — |
| ESTOQUEPORLOTE | VARCHAR2(1) | Estoque por Lote | OPERACIONAL | — |
| PEDIDOAVARIA | VARCHAR2(1) | Pedido Avaria | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
