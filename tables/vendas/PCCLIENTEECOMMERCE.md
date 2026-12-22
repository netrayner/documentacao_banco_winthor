# 📊 Tabela: PCCLIENTEECOMMERCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador de registro | CHAVE PRIMÁRIA (PK) | — |
| CODIGOCOMMERCE | NUMBER(10,0) | Código do ecommerce | OPERACIONAL | — |
| CLIENTEMARKETPLACE | NUMBER(1,0) | Cliente marketplace | OPERACIONAL | — |
| MARKETPLACE | VARCHAR2(100) | Descrição do marketplace | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | Email do cliente | OPERACIONAL | — |
| CODIGOCLIENTE | NUMBER(6,0) | Código do cliente Winthor | CHAVE ESTRANGEIRA (FK) | [PCCLIENT](../core/PCCLIENT.md) |
| CODFILIAL | VARCHAR2(2) | Código da filial no Winthor | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |

---
*Documentação gerada automaticamente.*
