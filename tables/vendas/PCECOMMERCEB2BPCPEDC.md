# 📊 Tabela: PCECOMMERCEB2BPCPEDC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDWEB | VARCHAR2(20) | Numero Pedido Web | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data do Pedido | OPERACIONAL | — |
| TIPOPAGAMENTO | VARCHAR2(20) | Tipo de Pagamento | OPERACIONAL | — |
| VLTOTAL | NUMBER(18,6) | Valor Total | OPERACIONAL | — |
| VLDESCONTO | NUMBER(18,6) | Valor do Desconto | OPERACIONAL | — |
| DADOS | CLOB | Dados XML do Pedido | OPERACIONAL | — |
| LOG | VARCHAR2(500) | Log da Integração Winthor (PROC) | OPERACIONAL | — |
| PROCESSADO | VARCHAR2(3) | Estado da Integração do Registro | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CPFCNPJCONSUMIDOR | VARCHAR2(50) | CPF ou CNPJ do Cliente | OPERACIONAL | — |
| INTEGRADORA | NUMBER(6,0) | Código da Integradora | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
