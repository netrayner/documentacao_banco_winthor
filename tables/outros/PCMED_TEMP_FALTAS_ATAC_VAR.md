# 📊 Tabela: PCMED_TEMP_FALTAS_ATAC_VAR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSUGESTAOREP | NUMBER(12,0) | Sugestão Reposição | OPERACIONAL | — |
| SEQFALTA | NUMBER(9,0) | Sequência da Falta | OPERACIONAL | — |
| CODFILIALFALTA | VARCHAR2(2) | Código da Filial da Falta | OPERACIONAL | — |
| CODPRODFALTA | NUMBER(6,0) | Código Produto Falta | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Cód. Fornecedor | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do Cliente | OPERACIONAL | — |
| QTFALTA | NUMBER(22,6) | Qtde. Falta | OPERACIONAL | — |
| CODFILIAL_O | VARCHAR2(2) | Código Filia Origem | OPERACIONAL | — |
| CODPROD_O | NUMBER(6,0) | Código Produto Origem | OPERACIONAL | — |
| QTFALTA_O | NUMBER(22,6) | Qtde. Falta Produto Origem | OPERACIONAL | — |
| CODFILIAL_D | VARCHAR2(2) | Código Filial Destino | OPERACIONAL | — |
| CODPROD_D | NUMBER(6,0) | Código Produto Destino | OPERACIONAL | — |
| QTFALTA_D | NUMBER(22,6) | Qtde. Falta Produto Destino | OPERACIONAL | — |
| NUMPED | NUMBER(11,0) | Pedido Gerado | OPERACIONAL | — |
| QTPED | NUMBER(22,6) | Qtde. Pedido | OPERACIONAL | — |
| PRECOPED | NUMBER(22,6) | Preço Pedido | OPERACIONAL | — |
| NUMSUGESTAO | NUMBER(10,0) | Sugestão de Compra | OPERACIONAL | — |
| DTGERPED | DATE | Data Geração Pedido | OPERACIONAL | — |
| REJEICAOINICIAL | VARCHAR2(1) | Flag Rejeição Inicial | OPERACIONAL | — |
| OBSERVACAOREJEICAO | VARCHAR2(240) | Observação da Rejeição | OPERACIONAL | — |
| CODFORNECPRIORIDADE | NUMBER(6,0) | Cód. Fornecedor Prioridade | OPERACIONAL | — |
| TIPO_SUG_COMPRA_TRANSF | VARCHAR2(1) | Tipo Sugestão Compra ou Transf. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
