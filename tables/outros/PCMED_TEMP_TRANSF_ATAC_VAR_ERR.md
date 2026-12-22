# 📊 Tabela: PCMED_TEMP_TRANSF_ATAC_VAR_ERR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL_O | VARCHAR2(2) | Código da Filial Origem | OPERACIONAL | — |
| CODPROD_O | NUMBER(6,0) | Código do Produto Origem | OPERACIONAL | — |
| DESCRICAO_O | VARCHAR2(40) | Descrição Produto Origem | OPERACIONAL | — |
| QTD_TRANSFERIR_O | NUMBER(20,6) | Qtde. Transferir Origem | OPERACIONAL | — |
| CODFILIAL_D | VARCHAR2(2) | Código da Filial Destino | OPERACIONAL | — |
| CODPROD_D | NUMBER(6,0) | Código do Produto Destino | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(240) | Mensagem do Erro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
