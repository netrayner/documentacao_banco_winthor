# 📊 Tabela: PCCESTPRODUTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCESTPROD | NUMBER(10,0) | Código identificador do registro | CHAVE PRIMÁRIA (PK) | — |
| CODSEQCEST | NUMBER(6,0) | Código do cadastro do CEST | CHAVE ESTRANGEIRA (FK) | [PCCEST](PCCEST.md) |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| TIPOPROD | VARCHAR2(1) | Tipo do produto (Normal(N) ou Patrimonial(P)) | OPERACIONAL | — |
| DTULTALTER | DATE | Data de última alteração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
