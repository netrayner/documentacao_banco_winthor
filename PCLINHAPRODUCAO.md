# 📊 Tabela: PCLINHAPRODUCAO

> **Descrição (Oracle):** Tabela para Cadastro de Linha de Produção.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLINHA | NUMBER(8,0) | Código da Linha de Produção. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Descrição da linha de produção. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Usuário resp. pelo cadastro. | OPERACIONAL | — |
| DTLANC | DATE | Data de cadastro. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código de Filial. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
