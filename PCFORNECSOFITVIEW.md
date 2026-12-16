# 📊 Tabela: PCFORNECSOFITVIEW

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORNECSOFITVIEW | NUMBER | Código do vínculo entre o tipo e fornecedor Sofitview | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor | OPERACIONAL | — |
| CODTIPOFORNECSV | NUMBER | Descrição do Tipo de Fornecedor Softiview | CHAVE ESTRANGEIRA (FK) | [PCTIPOFORNECSOFITVIEW](PCTIPOFORNECSOFITVIEW.md) |
| DTULTALTER | DATE | Data da última alteração | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status do registro - Ativo ou Inativo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
