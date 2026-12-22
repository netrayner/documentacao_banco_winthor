# 📊 Tabela: PCSTATUSRETPEDOPERLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| INTEGRADORA | NUMBER(6,0) | Código da Integradora | CHAVE PRIMÁRIA (PK) | — |
| NUMPED | NUMBER(10,0) | Número do Pedido | CHAVE PRIMÁRIA (PK) | — |
| MODALIDADE | VARCHAR2(1) | Modalidade do Pedido Compra ou Venda | CHAVE PRIMÁRIA (PK) | — |
| STATUS | VARCHAR2(100) | Status do Pedido | OPERACIONAL | — |
| NUMPEDVAN | VARCHAR2(20) | Número do Pedido da Indústria | OPERACIONAL | — |
| CNPJDISTRIBUIDOR | VARCHAR2(14) | CNPJ do Distribuidor | OPERACIONAL | — |
| CNPJCLIENTE | VARCHAR2(14) | CNPJ do Cliente | OPERACIONAL | — |
| DATARETORNO | DATE | Data do Retorno | OPERACIONAL | — |
| DATAPROCESSAMENTO | DATE | Data do Processamento | OPERACIONAL | — |
| ARQUIVOPED | VARCHAR2(200) | Nome do arquivo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
