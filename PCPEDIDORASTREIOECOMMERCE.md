# 📊 Tabela: PCPEDIDORASTREIOECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| NUMEROPEDIDOECOMMERCE | NUMBER(10,0) | Número do pedido no ecommerce | OPERACIONAL | — |
| NUMEROPEDIDOERP | NUMBER(10,0) | Número do pedido no Winthor | OPERACIONAL | — |
| ENVIOCOMPLETO | NUMBER(1,0) | Envio completo | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| URLRASTREIO | VARCHAR2(1000) | Url de rastreio | OPERACIONAL | — |
| DATA | DATE | Data de inclusão | OPERACIONAL | — |
| CODIGORASTREIO | VARCHAR2(50) | Código de rastreio | OPERACIONAL | — |
| STATUSPROCESSAMENTO | VARCHAR2(100) | Status do processamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
