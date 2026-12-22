# 📊 Tabela: PCMED_TEMP_PED_ATAC_VAR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL_O | VARCHAR2(2) | Código Filia Origem | OPERACIONAL | — |
| CODFILIALRETIRA_O | VARCHAR2(2) | Código da Filial Retira | OPERACIONAL | — |
| CODPROD_O | NUMBER(6,0) | Código Produto Origem | OPERACIONAL | — |
| CODFILIAL_D | VARCHAR2(2) | Código Filial Destino | OPERACIONAL | — |
| CODPROD_D | NUMBER(6,0) | Código Produto Destino | OPERACIONAL | — |
| DTGERACAO | DATE | Data Geração | OPERACIONAL | — |
| DESCRICAO_O | VARCHAR2(40) | Descrição Produto Origem | OPERACIONAL | — |
| QTD_TRANSFERIR_O | NUMBER(22,6) | Qtde. Transferir Origem | OPERACIONAL | — |
| QTD_EST_O | NUMBER(22,8) | Estoque Origem | OPERACIONAL | — |
| PRECO_TRANSF_O | NUMBER(22,6) | Preço Transf. Origem | OPERACIONAL | — |
| CODFORNECPRIORIDADE | NUMBER(6,0) | Cód. Fornecedor Prioridade | OPERACIONAL | — |
| TIPO_SUG_COMPRA_TRANSF | VARCHAR2(1) | Tipo Sugestão Compra ou Transf. | OPERACIONAL | — |
| QUEBRA1 | VARCHAR2(20) | Valor da primeira quebra | OPERACIONAL | — |
| QUEBRA2 | VARCHAR2(20) | Valor da segunda quebra | OPERACIONAL | — |
| QUEBRA3 | VARCHAR2(20) | Valor da terceira quebra | OPERACIONAL | — |
| QUEBRA4 | VARCHAR2(20) | Valor da quarta quebra | OPERACIONAL | — |
| SEQFALTA | NUMBER(9,0) | Sequência de Falta | OPERACIONAL | — |
| INTEGRADORA | NUMBER(6,0) | Código da Integradora | OPERACIONAL | — |
| INTEGRADORAESPELHONF | NUMBER(6,0) | Código Integradora Espelho NF | OPERACIONAL | — |
| QTUNITCX_D | NUMBER(22,6) | Qtde. Unidades Caixa Destino | OPERACIONAL | — |
| CODAUXILIAR_O | NUMBER(20,0) | EAN Origem | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Numero do Lote | OPERACIONAL | — |
| ESTOQUEPORLOTE | VARCHAR2(1) | Estoque por Lote | OPERACIONAL | — |
| PEDIDOAVARIA | VARCHAR2(1) | Pedido Avaria | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
