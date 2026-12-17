# 📊 Tabela: PCESTCOMODCLI

> **Descrição (Oracle):** Cadastro de Estoque de Comodato por Cliente.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Código do Cliente Comodato | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto Comodatado | CHAVE PRIMÁRIA (PK) | — |
| QTESTGER | NUMBER(22,8) | Estoque do Produto Comodatado no Cliente | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
