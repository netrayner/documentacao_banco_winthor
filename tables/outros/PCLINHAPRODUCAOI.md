# 📊 Tabela: PCLINHAPRODUCAOI

> **Descrição (Oracle):** Tabela para Cadastro de Itens da Linha de Produção

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLINHA | NUMBER(8,0) | Código da Linha de Produção. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto. | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCLANC | NUMBER(8,0) | Usuário resp. pelo cadastro. | OPERACIONAL | — |
| DTLANC | DATE | Data de cadastro. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código de Filial. | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCLIDER | NUMBER(8,0) | Código do funcionário lider. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
