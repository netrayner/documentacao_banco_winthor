# 📊 Tabela: PCNVEIMPORTACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODNVE | VARCHAR2(20) | Código NVE | CHAVE PRIMÁRIA (PK) | [PCNCM](../fiscal/PCNCM.md) |
| CODNIVEL | VARCHAR2(10) | Nível do NVE | OPERACIONAL | — |
| UNIDADE | VARCHAR2(10) | Unidade de medida do NVE | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do Vinculo | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Código do usuário Cadastro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
