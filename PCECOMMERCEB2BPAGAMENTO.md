# 📊 Tabela: PCECOMMERCEB2BPAGAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Numero do Pedido | CHAVE PRIMÁRIA (PK) | — |
| STATUS | VARCHAR2(3) | Estado do Pedido | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data Inclusao do Pedido | OPERACIONAL | — |
| DADOS | CLOB | Dados XML do Pedido | OPERACIONAL | — |
| LOG | VARCHAR2(500) | Log da Integração Winthor (PROC) | OPERACIONAL | — |
| PROCESSADO | VARCHAR2(3) | Estado da Integração do Registro | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| TIPOINTEGRACAO | NUMBER(4,0) | Tipo da Integração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
