# 📊 Tabela: PCFILASTATUSPEDIDOECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador do registro | CHAVE PRIMÁRIA (PK) | — |
| NUMEROPEDIDOECOMMERCE | NUMBER(10,0) | Número do pedido do ecommerce | OPERACIONAL | — |
| NUMEROPEDIDOERP | NUMBER(10,0) | Número do pedido do ERP | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| DATA | DATE | Data de inclusão | OPERACIONAL | — |
| ACAO | VARCHAR2(100) | Ação | OPERACIONAL | — |
| STATUSPEDIDO | VARCHAR2(100) | Status do pedido | OPERACIONAL | — |
| STATUSPROCESSAMENTO | VARCHAR2(100) | Status do processamento | OPERACIONAL | — |
| TENTATIVA | NUMBER(10,0) | Tentativa | OPERACIONAL | — |
| DATAPROCESSAMENTO | DATE | Data do processamento | OPERACIONAL | — |
| TIPOSINCRONIZACAO | VARCHAR2(100) | Tipo de sincronização | OPERACIONAL | — |
| IDREMESSAWEB | NUMBER(22,0) | id da remessa web quando pedido for multi remessa | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
