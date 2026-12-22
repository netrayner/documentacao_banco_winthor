# 📊 Tabela: PCBANCOSVINCULADOS

> **Descrição (Oracle):** Tabela de cadastro de vinculo entre bancos cadastrados na PCBANCO.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSEQ | NUMBER(8,0) | Número de sequencia dos registros. | CHAVE PRIMÁRIA (PK) | — |
| CODBANCO | NUMBER(4,0) | Código do banco "Principal" cadastrado na PCBANCO. | OPERACIONAL | — |
| CODBANCODESTINO | NUMBER(4,0) | Código do banco "Vinculado" cadastrado na PCBANCO. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
